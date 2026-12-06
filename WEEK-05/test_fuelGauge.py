from tkinter import E

from fuelGauge import convert, gauge
import pytest

def test_fraction():
    assert convert("3/4") == 75

def test_percentage():
    assert gauge(1) == "E"
    assert gauge(99.9) == "F"
    assert gauge(75) == "75%"

def test_numerator_greater_denominator():
    with pytest.raises(ValueError):
        convert("4/3")

def test_zero_denominator():
    with pytest.raises(ZeroDivisionError):
        convert("1/0")