# Phase 10 · From loan unit to field decision

[Study](phase-10-edge.md) · [Blank run log](assets/phase-10/bench.csv) · [Procurement worksheet](assets/phase-10/procurement.csv)

Proposed protocol. No installations, vendor quotes, performance results or alert authorizations are recorded here.

## 1. Agree on a service before testing

For each anonymous site class, record which species need timely review, the approach distance that can actually be observed, who can respond, the maximum acceptable capture-to-review delay, permitted retention, service interval and longest safe gap between visits. Subtract the measured downstream time from the [Phase 9 deadline](phase-9-protocol.md) to budget local work. Validate the full path on each event because stage percentiles cannot simply be added. Keep a fallback reporting route throughout shadow testing.

Start with an existing survey camera control, a single powered post and an isolated test rig. Compare identical footage on processors first. Compare actual camera assemblies side by side second. A replay cannot reveal a missed PIR trigger. Obtain forest, privacy and electrical approvals before any installation. Use synthetic targets on a closed course, then passive observation only. No bait, pursuit, staged wildlife encounters or live dispatch.

## 2. Bench sequence

1. **Freeze the configuration.** Record camera model, firmware, resolution, burst spacing, trigger lockout, clock offset and timezone, sensor, lens, IR mode, OS, power mode, runtime, storage, model and artifact hashes. Build and validate official artifacts in GitHub Actions. Install the recorded artifact on the target for manual measurements. Keep build results separate.
2. **Observe capture independently.** Time a visible reference marker with an independent recorder. Vary lateral and approaching motion, speed, height and range. Repeat both directions, bright shade, backlight, dusk, IR, wet foliage and warm low-contrast backgrounds. Include empty moving vegetation, delayed second targets and overlapping groups. Alternate assembly positions and check for mutual IR interference. A ground-level PIR trial cannot establish canopy coverage.
3. **Trace an event.** Log reference entry, trigger, first usable exposure, file available, processor ready, detection, local durable write, upload accepted and human acknowledgement. Use monotonic intervals within each boot and synchronized UTC across devices with uncertainty. Record clock drift through a disconnected period. Track the first and last visible subject in each burst. Keep missing timestamps explicit.
4. **Measure the supply.** Meter the entire assembly upstream of conversion including camera, illuminator, modem, drives and cooling. Integrate sampled volts × amps × seconds / 3,600. Record calibration and sample rate. Use a transient-capable instrument for simultaneous radio attach, cold boot and IR peaks. Measure sleep, idle, busy, low signal and retry states separately. Estimate incremental event joules by subtracting matched idle energy over the same interval.
5. **Exercise capacity.** Start with one view and batch one. Replay synchronized storms across increasing views, including blanks and crowded bursts. Record peak queue age, thermal throttling, CPU fallbacks and dropped frames. At arrival rate λ and sustained processing rate μ, a backlog B needs approximately B/(μ−λ) seconds to clear if μ > λ. Verify with burst replay. Drop or defer low-priority derivative work before losing originals.
6. **Break dependencies safely.** Use sacrificial media and controlled bench power. Interrupt writes, updates and acknowledgements. Disconnect uplink for the planned outage window, fill storage, shift clocks and restart during replay. Reconcile manifests and quarantine incomplete files. Confirm that retained originals remain readable and old warnings cannot be delivered as current. Use test recipients only.

## 3. Count every loss

Use one [run row](assets/phase-10/bench.csv) per configuration, condition and repeat. Keep the restricted event ledger separately. Match each reference passage once using a prespecified time window based on measured clock error, with manual adjudication of overlaps. Do not discard missed, late or offline opportunities.

|Measure|Definition and interpretation|
|---|---|
|Capture funnel|For N independently witnessed eligible passages, report triggered/N, usable/N, correctly detected/N and timely correct decisions/N. Also report adjacent conditional ratios to locate losses. Zero denominator means unknown.|
|False workload|Count incorrect priority incidents per staffed shift and per operating camera-day, after the same incident merging rule across devices. Also retain raw trigger counts.|
|Latency|Report p50, p95 and maximum on completed events with sample size, timeout count and separate cold starts. Preserve the deadline denominator above.|
|Availability|Record scheduled, capture-capable, local inference and connected hours separately. A working camera with failed inference still contributes survey effort if originals survive. Apply [Phase 7](phase-7-protocol.md) to effort gaps.|
|Resource cost|Wh per scheduled day and per usable passage, bytes per trigger, peak current, minimum voltage, maximum internal temperature, repair hours and unscheduled visits.|

