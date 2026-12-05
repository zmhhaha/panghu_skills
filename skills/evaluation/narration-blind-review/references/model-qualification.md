# Audio model qualification

Freeze the model and runtime versions, audio preprocessing and bandwidth, tested task, prompt, control WAV hashes, expected labels, and evaluation rules. Run the controls before collecting calibration data. The controls establish eligibility to begin calibration for that route and task.

## Pair comparison

1. Play two independently labeled copies of the same decoded PCM. They should produce a tie or an explicit abstention. An asserted difference fails this control. An abstention leaves the control unresolved and cannot establish eligibility.
2. For a known difference, play the two WAVs in one order and then in reverse order in a fresh session. Use a matched control. For example, extend a confirmed internal pause with 0.9 seconds of digital silence in one WAV and add the same amount after speech in the other WAV. Preserve all speech samples and keep total duration the same.
3. Require the expected answer in both orders. The displayed choice flips with order and maps to the same underlying positive clip. Keep raw output, play order, delivery receipts, and the key. A tie, abstention, malformed answer, or wrong choice leaves the positive control failed or unresolved. Record transport separately so a model that parses both inputs can still be used to verify the integration.

## Single-WAV local event screening

Use one fresh invocation per candidate WAV and an identical task prompt. Compare blinded, independently supplied cases with the private key in the runner. Before defect calibration, verify that identical PCM receives consistent labels, that an independently tested positive is detected, and that the matching sham is clear. Avoid giving the model the case order, source transcript, or measured feature values in these requests. Use the 0.9-second matched pause control when testing gap detection, and use separate positives and shams for omitted word endings, truncation, and splices. An uncertain result on a required control keeps the task exploratory.

Report a local event type, a time range within the delivered window when supported, and `suspected`, `clear` or `uncertain` for the frozen event type. Keep the source WAV digest and source-window start/end so the workbench can seek to that area. The inference window must fit inside the verified runtime limit with context around the event. If a window boundary obscures the event, abstain and mark the short section for human review. Full-clip and cross-clip preference use the paired protocol when a route qualifies for it. For RK3588 short-window screening, surface calibrated findings in the sentence panel for human verification.

## High-frequency artifacts

Measure the original WAV spectrum for 9.6 kHz. Qualify a model for an acoustic band only when the complete input chain preserves the band and a blinded control demonstrates detection. A 16 kHz input has an 8 kHz Nyquist limit.

## Recorded route decisions

| Route | Verified behavior | Eligibility |
| --- | --- | --- |
| RK3588 CPU, LFM3-Audio-2B Q4_0, llama.cpp b12774 | Both full WAVs reached inference in both orders. The primary comparison took 24–37 seconds per request, with one abstention and one response cut off. On the same-duration 0.9-second control, the plain prompt returned `clip-1` in both orders and for identical PCM. | Integration and delivery checks only. This pinned configuration is excluded from pause and preference screening. |
| RK3588 NPU, Gemma 4 E2B with the official RKLLM v1.3.1 example | The example binds a single WAV. Its audio encoder export has 756 frames at a 10 ms hop, and its preprocessor caps the frame count. Its default window is about 7.56 seconds. A different export must be verified using an end-of-window control. | Candidate for short local events. Pending hardware inference, control results, and per-defect calibration. |

See the [Gemma 4 audio export](https://github.com/airockchip/rknn-llm/blob/f7390530443bf84f0394255a449d7cbe81e69d1c/examples/multimodal_model_demo/export/export_audio_gemma4.py#L39) and [audio preprocessing limit](https://github.com/airockchip/rknn-llm/blob/f7390530443bf84f0394255a449d7cbe81e69d1c/examples/multimodal_model_demo/deploy/src/audio_utils.cc#L158).
