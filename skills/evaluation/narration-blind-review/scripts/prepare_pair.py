"""Prepare two local blind listening rounds from a pair of PCM WAV files."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import random
import shutil
import tempfile
import wave


def wav_copy(source, destination):
    source = source.resolve(strict=True)
    pcm_digest = hashlib.sha256()
    with source.open('rb') as original:
        with wave.open(original, 'rb') as reader:
            sample_format = {
                'channels': reader.getnchannels(),
                'sample_width_bytes': reader.getsampwidth(),
                'sample_rate_hz': reader.getframerate(),
            }
            frames = reader.getnframes()
            if reader.getcomptype() != 'NONE' or frames <= 0 or sample_format['sample_rate_hz'] <= 0:
                raise ValueError(f'{source}: expected a nonempty PCM WAV')
            frame_size = sample_format['channels'] * sample_format['sample_width_bytes']
            with wave.open(str(destination), 'wb') as writer:
                writer.setnchannels(sample_format['channels'])
                writer.setsampwidth(sample_format['sample_width_bytes'])
                writer.setframerate(sample_format['sample_rate_hz'])
                remaining = frames
                while remaining:
                    count = min(remaining, 65536)
                    block = reader.readframes(count)
                    if len(block) != count * frame_size:
                        raise ValueError(f'{source}: truncated PCM data')
                    pcm_digest.update(block)
                    writer.writeframesraw(block)
                    remaining -= count
                if reader.readframes(1):
                    raise ValueError(f'{source}: incomplete PCM frame')
        original.seek(0)
        source_sha256 = hashlib.file_digest(original, 'sha256').hexdigest()
    with destination.open('rb') as rebuilt:
        wav_sha256 = hashlib.file_digest(rebuilt, 'sha256').hexdigest()
    return sample_format, {
        'source_path': str(source),
        'source_sha256': source_sha256,
        'wav_sha256': wav_sha256,
        'pcm_sha256': pcm_digest.hexdigest(),
        'frames': frames,
        'duration_seconds': frames / sample_format['sample_rate_hz'],
    }


def prepare_pair(input_x, input_y, output, seed=None):
    output = output.absolute()
    if output.exists() or output.is_symlink():
        raise ValueError(f'Output already exists: {output}')
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='.blind-pair-', dir=output.parent) as temporary:
        staging = Path(temporary)
        inputs = {}
        format_x, inputs['X'] = wav_copy(input_x, staging / 'X.wav')
        format_y, inputs['Y'] = wav_copy(input_y, staging / 'Y.wav')
        if format_x != format_y:
            raise ValueError(f'Input sample formats differ: {format_x} and {format_y}')

        order = ['X', 'Y']
        (random.SystemRandom() if seed is None else random.Random(seed)).shuffle(order)
        ready = staging / 'ready'
        rounds = {}
        for round_index, labels in enumerate((order, order[::-1]), 1):
            round_name = f'round-{round_index}'
            folder = ready / round_name
            folder.mkdir(parents=True)
            rounds[round_name] = {}
            for clip_index, label in enumerate(labels, 1):
                filename = f'clip-{clip_index}.wav'
                shutil.copyfile(staging / f'{label}.wav', folder / filename)
                rounds[round_name][filename] = label

        private = {'sample_format': format_x, 'inputs': inputs, 'rounds': rounds}
        descriptor = os.open(ready / 'private.json', os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(descriptor, 'w', encoding='utf-8') as stream:
            json.dump(private, stream, ensure_ascii=False, indent=2)
            stream.write('\n')
        if output.exists() or output.is_symlink():
            raise ValueError(f'Output already exists: {output}')
        ready.rename(output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input_x', metavar='INPUT_X', type=Path)
    parser.add_argument('input_y', metavar='INPUT_Y', type=Path)
    parser.add_argument('output_dir', metavar='OUTPUT_DIR', type=Path)
    parser.add_argument('--seed', type=int, help='Reproduce the order of the first round')
    args = parser.parse_args()
    try:
        prepare_pair(args.input_x, args.input_y, args.output_dir, args.seed)
    except (OSError, ValueError, EOFError, wave.Error) as error:
        parser.exit(1, f'{parser.prog}: {error}\n')
    print(f'Prepared round-1 and round-2 in {args.output_dir}')


if __name__ == '__main__':
    main()
