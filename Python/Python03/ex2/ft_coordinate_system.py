#!/usr/bin/env python3

import sys
import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        usr_coord = input("Enter new coordinates as floats in format 'x,y,z': ")
        coord = usr_coord.split(',')
        if len(coord) != 3:
            print("Invalid syntax")
            continue
        try:
            x = float(coord[0].strip())
            y = float(coord[1].strip())
            z = float(coord[2].strip())
            return(x, y, z)
        except ValueError:
            for c in coord:
                try:
                    float(c.strip())
                except ValueError as e:
                    print(f"Error on parameter {c.strip()}: {e}")
                    break

def ft_coordinate_system() -> None:
    print("=== Game Coordinate System ===")
    print("")
    print("Get a first set of coordinates")
    data = get_player_pos()
    print(f"Got a first tuple: {data}")
    print(f"It includes: X={data[0]}, Y={data[1]}, Z={data[2]}")
    dist_center = math.sqrt(data[0]**2 + data[1]**2 + data[2]**2)
    print(f"distance to center: {dist_center:.4f}")
    print("")
    print("Get a second set of coordinates")
    data2 = get_player_pos()
    dist_between = math.sqrt((data2[0] - data[0])**2 + 
                             (data2[1] - data[1])**2 + (data2[2] - data[2])**2)
    print(f"Distance between the 2 sets of coordinates: {dist_between:.4f}")

if __name__ == "__main__":
    ft_coordinate_system()
