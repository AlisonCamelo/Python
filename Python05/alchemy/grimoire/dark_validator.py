#!/usr/bin/env python3

from .dark_spellbook import dark_spell_allowed_ingredients


def validate_ingredients(ingredients: str) -> str:
    allowed = dark_spell_allowed_ingredients()
    words = ingredients.lower().replace(",", " ").split()
    if any(item in words for item in allowed):
        return (f"{ingredients} - VALID")
    else:
        return (f"{ingredients} - INVALID")
