"""Butterworth filter design and verification by tone measurement.

A designed response comes from the filter coefficients. A measured response
comes from passing pure tones through the filter and fitting the output
amplitude. Agreement between the two is the check that the implementation
does what the design says.
"""
from __future__ import annotations

import numpy as np
from scipy import signal


def design(kind, order, cutoff, fs):
    """Return second-order sections for a Butterworth filter.

    kind: 'lowpass', 'highpass', 'bandpass' or 'bandstop'.
    cutoff: a frequency in Hz, or a (low, high) pair for band filters.
    """
    nyquist = fs / 2
    edges = np.atleast_1d(np.asarray(cutoff, float))
    if np.any(edges <= 0) or np.any(edges >= nyquist):
        raise ValueError(f"cutoff {cutoff} Hz must lie strictly between 0 and the Nyquist frequency {nyquist} Hz")
    if kind in ("bandpass", "bandstop") and edges.size != 2:
        raise ValueError("band filters need a (low, high) cutoff pair")
    return signal.butter(order, edges if edges.size > 1 else edges[0], btype=kind, fs=fs, output="sos")


def designed_response(sos, freqs, fs):
    """Gain magnitude from the filter coefficients at the given frequencies."""
    _, h = signal.sosfreqz(sos, worN=np.asarray(freqs, float), fs=fs)
    return np.abs(h)


def measured_gain(sos, freq, fs, cycles=400, settle_fraction=0.5):
    """Pass a unit sine tone through the filter and fit the steady-state amplitude.

    The first part of the output is discarded so the transient has decayed,
    then the amplitude is found by least squares on sine and cosine terms.
    """
    duration = cycles / freq
    t = np.arange(0, duration, 1 / fs)
    y = signal.sosfilt(sos, np.sin(2 * np.pi * freq * t))
    keep = t >= settle_fraction * duration
    basis = np.column_stack([np.sin(2 * np.pi * freq * t[keep]), np.cos(2 * np.pi * freq * t[keep])])
    coef, *_ = np.linalg.lstsq(basis, y[keep], rcond=None)
    return float(np.hypot(*coef))


def is_stable(sos):
    """True when every pole lies strictly inside the unit circle."""
    _, poles, _ = signal.sos2zpk(sos)
    return bool(np.all(np.abs(poles) < 1.0))
