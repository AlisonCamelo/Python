#!/usr/bin/env python3

import sys


def ft_inventory_system() -> None:
    print("=== Inventory System Analysis ===")
    args = sys.argv[1:]
    inventory = {}
    for arg in args:
        separate_wrd = arg.split(':')
        if len(separate_wrd) != 2:
            print(f"Error - invalid parameter '{arg}'")
            continue
        item_name = separate_wrd[0]
        quantity_str = separate_wrd[1]
        if item_name in inventory:
            print(f"Redundant item '{item_name}' - discarding")
            continue
        try:
            quantity = int(quantity_str)
        except ValueError as e:
            print(f"Quantity error for '{item_name}': {e}")
            continue
        inventory[item_name] = quantity
    print(f"Got inventory {inventory}")
    print(f"Item list {list(inventory.keys())}")
    total_quantity = sum(inventory.values())
    print(f"Total quantity of the {len(inventory.keys())} items: {total_quantity}")
    for item, qty in inventory.items():
        percentage = round((qty / total_quantity) * 100, 1)
        print(f"Item {item} represents {percentage}%")
    max_qty = max(inventory.values())
    most_abundant = ""
    for item, qty in inventory.items():
        if qty == max_qty:
            most_abundant = item
            break
    print(f"Item most abundant: {most_abundant} with quantity {max_qty}")
    min_qty = min(inventory.values())
    least_abundant = ""
    for item, qty in inventory.items():
        if qty == min_qty:
            least_abundant = item
            break
    print(f"Item least abundant: {least_abundant} with quantity {min_qty}")
    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    ft_inventory_system()