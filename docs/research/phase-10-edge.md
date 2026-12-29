# Phase 10 · Edge computing and hardware deployment for BioTrack

[Field trial and procurement](phase-10-protocol.md) · [Evidence and calculations](phase-10-methods.md) · [Source register](assets/phase-10/sources.csv)

**Decision** — Keep existing traps for surveys. Start the alert trial at a powered forest-fringe post with one camera and a local processor. Test an autonomous camera only where the post cannot see the approach or receive timely images. The first purchase decision depends on whether an animal appears in a usable frame before it leaves, how the camera releases that frame and how much energy a complete station consumes overnight.

These are proposed trials. No BioTrack hardware was tested. No Kerala authority has endorsed these configurations. The calculations below use public regional sunlight and hypothetical loads.

## Where processing belongs

[Phase 4](phase-4-competitors.md) examined existing workflows and [Phase 9](phase-9-alerts.md) followed an event through delivery. This study asks what can fail before an event reaches that chain.

|Deployment|Data path and work at the site|What would rule it out|
|---|---|---|
|Remote biodiversity survey|Trap records originals to removable media. At a field office, verify a copy, preserve capture metadata, run bulk triage locally and sync when connected.|Card collection cannot meet an urgent warning deadline. Test manual import throughput against the next collection cycle.|
|Powered fringe post|One documented local camera feed or file push to a gateway with backup power. Buffer frames, detect, track within bursts, classify if useful, persist and forward a small event first.|Slow camera uploads, a single long link outage or an overloaded shared gateway can silence multiple views. Test concurrent bursts before adding cameras.|
|Isolated event camera|Always-ready trigger and capture controller saves the first burst while heavier compute wakes. Send priority metadata, then an authorized preview. Retain originals locally.|If the sensor waits for Linux boot, fast crossings may disappear. Reject if sleep, IR, retries and weather exceed the energy or service budget.|
|Smart camera with vendor service|Request a supported event export, raw capture time, confidence, original retrieval and offline behaviour in writing. Replay the same test cases.|Cloud-only detection on a disconnected route, missing rejected frames, restrictive rights or no evidence of delivery prevent independent evaluation.|