Proposed screening floor of 30 controlled passes per priority condition identifies obvious failures only. Even 30 independent successes give a one-sided 95% exact lower bound of 0.05^(1/30) ≈ 90.5%. Repeated passes at one station are correlated. For field comparisons, pair the same passages, report disagreement counts and resample whole station-days with site-level sensitivity checks. Extend sampling across seasons and stations when uncertainty spans the agreed minimum. Report rare species as unevaluated where necessary. No ecological encounter rates are estimated here.

## 4. Kerala installation and maintenance

- **Optics and housing.** Check the installed assembly including window, seals, glands and connectors against the required [IEC 60529 ingress classification](https://webstore.iec.ch/en/publication/2452). A component rating leaves condensation, UV, insects and corrosion unresolved. Test rain followed by cool nights, inspect internal humidity and lens fog, use drip loops and isolate the IR emitter from reflective windows. Recheck focus and alignment after servicing.
- **Heat and power.** Log internal air, board and pack temperatures through sun exposure and sustained inference in the sealed configuration. Verify manufacturer limits for every component. A fan circulating trapped hot air may need an external heat path. Have a qualified installer verify protected pack, charge profile, isolation, overcurrent and surge protection, mounting and cable safety. Stop on water entry, pack damage or unsafe heat.
- **Solar and access.** Log panel-plane irradiation or delivered controller Wh together with battery state and load through wet and dry periods. Record shadows at different hours, leaf litter, flood exposure and access interruptions. Compare against the [regional scenarios](phase-10-methods.md). Do not clear vegetation to meet an assumed yield. Avoid exposed wiring, entanglement hazards and obstruction of wildlife routes.
- **Media and recovery.** [SD speed class](https://www.sdcard.org/developers/sd-standard-overview/speed-class/) addresses sustained write performance. Seek separate endurance documentation. Estimate total writes including logs and retries, rotate verified spares and check sample reads. Use temporary writes, durable commit, hash manifests and idempotent event identifiers across boots. Verify a second copy before card reuse. Retain a stratified sample of rejected frames under the approved policy to audit false negatives.
- **Secure servicing.** Following [NIST IR 8259A](https://csrc.nist.gov/pubs/ir/8259/a/final), inventory devices, use distinct revocable credentials, restrict interfaces, protect data at rest and in transit and authenticate updates. Stage signed updates with sufficient reserve, health check and rollback to a known-good authorized version. Test lost-device revocation. Keep exact locations and human images outside public telemetry per [Phase 8](phase-8-protocol.md).
- **Health.** Send last exposure, last successful self-test, clock drift, firmware, battery trend, input Wh, storage remaining, temperature, reboot cause and oldest queued event. Alert separately for missed heartbeats and abnormal trigger silence. A heartbeat cannot prove an unobstructed lens. Inspect after storms and compare with independent observations.

## 5. Procurement and exit gates

Use the [quote worksheet](assets/phase-10/procurement.csv) with quantities per view, gateway and shared kit. Blank INR cells mean unknown. Obtain dated local quotes including taxes, freight, warranty, replacement lead time, software rights and ongoing service. Compare the same horizon and coverage requirement.

Three-year cash cost = installed inventory + commissioning + 36 monthly service payments + scheduled and failure visits including travel and labour + replacements + secure disposal. Allocate shared costs once. Divide by verified operational camera-days for survey value and by hours meeting the complete warning service for alert coverage. Stress-test double the visit frequency, a missed monsoon visit, one gateway loss and pack replacement. Include the number of affected views when a shared gateway fails.

**Hold expansion** for any silent evidence loss, unsafe operation, stale test warning presented as live, unauthorized exposure or failed recovery. Otherwise require the pre-agreed capture and deadline bounds in each priority condition, sufficient measured storage and energy for the service gap, and a staffed maintenance plan within budget. If the gap is capture, change optics or placement. If transfer dominates, change the interface. If compute dominates, compare accelerators. Repeat the affected tests after each change.
