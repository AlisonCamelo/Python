#!/usr/bin/env python3

from .light_spellbook import light_spell_allowed_ingredients


def validate_ingredients(ingredients: str) -> str:
    allowed = light_spell_allowed_ingredients()
    words = ingredients.lower().replace(",", " ").split()
    if any(item in words for item in allowed):
        return (f"{ingredients} - VALID")
    else:
        return (f"{ingredients} - INVALID")
