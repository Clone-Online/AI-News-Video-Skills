"""Generic helpers for the daily news-video pipeline.

Config-parameterised constants and measurement/verification utilities
shared by build scripts. No brand, topic or account specifics live
here — read those from config.yaml (see templates/config.example.yaml).

Verification thresholds (tuned on real builds; keep the gates, adjust
only with evidence):
  * pause gaps: digital silence in good mixes -> gate -50 dBFS
  * sting residual: clearly audible in the intro window, buried in
    the body -> intro must exceed -40 dBFS, body at/below -40 dBFS
  * sting-window and outro waveform correlation: good mixes measure
    ~0.995-0.999; a missing/wrong segment correlates near 0 -> gate 0.9
  * outro speech presence: overall RMS well above silence -> -40 dBFS
Correlation must use a small lag search: concat/mix steps can shift
audio by a few samples, and a lag-0-only comparison fails good builds.
"""

import subprocess
import wave

import numpy as np

# --- verification gates -------------------------------------------------
PAUSE_GAP_MAX_DB = -50.0          # middle 1.0s of each 1.5s pause
STING_BODY_RESID_MAX_DB = -40.0   # sting residual in body windows
STING_INTRO_RESID_MIN_DB = -40.0  # sting residual in intro must EXCEED this
STING_WINDOW_CORR_MIN = 0.9
OUTRO_CORR_MIN = 0.9              # vs the day's freshly synthesised outro clip
OUTRO_SPEECH_MIN_RMS_DB = -40.0

PAUSE_SECONDS = 1.5


def run(cmd, **kw):
    """Run a command, raising on failure, returning CompletedProcess."""
    return subprocess.run(cmd, check=True, capture_output=True, text=True, **kw)


def ffprobe_duration(path):
    out = run([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "csv=p=0", str(path),
    ]).stdout.strip()
    return float(out)


def ffprobe_stream(path, stream="v:0"):
    """Return dict of width/height/codec_name for a stream."""
    out = run([
        "ffprobe", "-v", "error", "-select_streams", stream,
        "-show_entries", "stream=width,height,codec_name",
        "-of", "csv=p=0", str(path),
    ]).stdout.strip()
    parts = out.split(",")
    return {"codec_name": parts[0],
            "width": int(parts[1]) if len(parts) > 1 and parts[1] else None,
            "height": int(parts[2]) if len(parts) > 2 and parts[2] else None}


def decode_to_wav(src, dst, sample_rate=44100):
    """Decode any audio file to stereo WAV at a fixed rate for mixing.

    Pre-decode sting and narration to matching WAVs before mixing
    (e.g. ffmpeg amix=inputs=2:normalize=0) so sample formats match.
    """
    run(["ffmpeg", "-y", "-v", "error", "-i", str(src),
         "-ar", str(sample_rate), "-ac", "2", str(dst)])


def make_silence_wav(path, seconds, sample_rate=44100):
    run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi",
         "-i", f"anullsrc=r={sample_rate}:cl=stereo",
         "-t", str(seconds), str(path)])


def load_wav(path):
    """Load a 16-bit PCM WAV as float array shape (frames, channels)."""
    with wave.open(str(path), "rb") as w:
        frames = w.readframes(w.getnframes())
        channels = w.getnchannels()
        rate = w.getframerate()
    data = np.frombuffer(frames, dtype=np.int16).astype(np.float64) / 32768.0
    return data.reshape(-1, channels), rate


def rms_db(samples):
    """RMS level in dBFS; -999 for digital silence."""
    rms = float(np.sqrt(np.mean(np.square(samples)))) if len(samples) else 0.0
    return 20.0 * np.log10(rms) if rms > 0 else -999.0


def best_corr_lag(target, ref, start_frame, max_lag=220):
    """Best normalised correlation of ref against target[start_frame:].

    Searches lags in [-max_lag, +max_lag] samples. Returns (corr, lag).
    Use for outro/sting verification against the source clip.
    """
    ref = np.asarray(ref, dtype=np.float64).ravel()
    target = np.asarray(target, dtype=np.float64).ravel()
    ref = ref - ref.mean()
    ref_norm = np.linalg.norm(ref)
    if ref_norm == 0:
        return 0.0, 0
    best, best_lag = -2.0, 0
    for lag in range(-max_lag, max_lag + 1):
        start = start_frame + lag
        if start < 0 or start + len(ref) > len(target):
            continue
        seg = target[start:start + len(ref)]
        seg = seg - seg.mean()
        denom = np.linalg.norm(seg) * ref_norm
        if denom == 0:
            continue
        corr = float(np.dot(seg, ref) / denom)
        if corr > best:
            best, best_lag = corr, lag
    return best, best_lag


class Checker:
    """Collect verification results; finish() reports and returns pass/fail."""

    def __init__(self, name="verification"):
        self.name = name
        self.results = []

    def check(self, ok, name, detail=""):
        self.results.append((bool(ok), name, detail))
        print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f"  ({detail})" if detail else ""))
        return bool(ok)

    def finish(self):
        failed = [r for r in self.results if not r[0]]
        print(f"{self.name}: {len(self.results) - len(failed)}/{len(self.results)} passed")
        return not failed
