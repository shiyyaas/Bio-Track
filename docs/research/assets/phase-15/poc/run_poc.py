"""Small, reproducible integration probes for Phase 15. No alerts are sent."""
import csv, hashlib, json, platform, resource, shutil, sqlite3, subprocess, sys, tempfile, time, urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ASSETS = HERE.parent
RESULTS = ASSETS / "poc-results.csv"
CDP_SHA = "af28aef7414b80a4021150e239ded5df2bd776ec"
UA = {"User-Agent": "BioTrack-reuse-poc"}

rows = []

def run(name, fn):
    t0 = time.perf_counter()
    try:
        detail = fn()
        status = "skip" if str(detail).startswith("SKIP:") else "pass"
    except Exception as e:
        detail = f"{type(e).__name__}: {str(e)[:220]}"
        status = "fail"
    ms = round((time.perf_counter() - t0) * 1000, 1)
    rss = round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024, 1)
    rows.append({"test": name, "status": status, "detail": detail,
                 "elapsed_ms": ms, "maxrss_mb": rss,
                 "environment": f"Python {platform.python_version()} {platform.system()}"})
    print(f"{status:4} {name}: {detail} ({ms} ms)")

def fetch(url, path):
    if not path.exists():
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
            path.write_bytes(r.read())
    return path

def p1_camtrap_dp():
    import jsonschema
    tmp = Path(tempfile.mkdtemp())
    profile = fetch(f"https://raw.githubusercontent.com/tdwg/camtrap-dp/{CDP_SHA}/camtrap-dp-profile.json", tmp / "profile.json")
    example = fetch(f"https://raw.githubusercontent.com/tdwg/camtrap-dp/{CDP_SHA}/example/datapackage.json", tmp / "datapackage.json")
    schema = json.loads(profile.read_text())
    doc = json.loads(example.read_text())
    jsonschema.Draft4Validator.check_schema(schema)
    errors = list(jsonschema.Draft4Validator(schema).iter_errors(doc))
    if errors:
        raise ValueError(f"{len(errors)} schema errors: {errors[0].message[:120]}")
    broken = dict(doc); broken.pop("resources", None)
    control = len(list(jsonschema.Draft4Validator(schema).iter_errors(broken)))
    if control == 0:
        raise ValueError("validator accepted an invalid control")
    return f"Camtrap DP 1.0.2 example valid; control rejected with {control} error(s)"

def p2_apprise():
    import apprise
    ap = apprise.Apprise()
    urls = ["gotify://example.invalid/AbCdEf123456", "ntfy://example.invalid/biotrack",
            "json://localhost:8080/notify", "mailto://user:pass@example.com"]
    accepted = [u.split("://")[0] for u in urls if ap.add(u)]
    if len(accepted) != len(urls):
        raise ValueError(f"accepted {accepted}")
    return f"accepted {len(accepted)} local/external schemes; nothing sent"

def p3_sqlite_resume():
    tmp = Path(tempfile.mkdtemp())
    files = []
    for i in range(3):
        p = tmp / f"IMG_{i}.JPG"; p.write_bytes(f"frame-{i}".encode()); files.append(p)
    db = sqlite3.connect(tmp / "journal.db")
    db.execute("PRAGMA journal_mode=WAL")
    db.execute("PRAGMA synchronous=FULL")
    db.execute("CREATE TABLE files(path TEXT PRIMARY KEY, sha256 TEXT UNIQUE, status TEXT)")
    def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
    for p in files[:2]:
        db.execute("INSERT INTO files VALUES (?,?,?)", (p.name, digest(p), "done"))
    db.commit()
    db.execute("BEGIN"); db.execute("INSERT INTO files VALUES (?,?,?)", (files[2].name, digest(files[2]), "done")); db.rollback()
    js = db.execute("PRAGMA journal_mode").fetchone()[0]
    inserted = 0; duplicates = 0
    for p in files:
        cur = db.execute("INSERT OR IGNORE INTO files VALUES (?,?,?)", (p.name, digest(p), "done"))
        inserted += cur.rowcount
        duplicates += 1 if cur.rowcount == 0 else 0
    db.commit()
    count = db.execute("SELECT COUNT(*) FROM files").fetchone()[0]
    db.close()
    if count != 3 or inserted != 1 or duplicates != 2:
        raise ValueError(f"count={count} inserted={inserted} duplicates={duplicates}")
    return f"WAL={js}; resume inserted {inserted}, skipped {duplicates} duplicate(s), 3 rows"

