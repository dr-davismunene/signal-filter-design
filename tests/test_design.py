import numpy as np
import pytest

from filterlab import design, designed_response, is_stable, measured_gain

FS = 8000.0


def db(x):
    return 20 * np.log10(x)


FILTERS = [("lowpass", 500), ("highpass", 500), ("bandpass", (300, 900)), ("bandstop", (300, 900))]


@pytest.mark.parametrize("kind,cut", FILTERS)
def test_designs_are_stable(kind, cut):
    assert is_stable(design(kind, 6, cut, FS))


def test_minus_three_db_at_cutoff():
    sos = design("lowpass", 4, 1000, FS)
    assert db(designed_response(sos, [1000], FS)[0]) == pytest.approx(-3.01, abs=0.02)


@pytest.mark.parametrize("freq", [100, 600, 1000, 1500, 2500])
def test_measured_matches_designed(freq):
    sos = design("lowpass", 4, 1000, FS)
    measured = measured_gain(sos, freq, FS)
    predicted = designed_response(sos, [freq], FS)[0]
    assert db(measured) == pytest.approx(db(predicted), abs=0.05)


def test_rolloff_is_20n_db_per_decade():
    order, fc = 3, 100.0
    sos = design("lowpass", order, fc, 100_000.0)  # high fs keeps the analogue slope
    g1, g2 = designed_response(sos, [10 * fc, 100 * fc], 100_000.0)
    assert db(g1) - db(g2) == pytest.approx(20 * order, abs=1.5)


def test_bandpass_passes_centre_and_rejects_outside():
    sos = design("bandpass", 4, (300, 900), FS)
    centre = np.sqrt(300 * 900)
    assert db(measured_gain(sos, centre, FS)) > -0.5
    assert db(measured_gain(sos, 60, FS)) < -40
    assert db(measured_gain(sos, 3000, FS)) < -40


@pytest.mark.parametrize("cut", [0, -5, 4000, 5000, (100, 4500)])
def test_rejects_invalid_cutoffs(cut):
    kind = "bandpass" if isinstance(cut, tuple) else "lowpass"
    with pytest.raises(ValueError):
        design(kind, 4, cut, FS)
