"""
*args --> tuple()
** kwards -> dict()

"""
from typing import Any


# def a1(*a2, **a3):
#     return a2, a3
#
# print(a1("erbol sanzhar",erbol = 16 )


def name(*x: int, **y) -> list[int: Any]:
    return [x, y]

print(name(11, sake=16))