#!/usr/bin/env python3

import sys


def parse_inventory(args: list[str]) -> dict[str, int]:
    """Build the inventory from '<item_name>:<quantity>' parameters."""
    inventory: dict[str, int] = {}
    for arg in args:
        parts = arg.split(":")
        if len(parts) != 2 or parts[0] == "":
            print(f"Error - invalid parameter '{arg}'")
            continue
        name = parts[0]
        if name in inventory:
            print(f"Redundant item '{name}' - discarding")
            continue
        try:
            inventory[name] = int(parts[1])
        except ValueError as error:
            print(f"Quantity error for '{name}': {error}")
    return inventory


def print_stats(inventory: dict[str, int]) -> None:
    """Print the percentages and the most and least abundant items."""
    items = list(inventory.keys())
    total = sum(inventory.values())
    print(f"Item list: {items}")
    print(f"Total quantity of the {len(items)} items: {total}")
    if len(items) == 0:
        print("The inventory is empty, no statistics to show")
        return
    most = items[0]
    least = items[0]
    for item in items:
        percentage = 0.0
        if total != 0:
            percentage = round(inventory[item] / total * 100, 1)
        print(f"Item {item} represents {percentage}%")
        if inventory[item] > inventory[most]:
            most = item
        if inventory[item] < inventory[least]:
            least = item
    print(f"Item most abundant: {most} with quantity {inventory[most]}")
    print(f"Item least abundant: {least} with quantity {inventory[least]}")


def ft_inventory_system() -> None:
    """Read, analyze and update the inventory."""
    print("=== Inventory System Analysis ===")
    inventory = parse_inventory(sys.argv[1:])
    print(f"Got inventory: {inventory}")
    print_stats(inventory)
    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    ft_inventory_system()
