
from sets_categories_data import (
    ALCOHOLS,
    VEGAN,
    VEGETARIAN,
    PALEO,
    KETO,
    OMNIVORE,
    SPECIAL_INGREDIENTS
)


def clean_ingredients(dish_name, dish_ingredients):
    return (dish_name, set(dish_ingredients))


def check_drinks(drink_name, drink_ingredients):
    if set(drink_ingredients) & ALCOHOLS:
        return drink_name + " Cocktail"
    return drink_name + " Mocktail"


def categorize_dish(dish_name, dish_ingredients):
    if dish_ingredients <= VEGAN:
        category = "VEGAN"
    elif dish_ingredients <= VEGETARIAN:
        category = "VEGETARIAN"
    elif dish_ingredients <= PALEO:
        category = "PALEO"
    elif dish_ingredients <= KETO:
        category = "KETO"
    elif dish_ingredients <= OMNIVORE:
        category = "OMNIVORE"

    return f"{dish_name}: {category}"


def tag_special_ingredients(dish):
    dish_name, ingredients = dish
    special = set(ingredients) & SPECIAL_INGREDIENTS
    return (dish_name, special)


def compile_ingredients(dishes):
    ingredients = set()

    for dish in dishes:
        ingredients = ingredients | dish

    return ingredients


def separate_appetizers(dishes, appetizers):
    return list(set(dishes) - set(appetizers))


def singleton_ingredients(dishes, INTERSECTIONS):
    all_ingredients = set()

    for dish in dishes:
        all_ingredients = all_ingredients | dish

    return all_ingredients - INTERSECTIONS

