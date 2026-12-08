"""Functions for compiling dishes and ingredients for a catering company."""


from sets_categories_data import (VEGAN,
                                  VEGETARIAN,
                                  KETO,
                                  PALEO,
                                  OMNIVORE,
                                  ALCOHOLS,
                                  SPECIAL_INGREDIENTS)


def clean_ingredients(dish_name, dish_ingredients):
    """Remove duplicates from `dish_ingredients`.

    Parameters:
        dish_name (str): The name of the dish.
        dish_ingredients (list): The ingredients for the dish.

    Returns:
        tuple: Containing (dish name, ingredient set).

    This function should return a `tuple` with the name of the dish as the first item,
    followed by the de-duped `set` of ingredients as the second item.

    """

    return (dish_name, set(dish_ingredients))


def check_drinks(drink_name, drink_ingredients):
    """Append "Cocktail" (alcohol)  or "Mocktail" (no alcohol) to `drink_name`, based on `drink_ingredients`.

    Parameters:
        drink_name (str): Name of the drink.
        drink_ingredients (list): Ingredients in the drink.

    Returns:
        str: `drink_name` appended with "Mocktail" or "Cocktail".

    The function should return the name of the drink followed by "Mocktail" (non-alcoholic) and drink
    name followed by "Cocktail" (includes alcohol).

    """

    return drink_name + " Cocktail" if any([ing in ALCOHOLS for ing in drink_ingredients]) else drink_name + " Mocktail"


def categorize_dish(dish_name, dish_ingredients):
    if dish_ingredients.issubset(VEGAN):
        category = "VEGAN"
    elif dish_ingredients.issubset(VEGETARIAN):
        category = "VEGETARIAN"
    elif dish_ingredients.issubset(PALEO):
        category = "PALEO"
    elif dish_ingredients.issubset(KETO):
        category = "KETO"
    else:
        category = "OMNIVORE"
    
    return f"{dish_name}: {category}"
def tag_special_ingredients(dish):
    name, ingredients = dish
    return (name, set(ingredients) & SPECIAL_INGREDIENTS)
def compile_ingredients(dishes):
    master_set = set()
    for dish in dishes:
        master_set |= dish
    return master_set
def separate_appetizers(dishes, appetizers):
    return list(set(dishes) - set(appetizers))
def singleton_ingredients(dishes, intersections):
    all_ingredients = set()
    
    for dish in dishes:
        all_ingredients |= dish
    
    return all_ingredients - intersections
