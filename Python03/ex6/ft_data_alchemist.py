#!/usr/bin/env python3

import random


def ft_data_alchemist() -> None:
    """Transform and filter players with comprehensions."""
    print("=== Game Data Alchemist ===")
    print("")
    players = ["Alice", "bob", "Charlie", "dylan", "Emma",
               "Gregory", "john", "kevin", "Liam"]
    print(f"Initial list of players: {players}")

    all_caps = [name.capitalize() for name in players]
    print(f"New list with all names capitalized: {all_caps}")

    only_caps = [name for name in players if name == name.capitalize()]
    print(f"New list of capitalized names only: {only_caps}")

    print("")
    scores = {name: random.randint(0, 1000) for name in all_caps}
    print(f"Score dict: {scores}")

    average = sum(scores.values()) / len(scores)
    print(f"Score average is {round(average, 2)}")

    high = {name: scores[name] for name in scores if scores[name] > average}
    print(f"High scores: {high}")


if __name__ == "__main__":
    ft_data_alchemist()
