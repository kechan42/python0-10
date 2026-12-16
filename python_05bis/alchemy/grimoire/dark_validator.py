from .dark_spellbook import dark_spell_allowed_ingredients


def dark_validate_ingredients(ingredients: str) -> str:
    allowed = dark_spell_allowed_ingredients()
    test = ingredients.lower().replace(',', ' ').split(' ')
    check = set(allowed) & set(test)

    if len(check) > 0:
        return ingredients + " - VALID"
    else:
        return ingredients + " - INVALID"
