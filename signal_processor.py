import numpy as np
from scipy.signal import butter, sosfiltfilt, find_peaks
from config import *

def filter_ecg(signal, fs):
    if fs <= 0 or HIGHCUT >= fs / 2:
        raise ValueError("Invalid sampling frequency")

    if LOWCUT <= 0 or LOWCUT >= HIGHCUT:
        raise ValueError("Invalid filter settings")

    signal = np.asarray(signal, dtype=float)

    if len(signal) < 30:
        raise ValueError("Signal is too short")

    sos = butter(
        FILTER_ORDER,
        [LOWCUT, HIGHCUT],
        btype="bandpass",
        fs=fs,
        output="sos"
    )

    return sosfiltfilt(sos, signal)

def find_r_peaks(signal, fs):
    signal = np.asarray(signal, dtype=float)

    if len(signal) < 3:
        return np.array([], dtype=int)

    derivative = np.diff(signal)
    squared = derivative ** 2

    window = max(1, int(0.12 * fs))
    integrated = np.convolve(
        squared,
        np.ones(window) / window,
        mode="same"
    )

    threshold = np.mean(integrated) * 0.5

    candidates, _ = find_peaks(
        integrated,
        height=threshold,
        distance=int(0.25 * fs)
    )

    peaks = []

    for candidate in candidates:
        left = max(0, candidate - int(0.08 * fs))
        right = min(len(signal), candidate + int(0.08 * fs))

        if right <= left:
            continue

        peak = left + np.argmax(np.abs(signal[left:right]))
        peaks.append(peak)

    return np.array(sorted(set(peaks)), dtype=int)

def find_extrasystoles(peaks, fs):
    if len(peaks) < RR_WINDOW + 2:
        return [], np.array([]), 0.0

    rr = np.diff(peaks) / fs
    events = []
    premature = []

    for i in range(RR_WINDOW, len(rr)):
        average = np.mean(rr[i - RR_WINDOW:i])

        if average <= 0:
            continue

        if rr[i] < PREMATURE_THRESHOLD * average:
            index = (average - rr[i]) / average * 100

            pause = bool(
                i + 1 < len(rr)
                and rr[i + 1] >
                COMPENSATORY_PAUSE_THRESHOLD * average
            )

            events.append({
                "sample_index": int(peaks[i + 1]),
                "time_sec": round(float(peaks[i + 1] / fs), 3),
                "prematurity_index": round(float(index), 2),
                "compensatory_pause": pause
            })

            premature.append(index)

    prematurity = np.mean(premature) if premature else 0.0

    return events, rr, float(prematurity)

def analyze_signal(signal, fs=FS):
    signal = np.asarray(signal, dtype=float)

    filtered = filter_ecg(signal, fs)
    peaks = find_r_peaks(filtered, fs)

    events, rr, prematurity = find_extrasystoles(peaks, fs)

    return {
        "raw_signal": signal.tolist(),
        "filtered_signal": filtered.tolist(),
        "r_peaks": peaks.tolist(),
        "rr_intervals": rr.tolist(),
        "calculated_features": {
            "extrasystoles_count": len(events),
            "prematurity_index": round(prematurity, 2)
        },
        "detected_events": events
    }