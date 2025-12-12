# inspiration code for Python Unit Testing Project

import math


def surfaceArea(rad: float) -> float:
    """
    Surface area of a sphere.
    Formula: 4 * π * r^2
    """
    return 4.0 * math.pi * rad * rad


def volume(rad: float) -> float:
    """
    Volume of a sphere.
    Formula: (4/3) * π * r^3
    """
    return (4.0 / 3.0) * math.pi * rad * rad * rad


def prompt():
    print()
    print("------------------------------------------------------------")
    print("PYTHON PROGRAM TO FIND THE VOLUME OF A SPHERE")
    print("------------------------------------------------------------")

    radius = int(input("Please Enter the radius : "))

    vol = volume(radius)

    print()
    print("The Volume of a Sphere = ", vol)


if __name__ == "__main__":
    prompt()
