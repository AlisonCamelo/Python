#!/usr/bin/env python3

import random


def gen_achievement_set() -> set[str]:
    logros = set([
        'Crafting Genius',
        'Strategist',
        'World Savior',
        'Speed Runner',
        'Survivor',
        'Master Explorer',
        'Treasure Hunter',
        'Unstoppable',
        'First Steps',
        'Collector Supreme',
        'Untouchable',
        'Sharp Mind',
        'Boss Slayer',
        'Untouchable',
        'Hidden Path Finder'
    ])
    i = random.randrange(0, len(logros))
    achvs = set(random.choices(list(logros), k=i))
    return(achvs)

def gen_player_achievements() -> None:
    print("=== Achievement Tracker System ===")
    print("")
    names = ["Alice", "Bob", "Charlie", "Dylan"]
    achvs: list[tuple[str, set[str]]] = []
    for name in names:
        player_set = gen_achievement_set()
        achvs.append((name, player_set))
        print(f"Player {name}: {player_set}")
    all_sets = []
    for _, player_set in achvs:
        all_sets.append(player_set)
    all_distinct = set().union(*all_sets)
    print("")
    print(f"All distinct achievements: {all_distinct}")
    common_achievements = all_sets[0].intersection(*all_sets[1:])
    print("")    
    print(f"Common achievements: {common_achievements}")
    print("")
    for name, p_set in achvs:
        other_sets = [other_set for other_name, other_set in achvs if other_name != name]
        other_union = set().union(*other_sets)
        only_player = p_set.difference(other_union)
        print(f"Only {name} has: {only_player}")
    logros_totales = set([
        'Crafting Genius', 'Strategist', 'World Savior', 'Speed Runner', 
        'Survivor', 'Master Explorer', 'Treasure Hunter', 'Unstoppable', 
        'First Steps', 'Collector Supreme', 'Untouchable', 'Sharp Mind', 
        'Boss Slayer', 'Hidden Path Finder'
    ])
    print("")
    for name, p_set in achvs:
        missing = logros_totales.difference(p_set)
        print(f"{name} is missing: {missing}")

if __name__ == "__main__":
    gen_player_achievements()