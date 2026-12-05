# Signal Filter Design and Verification

![tests](https://github.com/dr-davismunene/signal-filter-design/actions/workflows/tests.yml/badge.svg)

Butterworth digital filters whose frequency response is **measured**, not just predicted. Pure tones are passed through each filter, and the fitted output amplitude is compared with the response computed from the coefficients.

**Origin.** This is an open reference implementation of signal and frequency-response material from my teaching of *Waves and Optics* and *Engineering Physics* at the Technical University of Kenya (2023–2025). The code here was written in 2026 as a clean, tested version.

![Designed response versus tone measurements](docs/filter_demo.png)

## What it does

- `design(kind, order, cutoff, fs)` builds low-pass, high-pass, band-pass or band-stop Butterworth filters as second-order sections, which stay numerically stable at high order. It rejects cutoffs at or beyond the Nyquist frequency.
- `designed_response` gives the gain from the coefficients.
- `measured_gain` filters a pure tone, discards the transient, and fits the steady-state amplitude by least squares.
- `is_stable` confirms that every pole lies inside the unit circle.

## What the tests check

| Test | Expectation |
|---|---|
| Stability | All poles inside the unit circle, for every filter type |
| Cutoff | Gain at the cutoff is −3.01 dB |
| Measurement versus design | Agreement within 0.05 dB at five frequencies |
| Roll-off | 20·n dB per decade for an order-n filter |
| Band-pass | Passes the centre frequency; rejects out-of-band tones by more than 40 dB |
| Input validation | Invalid cutoffs raise `ValueError` |

## Run it

```bash
pip install -r requirements.txt
pytest -q
PYTHONPATH=src python examples/demo.py     # regenerate docs/filter_demo.png
```

## Example

```python
from filterlab import design, measured_gain, designed_response

sos = design("lowpass", order=4, cutoff=1000, fs=8000)
print(measured_gain(sos, 1500, fs=8000), designed_response(sos, [1500], fs=8000))
```

## Author

Dr. Davis Munene, PhD Physicist and Computational Researcher
[Portfolio](https://dr-davismunene.github.io) · [LinkedIn](https://www.linkedin.com/in/dr-davis-munene-449544447/)

Licence: MIT
