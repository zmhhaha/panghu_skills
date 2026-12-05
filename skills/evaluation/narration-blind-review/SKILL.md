---
name: narration-blind-review
description: Run blinded A/B reviews of spoken narration and TTS audio, including pauses, pacing, articulation, splice artifacts, and narrowband noise. Use for audio comparisons in sound learning or formal video production.
metadata:
  version: "0.1.0"
---

Prepare matched WAV clips and keep the original-to-clip mapping outside the listening context. For local PCM WAV pairs, run [prepare_pair.py](scripts/prepare_pair.py) with two input WAVs and a new output directory. Give each evaluator only that round's neutral clips and prompt.

Read [the listening protocol](references/protocol.md) for evidence, scoring, and order controls. Return results in the shape defined by [the result schema](references/result.schema.json).

- With a verified native audio input route, collect a blind result for each presentation order in independent contexts. When comprehension is tested, collect the first-clip answer before providing the second clip or transcript.
- When actual audio input is missing, fails, or only exposes ASR or measurements, use `objective_only`. For a prepared local pair, run [measure_pair.py](scripts/measure_pair.py) to get a measurement-only JSON result. Leave listening results empty. For a new or changed audio route that accepts audio, perceptual scores stay exploratory until calibrated.
- Unblind after both rounds are recorded. Treat order reversal with conflicting preferences as inconclusive. Keep automatic judgments available for triage and timestamped review. Formal adoption stays with the human reviewer.
