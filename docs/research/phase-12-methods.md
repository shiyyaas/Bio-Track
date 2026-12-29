# Phase 12 · Evidence, limitations and design checks

[Study](phase-12-ux.md) · [Trial plan](phase-12-trial.md) · [21 sources](assets/phase-12/sources.csv) · [Search log](assets/phase-12/search.csv)

## Review method

Targeted review on 29 December 2026 UTC against cb20516. [Phase 4](phase-4-competitors.md) covered competing platforms. [Phase 11](phase-11-protocol.md) specified system boundaries. The unresolved question was what a person sees, understands and can safely do when those systems disagree.

All three Exa searches reached the free service limit. Retrieved primary product guides, standards and research directly. Europe PMC returned 18 titles for the recorded query. Selected two full papers for downstream consequences of review errors. Excluded unrelated domains and papers without a useful workflow or interpretation question. This is a purposive review. No pooled usability effect, Kerala baseline, interface inspection inside a signed-in account or accessibility certification is claimed.

## Evidence to design decision

|Evidence and scope|Implication and limitation|
|---|---|
|[Wildlife Insights guide](https://www.wildlifeinsights.org/get-started), sequence and tool pages, AddaxAI and Connect documentation linked in the [study](phase-12-ux.md)|Review scope, shortcuts, offline work and resumable archive imports are realistic comparator features. Documentation cannot establish how fast or safely Kerala staff use them.|
|[Buçinca et al.](https://arxiv.org/abs/2102.09692), abstract, 199 participants|Interventions requiring more deliberation reduced overreliance relative to simple explanations. The most effective designs received poorer subjective ratings. Measure both error and friction. This does not establish the preferred wildlife workflow.|
|[Amershi et al.](https://www.microsoft.com/en-us/research/publication/guidelines-for-human-ai-interaction/), publication abstract|The 18 guidelines included evaluation by 49 practitioners across 20 products. Apply the general approach by making limits and correction paths visible. Local task performance remains unknown.|
|[Camera-trap interaction study](https://pmc.ncbi.nlm.nih.gov/articles/PMC12823160/)|The authors report up to 10% of pairwise plant–animal interactions missed with their computer vision approach, varying by focal species and plant. Preserve the sequence and audit rejected cases. This is an interaction outcome, never a Kerala detector error estimate.|
|[Nocturnal at Noon?](https://pmc.ncbi.nlm.nih.gov/articles/PMC13107271/)|Simulations and an empirical BirdNET example show how false positives can alter diel inference. Show verification coverage by hour. The empirical example concerns acoustic classifications, so transfer the caution only.|
|[UK chart guidance](https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-charts/) and [W3C complex images](https://www.w3.org/WAI/tutorials/images/complex/)|Direct labels and equivalent explanations reduce dependence on colour matching. Use tables and summaries for maps and distributions.|
|[GOV.UK banners](https://design-system.service.gov.uk/components/notification-banner/) and [ARIA alert guidance](https://www.w3.org/WAI/ARIA/apg/patterns/alert/)|Avoid stacking transient banners and moving keyboard focus on ordinary notifications. Urgent response needs its own persistent queue and operational fallback.|
|[Leaflet accessibility examples](https://leafletjs.com/examples/accessibility/)|Keyboard navigation requires discoverability. Test hints, controls and a synchronized list independently of the selected map library.|

## Accessibility checks for a future implementation

[WCAG 2.2](https://www.w3.org/TR/WCAG22/) supplies the proposed AA baseline. The following is a risk-based subset. Verify [GIGW 3.0](https://guidelines.india.gov.in/) applicability and procurement criteria separately with the Indian government owner.

|Criteria|BioTrack acceptance check|
|---|---|
|1.4.1, 1.4.3, 1.4.11|Text or shape accompanies status colour. Normal text at least 4.5 to 1, large text at least 3 to 1, relevant non-text indicators at least 3 to 1 subject to criterion exceptions. Test states including focus.|
|1.4.4, 1.4.10|At 200% text size and 320 CSS pixel width verify forms and surrounding content remain operable. Two-dimensional maps may require their own viewport. Keep alternative results accessible.|
|2.1.1, 2.1.4, 2.4.7, 2.4.11|Keyboard-only editing and visible focus. Sticky actions must not obscure the focused control. Check character shortcuts during Malayalam input.|
|2.5.7, 2.5.8|Provide [single-pointer alternatives to dragging](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html) separately from keyboard access. The AA minimum is 24 × 24 CSS pixels with exceptions. Trial 48 × 48 for frequent field controls as a design choice.|
|3.1.1, 3.1.2, 4.1.3|Set [document and passage languages](https://www.w3.org/International/questions/qa-html-language-declarations). Test English and Malayalam voices on available devices. Expose [status updates](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html) without moving focus.|
|3.3.1, 3.3.3|Identify invalid time, impossible deployment and unsaved changes in text. Preserve valid values and suggest recovery where safe.|

The [Indic Layout Requirements draft](https://www.w3.org/TR/ilreq/) illustrates Malayalam clusters. Its draft status and broad scope make native-speaker checks essential. Test conjuncts, vowel signs, truncation, text expansion, copy and paste, search variants and font fallback. Review the [existing bilingual training strings](assets/phase-9/messages.csv) before use. A language toggle alone cannot establish comprehension.

## Reproduction and rights

The [survey SVG](assets/phase-12/survey.svg) uses [synthetic counts](assets/phase-12/survey.csv). Bar lengths equal five SVG units per burst with a common zero and 62-burst maximum. The [duty SVG](assets/phase-12/duty.svg) represents alternate connectivity states of one fabricated incident. Both are original static illustrations. The SVG text is editable. No photographs, screenshots, field identifiers or external assets are embedded.

For the [ten selected pairs](assets/phase-12/contrast.csv), convert each 8-bit sRGB channel to 0–1, linearize using the WCAG breakpoint 0.04045 and calculate relative luminance with weights 0.2126, 0.7152 and 0.0722. Contrast equals (lighter + 0.05) divided by (darker + 0.05). Minimum rounded result 6.327 to 1. From the repository root reproduce the arithmetic with the [standard-library script](assets/phase-12/contrast.py).

```sh
python3 docs/research/assets/phase-12/contrast.py | diff - docs/research/assets/phase-12/contrast.csv
```

Ratios cover solid fill values only. Zoom, browser rendering, glare, interactive states and assistive technology were not tested. Third-party sources are linked and summarized in original language under their respective terms. No third-party content licence or redistribution permission is assumed. The task prompts, worksheet and calculations are original.

### Product scope alignment (29 December 2026)

The [updated product scope](../../CORE.md#users-access-and-deployment) includes public education with limited self-registration, approved researcher archive import/review and analytics and Forest Department administration. The existing UX research does not establish usability or access safety for all three experiences.
