"""Functions for compiling dishes and ingredients for a catering company."""
from sets_categories_data import (VEGAN,
                                  VEGETARIAN,
                                  KETO,
                                  PALEO,
                                  OMNIVORE,
                                  ALCOHOLS,
                                  SPECIAL_INGREDIENTS)

def clean_ingredients(dish_name, dish_ingredients):
    return (dish_name, set(dish_ingredients))


def check_drinks(drink_name, drink_ingredients):
    for item in drink_ingredients:
        if item in ALCOHOLS:
            return (f"{drink_name} Cocktail")
        else:
            pass
    return (f"{drink_name} Mocktail")


def categorize_dish(dish_name, dish_ingredients):
    DIETS = {
    "VEGAN": VEGAN,
    "VEGETARIAN": VEGETARIAN,
    "PALEO": PALEO,
    "KETO": KETO,
    "OMNIVORE": OMNIVORE
    }
    for diet_name, diet_set in DIETS.items():
        print(f"{diet_name}")
        if set(dish_ingredients).issubset(diet_set):
            break
    return f"{dish_name}: {diet_name}"


def tag_special_ingredients(dish):
    special = []
    for item in dish[1]:
        if item in SPECIAL_INGREDIENTS:
            special.append(item)
    return (dish[0], set(special))


def compile_ingredients(dishes):
    return set().union(*dishes)


def separate_appetizers(dishes, appetizers):
    return list(set(dishes) - set(appetizers))


def singleton_ingredients(dishes, intersection):
    singletons = set()
    for dish in dishes:
        singletons.update(dish - intersection)
    return singletons