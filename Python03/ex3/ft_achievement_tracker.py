#!/usr/bin/env python3

import random

ACHIEVEMENTS: list[str] = [
    "Crafting Genius",
    "Strategist",
    "World Savior",
    "Speed Runner",
    "Survivor",
    "Master Explorer",
    "Treasure Hunter",
    "Unstoppable",
    "First Steps",
    "Collector Supreme",
    "Untouchable",
    "Sharp Mind",
    "Boss Slayer",
    "Hidden Path Finder",
]


def gen_player_achievements() -> set[str]:
    """Return a random set of achievements for one player."""
    amount = random.randint(5, 10)
    return set(random.sample(ACHIEVEMENTS, amount))


def ft_achievement_tracker() -> None:
    """Generate four players and compare their achievements."""
    print("=== Achievement Tracker System ===")
    print("")
    players: list[tuple[str, set[str]]] = []
    for name in ["Alice", "Bob", "Charlie", "Dylan"]:
        achievements = gen_player_achievements()
        players.append((name, achievements))
        print(f"Player {name}: {achievements}")

    distinct: set[str] = set()
    common: set[str] = set(ACHIEVEMENTS)
    for name, achievements in players:
        distinct = distinct.union(achievements)
        common = common.intersection(achievements)
    print("")
    print(f"All distinct achievements: {distinct}")
    print("")
    print(f"Common achievements: {common}")

    print("")
    for name, achievements in players:
        others: set[str] = set()
        for other_name, other_achievements in players:
            if other_name != name:
                others = others.union(other_achievements)
        print(f"Only {name} has: {achievements.difference(others)}")

    print("")
    for name, achievements in players:
        missing = set(ACHIEVEMENTS).difference(achievements)
        print(f"{name} is missing: {missing}")


if __name__ == "__main__":
    ft_achievement_tracker()
