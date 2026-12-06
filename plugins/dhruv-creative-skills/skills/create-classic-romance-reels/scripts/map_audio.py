#!/usr/bin/env python3
"""Print excerpt-relative audio onset candidates and a loudness curve as JSON."""

import argparse
from bisect import bisect_left
import json
import math
from pathlib import Path
import subprocess

import numpy as np


SAMPLE_RATE = 22050
FRAME_SIZE = 1024
HOP_SIZE = 220
MINIMUM_GAP = 0.22
LEVEL_INTERVAL = 0.5


def read_samples(media, start, duration):
    command = [
        "ffmpeg", "-nostdin", "-v", "error", "-ss", str(start), "-i", str(media),
        "-map", "0:a:0", "-ac", "1", "-ar", str(SAMPLE_RATE),
    ]
    if duration is not None:
        command.extend(["-t", str(duration)])
    command.extend(["-c:a", "pcm_f32le", "-f", "f32le", "pipe:1"])

    result = subprocess.run(command, capture_output=True, check=False)
    if result.returncode:
        error = result.stderr.decode(errors="replace").strip()
        raise ValueError(error or "FFmpeg could not decode the audio stream")
    samples = np.frombuffer(result.stdout, dtype="<f4")
    if not len(samples):
        raise ValueError("The selected excerpt contains no audio samples")
    return samples


def spectral_flux(samples):
    if len(samples) < FRAME_SIZE:
        return np.array([])

    frames = np.lib.stride_tricks.sliding_window_view(samples, FRAME_SIZE)[::HOP_SIZE]
    window = np.hanning(FRAME_SIZE)
    flux = np.zeros(len(frames))
    previous_spectrum = None

    # Batch the FFT so a full-length song stays inexpensive to analyze.
    for start in range(0, len(frames), 512):
        batch = frames[start:start + 512] * window
        magnitude = np.abs(np.fft.rfft(batch, axis=1)) / window.sum()
        spectrum = np.log1p(20 * magnitude)
        if previous_spectrum is None:
            previous_spectrum = spectrum[0]
        change = np.diff(spectrum, axis=0, prepend=previous_spectrum[None, :])
        flux[start:start + len(spectrum)] = np.maximum(change, 0).mean(axis=1)
        previous_spectrum = spectrum[-1]
    return flux


def onset_candidates(samples):
    flux = spectral_flux(samples)
    if len(flux) < 5 or flux.max() == 0:
        return []

    floor = max(1e-6, float(np.quantile(flux, 0.95)) * 0.3)
    peaks = []
    for index in range(2, len(flux) - 2):
        strength = flux[index]
        if strength < floor or strength != flux[index - 2:index + 3].max():
            continue
        local = flux[max(0, index - 50):index + 51]
        baseline = np.median(local)
        deviation = np.median(np.abs(local - baseline))
        if strength > baseline + 3 * deviation:
            peaks.append(index)

    # Keep the strongest attack when several candidates fall inside one gap.
    gap = math.ceil(MINIMUM_GAP * SAMPLE_RATE / HOP_SIZE)
    selected = []
    for index in sorted(peaks, key=lambda peak: -flux[peak]):
        pos = bisect_left(selected, index)
        if pos > 0 and index - selected[pos - 1] < gap:
            continue
        if pos < len(selected) and selected[pos] - index < gap:
            continue
        selected.insert(pos, index)

    return [
        {
            "at_s": round((index * HOP_SIZE + FRAME_SIZE / 2) / SAMPLE_RATE, 3),
            "strength": round(float(flux[index] / flux.max()), 3),
        }
        for index in selected
    ]


def level_curve(samples):
    interval_samples = int(SAMPLE_RATE * LEVEL_INTERVAL)
    curve = []
    for first in range(0, len(samples), interval_samples):
        segment = samples[first:first + interval_samples]
        rms = float(np.sqrt(np.mean(np.square(segment), dtype=np.float64)))
        curve.append({
            "from_s": round(first / SAMPLE_RATE, 3),
            "to_s": round((first + len(segment)) / SAMPLE_RATE, 3),
            "rms_dbfs": round(20 * math.log10(max(rms, 1e-6)), 1),
        })
    return curve


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("media", type=Path, help="Local audio or video file")
    parser.add_argument("--start", type=float, default=0.0, help="Source offset in seconds")
    parser.add_argument("--duration", type=float, help="Excerpt length in seconds")
    args = parser.parse_args()
    if not math.isfinite(args.start) or args.start < 0:
        parser.error("--start must be finite and at least zero")
    if args.duration is not None and (not math.isfinite(args.duration) or args.duration <= 0):
        parser.error("--duration must be finite and greater than zero")

    try:
        samples = read_samples(args.media, args.start, args.duration)
    except (OSError, ValueError) as error:
        parser.exit(1, f"Audio analysis failed: {error}\n")

    result = {
        "source_start_s": args.start,
        "excerpt_duration_s": round(len(samples) / SAMPLE_RATE, 3),
        "timestamp_basis": "seconds from excerpt start",
        "onset_candidates": onset_candidates(samples),
        "level_curve": level_curve(samples),
    }
    print(json.dumps(result, separators=(",", ":"), allow_nan=False))


if __name__ == "__main__":
    main()
