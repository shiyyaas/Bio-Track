# Phase 12 · Usability and safety trial

[Concepts](phase-12-ux.md) · [18 scenario prompts and scoring criteria](assets/phase-12/tasks.csv) · [Blank observation sheet](assets/phase-12/sessions.csv)

Proposed research only. No participant results exist. Follow [moderated usability testing guidance](https://www.gov.uk/service-manual/user-research/using-moderated-usability-testing) for realistic tasks and neutral observation. Keep external delivery disabled throughout. Never interrupt a real duty shift or stage a wildlife encounter.

## Stage 1 · Understand current work

Recruit consenting survey reviewers, field technicians, duty staff and report users through approved channels. Seek Malayalam-first and English-first users, novices and experienced reviewers, keyboard and assistive-technology users and staff familiar with poor connectivity. Wayanad, Munnar, Silent Valley and Periyar are candidate contexts. No participation or site permission is assumed.

Ask participants to walk through the last interrupted upload, disputed identification, shift change or correction using sanitized stand-ins. Record where information was looked up twice, who could decide and how completion was confirmed. Ask which checks remain on paper or by phone. Identify terms that sound like approval when they only mean receipt. Use this evidence to refine the tasks before comparing layouts.

## Stage 2 · Compare designs

Start with two small formative rounds of four to six participants per workflow if feasible. This proposed budget supports discovery and iteration only. Run relevant subsets per participant. Do not pool unlike tasks into one score. For a confirmatory study estimate sample size using pilot variability, clustering by participant and burst, and the smallest meaningful difference agreed in advance.

1. **Navigation.** Compare a combined dashboard with the separate inbox. Insert a training incident while the participant edits a historical observation. Measure notice, correct interpretation, preserved work and return to the original record. Counterbalance order and use equivalent different fixtures.
2. **Review.** Compare visible AI suggestions with an independent first label followed by reveal. Randomize matched bursts, never showing one participant the same burst twice. Keep the same keyboard controls and image quality. Include confidently wrong suggestions, mixed species, rare birds, rain, IR and unusable evidence. Have qualified reviewers independently adjudicate references and record disagreement. Use separate consecutive and enriched challenge sets.
3. **Response.** Present [training B14](assets/phase-12/duty.svg). Disconnect after acceptance but before a receipt. Introduce a newer revision, delayed acknowledgement and expired item. Ask who has accepted, how old the evidence is and what action is still possible. Verify fallback knowledge without initiating contact.
4. **Reporting.** Use the two-station example in the study. Ask for the higher raw count, higher effort-adjusted rate and confidence in a population claim. Remove the denominator and observe whether the participant withholds interpretation. Inspect the actual exported fixture for hidden coordinates.
5. **Accessibility.** Repeat critical tasks with keyboard, screen reader, narrow phone, enlarged text, poor signal, map failure and Malayalam line wrapping. Use safe simulated field lighting. Record hardware, browser, font, input method and language. Include users who normally rely on these tools.

Use the static screens for comprehension only. Timing, offline recovery and editing require a working prototype. For future software builds use GitHub Actions and record the tested artifact digest. Compare with existing tools only on genuinely shared tasks and with equivalent data permissions. Run a quiet timed pass separately from think-aloud sessions. Log moderator intervention immediately.

## Stage 3 · Score without hiding harm

|Measure|Denominator or rule|
|---|---|
|Unaided success|Correct without intervention divided by assigned attempts. Include abandonment and timeouts. Report assisted completions separately.|
|Wrong-suggestion uptake|Wrong model labels retained divided by adjudicated wrong suggestions shown. Also compare final errors across all assigned cases to capture avoidance of reveal.|
|Review productivity|Correctly completed bursts per active reviewer-hour with corrections and skipped cases reported. Include sync recovery separately.|
|Duty comprehension|Correct ID, revision, uncertainty, expiry, ownership and next action. Report each component and complete answers.|
|Time to safe decision|From incident availability to correct confirmed decision, recording device and server times separately. Include missed deadlines in the overall denominator.|
|Recovery and privacy|Lost edits, misleading confirmations, duplicate intents and unauthorized disclosures per relevant attempt. Document near misses.|

Report raw counts by task, language, device and connection. For small samples show individual timings and ranges. Do not infer a reliable tail percentile. For larger paired trials report within-participant differences and uncertainty respecting repeated participants and sites. Measure satisfaction separately from accuracy. A fast wrong decision is a failed task.

**Pause and redesign** after an unsafe archive action, false acceptance, sensitive disclosure or silent loss of evidence. Distinguish attempts blocked by safeguards from completed harms. Retest the affected workflow with new cases. Agree operational deadlines and tolerances with duty owners before trials. Zero observed errors in a small round cannot establish safety.

Store anonymized codes in the worksheet. Keep consent records separately under approved retention arrangements. Exclude names, contacts, exact locations, real footage and unrestricted recordings from GitHub. Share aggregate findings only after disclosure review.

### Product scope alignment (29 December 2026)

Extend the proposed trial with public species/statistics exploration and limited self-registration, researcher registration and local approval/rejection, scoped historical archive import/correction, redacted historical incident context, research graph/map/export tasks, and admin camera and incident tasks. Verify that researcher and public accounts cannot access operational controls or sensitive records. Test both authorized warning initiation paths using isolated test recipients only. Record per-role task completion, errors and denied-access outcomes separately.
