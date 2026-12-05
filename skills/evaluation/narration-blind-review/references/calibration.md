# Narration listening calibration v1

Apply the [qualification controls](model-qualification.md) before using these pilot thresholds per dimension. Pair-based metrics apply to the paired task. For independent single-WAV events, use coverage and per-defect errors. Freeze the protocol, cohort, denominators, timestamp tolerance, human rubric, lane versions, and analysis plan before opening the held-out labels. Develop prompts on a separate set. A change after opening the labels requires a new held-out set.

## Cohorts and reference labels

- Target 30–50 independent held-out case pairs per claimed dimension, at least 30 pairs eligible under the human reference and input protocol, across at least three voice settings and three subject areas. Keep versions of the same recording or script together in the development or held-out set. Take uncertainty at the original case or script level.
- For defects, include at least 15 independently labeled positive cases and 15 negative cases per type. Report positive and negative denominators and uncertainty. Include normal breathing, clean silence, sibilants, and deliberate emphasis or rhetorical pauses as hard negatives for the relevant type. Spread positive edits across the start, middle, and end of a clip.
- Collect human ballots under the same blind rubric and record inter-rater agreement and vote counts. A reference preference is a strict majority of X, Y, or tie. Keep cases without a majority in the coverage and disagreement report. Agreement uses only cases with a human reference.
- Use paired cases for comprehension. Human raters answer once per script on first exposure, with comparable counts by candidate. Assign the model's round-1 first clip in balanced blocks and freeze that assignment before running. Round 2 answers a matched question on the other candidate and contributes only version-level diagnostic data.

## Gates

| Metric | Pilot threshold and denominator |
| --- | --- |
| Preference and comparative naturalness | At least 70% exact agreement with the human majority X/Y/tie across all held-out cases with an applicable reference. Treat missing or insufficient model verdicts as mismatches. Compute separately for each question. Report the full confusion table, the directional subset, and descriptive Cohen's κ with uncertainty. |
| Usable coverage | At least 80% of all eligible pairs have usable results on the claimed dimension. For preference this requires a final X/Y/tie after combining both rounds. Report abstentions and route failures. |
| Order reversal | At most 20% X↔Y reversals after decoding the two rounds, among pairs with directional votes in both rounds. Report the count and denominator. Also report any differing valid X/Y/tie votes among pairs with two usable votes. Investigate protocol and prompt when this conflict rate exceeds 25%. |
| Word-ending loss and splice detection | Per defect type, at most 10% missed positive opportunities and 15% false alarms on assessed negative opportunities. Report negative coverage separately. Evaluate once per candidate and defect type per independent case. Treat unavailable positive responses as misses and report coverage. Match known events one-to-one by type with an onset tolerance of 250 ms for the pilot. Report unlocalized alerts, false alarms, and timestamp error independently. |
| Comprehension | Absolute difference between the model's round-1 first-clip accuracy and the matched human first-exposure accuracy is at most 5 percentage points. Freeze questions and acceptable answers, compare the same candidate per case, and report paired uncertainty. |

Report case-level counts and confidence intervals. Samples below the frozen plan or dimensions without trustworthy positive and negative controls stay exploratory. Pilot agreement supports triage in the tested conditions. Formal workflow effects and production adoption are recorded through human review.

## Calibration identity

Record dimension, case manifest, positive and negative counts, human labels and agreement, scores with uncertainty, allowed voice and scenario scope, and threshold version under the calibration ID. Bind the record to the evaluator version, input pipeline, Skill and prompt versions, inference parameters, and scoring rubric. A changed binding requires a fresh calibration for the affected dimensions. Keep historical results and mark their calibration as stale for the current setup. Present current scores as `exploratory_audio` while recalibration is pending.
