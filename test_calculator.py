import pytest

from calculator import horsepower, torque


def test_torque_equals_horsepower_at_5252_rpm():
    assert horsepower(300, 5252) == pytest.approx(300, rel=1e-4)


def test_known_value():
    assert horsepower(250, 3000) == pytest.approx(142.8, abs=0.05)


def test_functions_are_inverse():
    assert torque(horsepower(250, 3000), 3000) == pytest.approx(250)


def test_zero_rpm_is_rejected():
    with pytest.raises(ValueError):
        torque(100, 0)
