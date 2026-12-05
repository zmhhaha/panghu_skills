# Narration blind review protocol

## Prepare the pair

Record a case ID and freeze the comparison, source WAV checksums, intended variable, clip coverage, playback processing, and rubric version. Use the same context and playback encoding across candidates. Document integrated loudness and true peak. Level-match when loudness is outside the comparison. For the sound learning pause study, require the documented difference below 1 LU and use the same confirmed anchor. The existing 100 ms main and 50–100 ms exploratory limits belong to that study's sample selection.

Use `python scripts/prepare_pair.py INPUT_X INPUT_Y NEW_OUTPUT_DIR` from the skill folder for matched PCM WAVs. It creates two rounds with reversed order and fresh WAV headers. The runner retains `private.json` and delivers only the audio files labeled `clip-1` and `clip-2`. Start each round in a new isolated session with neutral labels. Send no prior conversation, shared memory, or previous response ID from another round. Use a fresh request ID for every call. For stateless providers, the runner may assign a round session ID and reconstruct only the allowed context. Keep source filenames, condition names, reference scores, preparation notes, objective metrics, and the other round outside the listening prompt. PCM preparation preserves the signal. Apply required level treatment before preparing the pair and retain its measurements.

For three-way tests, select the prespecified pairs independently. In the sentence-flow study, A–B evaluates the two production paths, B–C evaluates the combined edge trim and target pauses using the same sentence WAVs, and A–C evaluates the full workflow. Retain the pairing plan outside the judge input.

## Verify the audio route

Choose an approved model endpoint with native audio input. Record model ID and version, input modality, inference settings, prompt and rubric versions, encoding, sample rate, channels, delivered duration, and attachment order. Freeze source, prepared, and delivered audio digests separately when the route transcodes. Keep round session and request IDs with their input digest and record a digest of the private unblinding map. A path, waveform, transcript, model self-report, or playback in a separate UI cannot establish audio delivery to the evaluator. If an endpoint did not deliver the complete pair as audio, use `objective_only`; report measurements with their method and scope. Leave subjective ratings, heard claims, and preference unset.

Use fresh, fixed controls to qualify each audio route, such as an identical pair and a known edited pause, pronunciation error, or splice. Include a narrowband defect control when scoring that defect. Keep control labels private. A receipt-backed audio route without a passed calibration may produce exploratory scores only.

### Objective measurements

Run `python scripts/measure_pair.py PAIR_DIR --case-id CASE_ID` with FFmpeg available on PATH. The tool verifies the anonymous WAV checksums against the private manifest and emits schema-shaped JSON with duration, integrated loudness, true peak and quiet regions. It retains the PCM files as prepared. Add other verified measurements when the comparison requires them.

Record the method and units for each measurement. Store any quiet-region start and end as seconds with the region named in the scope. Treat the threshold as an instrument setting and qualify a semantic pause with an aligned or confirmed anchor. Leave missing measurements blank. Report a spectral defect only when supported by a frequency measurement or native audio listening evidence.

## Collect each round

Send this instruction with anonymous clip attachments, adapting only the planned scoring dimensions:

> Listen to the supplied audio. Report a score of 1–5 for naturalness, intelligibility, and phrase timing for each clip you can evaluate. Identify any audible word ending loss, splice, or high-frequency artifact with approximate time evidence. Choose clip-1, clip-2, tie, or insufficient. Use tie when you can judge the clips and have no preference. Use insufficient when you have inadequate evidence. Base claims on what you can hear. If you cannot access or hear the clips, say so.

When comprehension is in scope, ask in both rounds. The first request of each round contains only its first clip and the frozen question. Lock the raw answer before submitting the second clip in that round. The scoring request has a new request ID within the same round and carries both clips in the order set for that round. Keep the answer key, source script and ASR out of the listening context. Score each answer separately after locking. Use only the round-1 first-clip answer for the main accuracy measure, with the first candidate balanced across cases. The round-2 answer is a paired diagnostic on the other candidate. Use original text or ASR in a separate diagnostic pass.

| Score | Naturalness | Intelligibility | Phrase timing |
| --- | --- | --- | --- |
| 1 | Highly mechanical or distracting | Frequently hard to understand | Frequent loss of phrase structure |
| 3 | Understandable delivery with audible stiffness | Mostly clear with local difficulty | Structure clear with some distracting breaks |
| 5 | Natural, coherent delivery for the context | Effortless to understand | Boundaries and pacing support meaning |

Use 2 and 4 for intermediate judgments. Record unsupported dimensions as null. Use only time ranges the evidence supports and flag uncertainty when timestamps are approximate. Keep model ratings distinct from human MOS. Quiet intervals, ASR errors, and narrowband peaks are measurements with their own scope. An audible pause, spoken mistake, or heard hiss requires listening evidence.

## Combine and calibrate

Map each round's choice to the same candidate IDs using the private manifest. Consistent choices or two ties can be summarized together. A tie in only one order, a missing round, an abstention, or contradictory preferences makes the combined verdict `insufficient`. Preserve both raw results. The organizer fills the schema's audio receipts from the runtime, with the receipts in playback order. Validate unique sessions and requests, unique rounds and clip IDs, reversed candidates, matching ordered delivered hashes and receipt durations, and observation ranges within the delivered media. If comprehension is in scope, verify that the answer request belongs to its round and uses the first clip delivered in that round before the scoring request. Fill the objective measurements independently. Repeated runs of a model are observations of the same evaluator.

Freeze the thresholds and denominators in [the calibration plan](calibration.md) before running the held-out cases. Model results support triage for calibrated dimensions and timestamped re-listening. Human blind listening provides the perceptual effect conclusions for sentence flow, recipe comparisons, rewriting and filtering. Keep model results in a separate table and retain conflicts for diagnosis. Human judgments govern effect conclusions and formal adoption. Keep historical results tied to the evaluator and calibration used at the time.
