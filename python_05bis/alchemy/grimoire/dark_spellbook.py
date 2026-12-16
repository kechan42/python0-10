from .dark_validator import dark_validate_ingredients


def dark_spell_allowed_ingredients() -> list[str]:
    return ["bats", "frogs", "arsenic", "eyeball"]


def dark_spell_record(spell_name: str, ingredients: str) -> str:
    check = dark_validate_ingredients(ingredients)
    if check == ingredients + " - VALID":
        return (f"Spell recorded: {spell_name} ({check})")
    else:
        return (f"Spell rejected: {spell_name} ({check})")
