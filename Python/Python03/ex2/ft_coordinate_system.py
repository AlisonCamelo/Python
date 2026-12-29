#!/usr/bin/env python3

import math


def get_player_pos() -> tuple[float, float, float]:
    """Ask for coordinates until they are valid and return them."""
    while True:
        text = input("Enter new coordinates as floats in format 'x,y,z': ")
        try:
            x_text, y_text, z_text = text.split(",")
        except ValueError:
            print("Invalid syntax")
            continue
        current = ""
        try:
            current = x_text.strip()
            x = float(current)
            current = y_text.strip()
            y = float(current)
            current = z_text.strip()
            z = float(current)
            return (x, y, z)
        except ValueError as error:
            print(f"Error on parameter '{current}': {error}")


def get_distance(
    first: tuple[float, float, float],
    second: tuple[float, float, float],
) -> float:
    """Return the distance between two 3D points."""
    x1, y1, z1 = first
    x2, y2, z2 = second
    return math.sqrt((x2 - x1)**2 + (y2 - y1)**2 + (z2 - z1)**2)


def ft_coordinate_system() -> None:
    """Get two positions and print the distances."""
    print("=== Game Coordinate System ===")
    print("")
    print("Get a first set of coordinates")
    first = get_player_pos()
    print(f"Got a first tuple: {first}")
    print(f"It includes: X={first[0]}, Y={first[1]}, Z={first[2]}")
    center = (0.0, 0.0, 0.0)
    print(f"Distance to center: {round(get_distance(center, first), 4)}")
    print("")
    print("Get a second set of coordinates")
    second = get_player_pos()
    distance = round(get_distance(first, second), 4)
    print(f"Distance between the 2 sets of coordinates: {distance}")


if __name__ == "__main__":
    try:
        ft_coordinate_system()
    except (EOFError, KeyboardInterrupt):
        print("\nInput closed, bye!")
    except OverflowError:
        print("Error: coordinates are too big")
