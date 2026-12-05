"""Produce docs/filter_demo.png: designed response versus tone measurements."""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from filterlab import design, designed_response, measured_gain

fs = 8000.0
f = np.logspace(1, np.log10(3900), 400)
tones = np.logspace(np.log10(40), np.log10(3500), 18)
fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.2), sharey=True)
cases = [("lowpass", 1000, "Low-pass, fc = 1 kHz"), ("bandpass", (300, 900), "Band-pass, 300–900 Hz")]
for ax, (kind, cut, title) in zip(axes, cases):
    for order, colour in ((2, "#9bb4e0"), (4, "#5b8def"), (8, "#1f3f80")):
        sos = design(kind, order, cut, fs)
        gain_db = 20 * np.log10(designed_response(sos, f, fs) + 1e-12)
        ax.semilogx(f, gain_db, color=colour, label=f"order {order}, designed")
        ax.semilogx(tones, [20 * np.log10(measured_gain(sos, t, fs) + 1e-12) for t in tones], "o", ms=3.5, color=colour)
    ax.axhline(-3, color="grey", ls=":", lw=0.8)
    ax.set(title=title, xlabel="frequency (Hz)", ylim=(-80, 5))
    ax.grid(alpha=0.3, which="both")
axes[0].set_ylabel("gain (dB)")
axes[0].legend(fontsize=8, title="dots: measured with tones", title_fontsize=8)
fig.tight_layout()
out = Path(__file__).resolve().parents[1] / "docs" / "filter_demo.png"
fig.savefig(out, dpi=130)
print("saved", out)
