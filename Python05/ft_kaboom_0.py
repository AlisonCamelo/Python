#!/usr/bin/env python3

from alchemy.grimoire import light_spell_record


def main() -> None:
    print("=== Kaboom 0 ===")
    print("Using grimoire module directly")
    valid = light_spell_record("Fantasy", "Earth, wind and fire")
    print(f"Testing record light spell: {valid}")
    invalid = light_spell_record("Darkness", "Shadow, void and despair")
    print(f"Testing record invalid light spell: {invalid}")


if __name__ == "__main__":
    main()
