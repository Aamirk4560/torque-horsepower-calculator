"""Horsepower and torque relationship for a rotating shaft."""

import math

# One horsepower is 33,000 ft-lb per minute, so the constant is 33000 / (2 * pi).
HP_CONSTANT = 33000 / (2 * math.pi)


def horsepower(torque_ft_lb: float, rpm: float) -> float:
    return torque_ft_lb * rpm / HP_CONSTANT


def torque(horsepower_hp: float, rpm: float) -> float:
    if rpm <= 0:
        raise ValueError("RPM must be greater than zero.")
    return horsepower_hp * HP_CONSTANT / rpm
