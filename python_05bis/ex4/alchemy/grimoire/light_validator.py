def validate_ingredients(ingredients: str) -> str:
    from .light_spellbook import light_spell_allowed_ingredients
    allowed = light_spell_allowed_ingredients()
    test = ingredients.lower().replace(',', ' ').split(' ')
    check = set(allowed) & set(test)

    if len(check) > 0:
        return ingredients + " - VALID"
    else:
        return ingredients + " - INVALID"
