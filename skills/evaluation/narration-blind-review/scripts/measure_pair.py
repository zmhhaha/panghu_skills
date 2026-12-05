"""Measure a prepared narration pair and emit an objective-only report."""

import argparse
import hashlib
import json
import math
from pathlib import Path
import re
import subprocess


VERSION = "0.1.2"
QUIET_FILTER = "silencedetect=noise=-45dB:d=0.08"
LOUDNESS_FILTER = "loudnorm=print_format=json"
CLIPS = ("clip-1.wav", "clip-2.wav")


def finite_number(value):
    number = float(value)
    return number if math.isfinite(number) else None


def measure(wav, candidate, record):
    with wav.open("rb") as audio:
        if hashlib.file_digest(audio, "sha256").hexdigest() != record["wav_sha256"]:
            raise ValueError(f"Audio digest differs from the manifest: {wav}")

    analysis = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostdin", "-i", str(wav), "-af",
         f"{QUIET_FILTER},{LOUDNESS_FILTER}", "-f", "null", "-"],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    if analysis.returncode:
        raise ValueError(f"FFmpeg could not analyze {wav}: {analysis.stderr.strip()}")
    loudness_match = re.search(r'\{\s*"input_i"\s*:[^{}]+\}', analysis.stderr)
    if loudness_match is None:
        raise ValueError(f"FFmpeg did not return its loudness measurements: {wav}")
    loudness = json.loads(loudness_match.group())
    rows = [
        ("duration", round(record["duration_seconds"], 3), "s", "PCM sample count", "full clip"),
        ("integrated_loudness", finite_number(loudness["input_i"]), "LUFS", "FFmpeg loudnorm", "full clip"),
        ("true_peak", finite_number(loudness["input_tp"]), "dBTP", "FFmpeg loudnorm", "full clip"),
    ]
    quiet_events = re.findall(r"silence_(start|end):\s*([-+.\deE]+)", analysis.stderr)
    for index, (edge, time) in enumerate(quiet_events):
        scope = f"threshold-based quiet region {index // 2 + 1}"
        rows.append((f"quiet_{edge}", finite_number(time), "s", QUIET_FILTER, scope))
    return [
        dict(candidate=candidate, metric=metric, value=value, unit=unit, method=method, scope=scope)
        for metric, value, unit, method, scope in rows
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pair_dir", type=Path)
    parser.add_argument("--case-id", required=True)
    args = parser.parse_args()

    try:
        manifest = json.loads((args.pair_dir / "private.json").read_text(encoding="utf-8"))
        mapping = manifest["rounds"]["round-1"]
        if not args.case_id.strip() or {mapping[name] for name in CLIPS} != {"X", "Y"}:
            raise ValueError("Expected a nonempty case ID and two distinguishable candidate IDs")
        objective = []
        for name in CLIPS:
            candidate = mapping[name]
            wav = args.pair_dir / "round-1" / name
            objective.extend(measure(wav, candidate, manifest["inputs"][candidate]))
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(1, f"{parser.prog}: {error}\n")

    print(json.dumps({
        "schema": "panghu.narration-blind-review.result.v1",
        "case_id": args.case_id,
        "skill_version": VERSION,
        "mode": "objective_only",
        "reason": "This run measured the WAVs locally and collected no evaluator listening results.",
        "evaluator": None,
        "objective": objective,
        "rounds": [],
        "verdict": None,
    }, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
