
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
    return dish_name, set(dish_ingredients)


def check_drinks(drink_name, drink_ingredients):
    if set(drink_ingredients).isdisjoint(ALCOHOLS):
        return drink_name + " Mocktail"
    else:
        return drink_name + " Cocktail"


def categorize_dish(dish_name, dish_ingredients):
    if dish_ingredients.issubset(VEGAN):
        category = "VEGAN"
    elif dish_ingredients.issubset(VEGETARIAN):
        category = "VEGETARIAN"
    elif dish_ingredients.issubset(PALEO):
        category = "PALEO"
    elif dish_ingredients.issubset(KETO):
        category = "KETO"
    elif dish_ingredients.issubset(OMNIVORE):
        category = "OMNIVORE"

    return f"{dish_name}: {category}"


def tag_special_ingredients(dish):
    dish_name, ingredients = dish
    special = set(ingredients).intersection(SPECIAL_INGREDIENTS)
    return dish_name, special


def compile_ingredients(dishes):
    ingredients = set()
    for dish in dishes:
        ingredients.update(dish)
    return ingredients


def separate_appetizers(dishes, appetizers):
    appetizers = set(appetizers)
    return list(set(dishes) - appetizers)


def singleton_ingredients(dishes, intersections):
    all_ingredients = set()
    for dish in dishes:
        all_ingredients.update(dish)
    return all_ingredients - intersections