def p4_onnx_cpu():
    import numpy as np, onnx, onnxruntime as ort
    from onnx import TensorProto, helper
    tmp = Path(tempfile.mkdtemp())
    node = helper.make_node("Add", ["X", "B"], ["Y"])
    graph = helper.make_graph([node], "add",
        [helper.make_tensor_value_info("X", TensorProto.FLOAT, [1, 3, 64, 64]),
         helper.make_tensor_value_info("B", TensorProto.FLOAT, [1, 3, 64, 64])],
        [helper.make_tensor_value_info("Y", TensorProto.FLOAT, [1, 3, 64, 64])])
    model = helper.make_model(graph, opset_imports=[helper.make_opsetid("", 13)])
    onnx.checker.check_model(model)
    path = tmp / "add.onnx"; onnx.save(model, str(path))
    sess = ort.InferenceSession(str(path), providers=["CPUExecutionProvider"])
    x = np.ones((1, 3, 64, 64), dtype=np.float32); b = np.ones_like(x)
    times = []
    for _ in range(200):
        t = time.perf_counter(); y = sess.run(None, {"X": x, "B": b})[0]; times.append(time.perf_counter() - t)
    if abs(float(y.mean()) - 2.0) > 1e-6:
        raise ValueError("unexpected output")
    return f"ONNX Runtime {ort.__version__}; mean {sum(times)/len(times)*1000:.3f} ms over 200 CPU runs (synthetic graph, not a wildlife model)"

def p5_licence_gate():
    def classify(lic):
        l = lic.lower()
        if "sustainable" in l or "bsl" in l or "cc-by-nc" in l:
            return "blocked"
        if "agpl" in l or "gpl" in l or "epl" in l or "mpl" in l:
            return "review"
        if l in ("n/a", ""):
            return "build"
        return "ok"
    counts = {"ok": 0, "review": 0, "blocked": 0, "build": 0}
    verdicts = {}
    for r in csv.DictReader((ASSETS / "components.csv").open()):
        v = classify(r["licence"]); counts[v] += 1; verdicts[r["component"]] = v
    for name in ["n8n", "ThingsBoard", "AddaxAI Central India (IND-ADS-v1)"]:
        if verdicts.get(name) != "blocked":
            raise ValueError(f"{name} not blocked")
    for name in ["MinIO", "Ultralytics YOLO", "Grafana"]:
        if verdicts.get(name) != "review":
            raise ValueError(f"{name} not review")
    for name in ["MegaDetector", "SpeciesNet 4.0.2a", "Camtrap DP 1.0.2"]:
        if verdicts.get(name) != "ok":
            raise ValueError(f"{name} not ok")
    return f"{counts}"

def p6_ffmpeg_frames():
    if not shutil.which("ffmpeg"):
        return "SKIP: ffmpeg not installed locally; CI installs it"
    tmp = Path(tempfile.mkdtemp())
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-f", "lavfi",
                    "-i", "testsrc=duration=2:size=320x240:rate=5", "-vf", "fps=2",
                    str(tmp / "frame_%03d.jpg")], check=True, timeout=60)
    n = len(list(tmp.glob("frame_*.jpg")))
    if n < 3:
        raise ValueError(f"only {n} frames")
    return f"decoded a synthetic clip and wrote {n} JPEG frames"

for name, fn in [("P1 Camtrap DP validation", p1_camtrap_dp), ("P2 Apprise offline parse", p2_apprise),
                 ("P3 SQLite WAL resume", p3_sqlite_resume), ("P4 ONNX CPU inference", p4_onnx_cpu),
                 ("P5 Licence gate", p5_licence_gate), ("P6 FFmpeg frame extraction", p6_ffmpeg_frames)]:
    run(name, fn)

with RESULTS.open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["test", "status", "detail", "elapsed_ms", "maxrss_mb", "environment"], lineterminator="\n")
    w.writeheader(); w.writerows(rows)
print(f"wrote {RESULTS}")
failures = [r for r in rows if r["status"] == "fail"]
sys.exit(1 if failures else 0)
