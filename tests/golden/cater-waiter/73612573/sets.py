"""Functions for compiling dishes and ingredients for a catering company."""


from sets_categories_data import (VEGAN,
                                  VEGETARIAN,
                                  KETO,
                                  PALEO,
                                  OMNIVORE,
                                  ALCOHOLS,
                                  SPECIAL_INGREDIENTS)


def clean_ingredients(dish_name, dish_ingredients):
    dishi = set(dish_ingredients)
    return (dish_name, dishi)

def check_drinks(drink_name, drink_ingredients):
    comun = ALCOHOLS.intersection(drink_ingredients)
    
    if comun:
        return drink_name + " " + 'Cocktail'
    
    return drink_name + " " + 'Mocktail'
        


def categorize_dish(dish_name, dish_ingredients):
    if dish_ingredients <= VEGAN:
        return dish_name + ": VEGAN"
    elif dish_ingredients <= KETO:
       return dish_name + ": KETO"
    elif dish_ingredients <= PALEO:
        return dish_name + ": PALEO"
    elif dish_ingredients <= VEGETARIAN:
       return dish_name + ": VEGETARIAN"
    return dish_name + ": OMNIVORE"



    
def tag_special_ingredients(dish):
    """Compare `dish` ingredients to `SPECIAL_INGREDIENTS`.

    Parameters:
        dish (tuple): (dish name, list of dish ingredients).

    Returns:
        tuple: Containing (dish name, dish special ingredients).

    Return the dish name followed by the `set` of ingredients that require a special note on the dish description.
    For the purposes of this exercise, all allergens or special ingredients that need to be tracked are in the
    SPECIAL_INGREDIENTS constant imported from `sets_categories_data.py`.
    """

    x, y = dish
    filtrito = SPECIAL_INGREDIENTS.intersection(y)
    return x, filtrito


def compile_ingredients(dishes):
    """Create a master list of ingredients.

    Parameters:
        dishes (list): Dish ingredient sets.

    Returns:
        set: Ingredients compiled from `dishes`.

    This function should return a `set` of all ingredients from all listed dishes.
    """
    acumulado = set()
    
    for dishe in dishes:
        acumulado = acumulado.union(dishe)
    return acumulado


def separate_appetizers(dishes, appetizers):
    """Determine which `dishes` are designated `appetizers` and remove them.

    Parameters:
        dishes (list): Group of dish names.
        appetizers (list): Group of appetizer names.

    Returns:
        list: Group of dish names that do not appear on appetizer list.

    The function should return the list of dish names with appetizer names removed.
    Either list could contain duplicates and may require de-duping.
    """

    dishes_set = set(dishes)
    ay_caramba = dishes_set.difference(appetizers)
    return list(ay_caramba)


def singleton_ingredients(dishes, intersection):
    acumulado = set()
    for dishe in dishes:
        acumulado = acumulado.union(dishe)
    interseccion = acumulado.difference(intersection)
    return interseccion
    