A card slot proves nothing about live access. Check exact firmware, protocols, destination configuration and whether transmission blocks subsequent triggers. [AddaxAI's camera requirements](https://connect.addaxai.com/camera-requirements/) illustrate integration-specific constraints. Bench a camera in isolation with the internet disconnected. Record whether a full-resolution file, thumbnail or only a notification arrives. Preserve the independent survey path even if live integration fails.

## Evidence that changes the design

|Observation|Implication and transfer limit|
|---|---|
|[WiseEye](https://pmc.ncbi.nlm.nih.gov/articles/PMC5226779/) reported trigger-to-image times of 0.44 s (SD 0.2) versus 2.5 s (SD 0.4) on the tested Bushnell, 15 stopwatch trials each.|At an assumed transverse 2 m/s, those delays correspond to 0.88 and 5 m of travel. Measure the actual overlap of trigger zone, illumination and view. These historical devices do not rank current traps.|
|[Experimental camera placement study](https://pmc.ncbi.nlm.nih.gov/articles/PMC10611648/) used different body-size proxies and found declining detection at distances around 6 m and beyond, with mounting geometry relevant.|Repeat near, middle and far passes in warm conditions with small and large targets. The study does not establish a Kerala mounting distance or sensitivity to canopy birds.|
|[Integrated sensor study](https://pmc.ncbi.nlm.nih.gov/articles/PMC12568067/) reports 20–30 ms processing at 640 × 480 and batch one, yet roughly 0.5–1 s from PIR to decision from idle and about 2 s from sleep.|Measure wake, first exposure and decision independently. A fast model can still miss the leading animal.|
|[Two-stage puma system](https://pmc.ncbi.nlm.nih.gov/articles/PMC12944408/) reports about four seconds from trigger to command, much spent transferring files over FTP. Table 1 estimates about 4 W for the Pi 5 with hotspot, interface and inference and 4 W for one video/IR camera, roughly 8 W combined.|Useful scale for a sensitivity test. Different species, networking and duty cycle. Exclude insecure transfers and automated deterrence from the pilot.|
|[JICA and West Bengal Forest Department report](phase-9-methods.md), pp. 15, 19–20, recorded 23 of 30 functioning units and seven needing batteries, with human triggers adding traffic.|Include all triggers and battery swaps in workload and costs. This is an operational snapshot from another state, unsuitable as a Kerala failure rate.|

A separate [endotherm and ectotherm camera study](https://pmc.ncbi.nlm.nih.gov/articles/PMC9185543/) illustrates how night LEDs change consumption. A current figure such as its reported 221 mA average needs supply voltage, measurement boundary and duty cycle before comparison in Wh.

## Shortlist for a controlled comparison

Product facts below are vendor specifications. The final column gives a proposed selection test. The [register](assets/phase-10/sources.csv) links the exact revisions.

|Candidate|Documented constraints|Test that justifies more complexity|
|---|---|---|
|[Raspberry Pi 5](https://www.raspberrypi.com/products/raspberry-pi-5/) CPU baseline|Recommended 5 V, 5 A supply. With 3 A input, downstream USB allowance normally falls from 1.6 A to 600 mA. Plan active cooling, RTC backup and a single exposed PCIe 2.0 ×1 connection.|Start here for single-view timing. Verify voltage at simultaneous modem, drive and illumination peaks. Supply capacity alone cannot predict consumption.|
|Pi 5 with [AI HAT+](https://www.raspberrypi.com/products/ai-hat/)|Hailo-8L 13 or Hailo-8 26 TOPS, specified ambient 0–50 °C. Accelerator and common NVMe add-ons compete for PCIe. [HAT+ 2](https://www.raspberrypi.com/products/ai-hat-plus-2/) advertises 40 INT4 TOPS with similar vision performance to the 26 TOPS version per vendor.|Require a successful model conversion, acceptable class recall and lower whole-event energy or tail delay. Prove the storage arrangement simultaneously.|
|[IMX500 AI Camera](https://www.raspberrypi.com/products/ai-camera/)|On-sensor processing requires compatible quantization, conversion and packaging. Sensor and lens choices become coupled to inference.|Check night sensitivity and raw evidence access. Compare with [Camera Module 3 NoIR](https://www.raspberrypi.com/products/camera-module-3/) with separate illumination and 75° or 120° diagonal view. Do not assume equivalent IR response.|
|[Jetson Orin Nano Super developer kit](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/nano-super-developer-kit/)|8 GB, advertised 67 TOPS and 7–25 W range, CSI and NVMe options. NVIDIA's R36.4.4 table for Super 8 GB lists 15 W, 25 W and MAXN_SUPER. Standard profiles differ.|Try at a powered gateway if simultaneous decoding, tracking and classification exhaust the baseline. Log exact image, profile, cooling and wall power. [Module availability through January 2032](https://developer.nvidia.com/embedded/lifecycle) does not extend to developer kits.|
|Existing [Coral Edge TPU](https://coral.ai/docs/edgetpu/models-intro/)|Unsupported graph operations can move remaining computation to the CPU.|Only worth including with compatible models and available stock. Inspect compiler partition and total latency.|

**Why no FPS ranking?** In a [deer preprint, Table 5](https://arxiv.org/pdf/2509.20318), YOLOv8n took 217 ms on Pi 5 CPU and 13 ms on AGX Xavier GPU. YOLO11m took 1,702 and 65 ms respectively. Use table latencies cautiously given discrepancies with narrative throughput. Xavier is a different device from Orin Nano. Neither this comparison nor [older edge classification work](https://doi.org/10.3390/computers11010013) settles performance for rainy IR footage of elephants, leopards or small endemic species.

Run identical source bursts through native and converted models. Keep crop, resizing and thresholds fixed for the first pass. Record decoding, preprocessing, host copies, unsupported operations, inference, suppression, tracking and file commit separately. Calibrate with representative day and IR examples outside the evaluation set. Compare paired errors including unknowns against [Phase 5](phase-5-benchmark.md) and [Phase 6](phase-6-trial.md). If classification takes too long, test sending an uncertain animal event for review while detailed classification waits. Never convert uncertainty into a confirmed threat.

## How much energy can the site support?

![Monthly daily solar resource for three distinct Kerala regional series](assets/phase-10/season.svg)

*Monthly averages from [NASA POWER daily inputs](assets/phase-10/solar-inputs.csv), 2020–2024. [Table of means and minima](assets/phase-10/months.csv). Wayanad and Silent Valley returned identical values. The regional grid cannot resolve a shaded clearing.*

At the Wayanad reference, March averaged 6.30 and July 3.84 kWh/m²/day. A constant 8 W station uses 192 Wh/day. With an illustrative 125 Wp array, half the regional sunlight reaching the panel and 70% conversion, the five-year daily average is 216.48 Wh. Surplus can spill when storage fills, then prolonged low generation can exhaust the battery.

![Days with unmet demand by area and usable battery capacity](assets/phase-10/shortfall.svg)

*Illustrative replay of 1,827 days. Each bar counts days with any deficit. [All 540 scenarios](assets/phase-10/energy.csv) include unmet energy and longest runs.*

|Regional proxy, three usable days (576 Wh)|Mean supply Wh/day|Days short|Longest consecutive run|Unmet energy share|
|---|---:|---:|---:|---:|
|Wayanad and Silent Valley|216.48|158|24|1.934%|
|Munnar|226.94|118|15|1.787%|
|Periyar|221.62|76|11|1.165%|

At the first proxy, a 100 Wp array supplies only 173.18 Wh/day on average. Increasing storage from three to five days still leaves 905 days short versus 945. A 200 Wp array with three days shows zero short days under the same assumptions. **Check access to sunlight and reduce continuous load before buying a larger pack.** A zero in this simulation gives no guarantee against canopy growth, hourly peaks, faults or a different monsoon.

For 576 usable Wh, an example nominal capacity is 576 ÷ (0.8 allowable discharge × 0.9 discharge efficiency × 0.8 retained capacity) = 1,000 Wh. These pack margins translate nameplate to usable reserve. Avoid charging the same losses twice when replacing the simplified model with measured flows. Check panel mounting feasibility, maintenance access and pack transport before considering a remote installation.

## Blanks still consume energy and storage

[Workload table](assets/phase-10/load.csv) assumes three 0.6 MB images or a 12 s clip at 4 Mb/s, 20% free space and decimal units. All triggers count, including foliage. These are scenarios without filesystem, database or retry overhead.

|Triggers/day|30 days of stills, GB|30 days of clips, GB|Days on 128 GB, clips|Still node Wh/day at 75% night|
|---:|---:|---:|---:|---:|
|50|3.375|11.25|341.33|4.169|
|500|33.75|112.5|34.13|9.294|
|2,000|135|450|8.53|26.378|

The hypothetical sleeping controller uses 0.15 W continuously, plus 30 J per capture and inference, 12 J extra per night trigger and 20 J per transmission for 10% of triggers. At 500 triggers/day, sending 30 kB previews for that fraction uses 45 MB/month before overhead. These values exclude heartbeats and retries and are not Pi measurements. Filtering after capture saves uplink traffic but leaves the initial wake and exposure bill intact.

A monthly visit fails the 2,000-clip stress case within nine days. Measure file sizes in moving rain and IR noise, project the busiest rolling interval including a missed visit and preserve a protected queue for pending incidents. If evidence retention cannot be assured, shorten the service interval or change capture mode after reassessing tracking quality.

## Decision for BioTrack

First obtain a representative camera loan, permission to export test data and a power logger. Demonstrate reliable capture and recovery at one view. Advance to the [paired field protocol](phase-10-protocol.md) only after measuring day and night performance, a network outage and simultaneous current peaks. Choose an accelerator only if it resolves a measured bottleneck. If a site cannot support timely transfer or safe servicing, keep it in the survey programme and record the warning coverage gap.
