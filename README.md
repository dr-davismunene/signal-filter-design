# Signal Filter Design and Verification

[![tests](https://github.com/dr-davismunene/signal-filter-design/actions/workflows/tests.yml/badge.svg)](https://github.com/dr-davismunene/signal-filter-design/actions/workflows/tests.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24863506.svg)](https://doi.org/10.5281/zenodo.24863506)
![Python](https://img.shields.io/badge/python-3.10%20%7C%203.11%20%7C%203.12-blue)
![License: MIT](https://img.shields.io/badge/license-MIT-green)
![Code style: ruff](https://img.shields.io/badge/lint-ruff-informational)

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

## Installation

```bash
git clone https://github.com/dr-davismunene/signal-filter-design.git
cd signal-filter-design
pip install -e ".[dev]"      # package plus test and plotting tools
```

## Run it

```bash
pytest -q                     # run the test suite
ruff check .                  # lint
python examples/demo.py       # regenerate the figure in docs/
```

## Example

```python
from filterlab import design, measured_gain, designed_response

sos = design("lowpass", order=4, cutoff=1000, fs=8000)
print(measured_gain(sos, 1500, fs=8000), designed_response(sos, [1500], fs=8000))
```

## Project structure

```
signal-filter-design/
├── src/filterlab/design.py   design, designed and measured response, stability
├── tests/test_design.py      cutoff, roll-off, measurement-vs-design and validation checks
├── examples/demo.py          regenerates docs/filter_demo.png
├── docs/filter_demo.png
└── .github/workflows/        runs lint and tests on every push
```

## Scope and limitations

- Butterworth designs only; Chebyshev, elliptic and FIR filters are not covered.
- Measured response uses synthetic tones with no added noise or quantisation.
- Phase response is not tested; only gain is compared.

## Citation

If this code helps your work, please cite it using the metadata in [`CITATION.cff`](CITATION.cff), or use GitHub's **Cite this repository** button.

## Author

Dr. Davis Munene, PhD Physicist and Computational Researcher
[Portfolio](https://dr-davismunene.github.io) · [LinkedIn](https://www.linkedin.com/in/dr-davis-munene-449544447/)

Licence: MIT
