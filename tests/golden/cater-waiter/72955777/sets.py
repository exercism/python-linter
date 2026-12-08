import queue
import sys


def print_python_version():
    print(sys.version)

from sets_categories_data import (VEGAN,
                                  VEGETARIAN,
                                  KETO,
                                  PALEO,
                                  OMNIVORE,
                                  ALCOHOLS,
                                  SPECIAL_INGREDIENTS)


def clean_ingredients(dish_name, dish_ingredients):
    return dish_name, (set(dish_ingredients))

from sets_categories_data import ALCOHOLS 

def check_drinks(drink_name, drink_ingredients):
    ingredients = set(drink_ingredients)
    if ingredients.isdisjoint(ALCOHOLS) == True:
        return drink_name + ' Mocktail'
    return drink_name + ' Cocktail'


from sets_categories_data import VEGAN, VEGETARIAN, PALEO, KETO, OMNIVORE


def categorize_dish(dish_name, dish_ingredients):
    ingredients = set(dish_ingredients)
    if ingredients.issubset(VEGAN):
        return dish_name + ':' + ' VEGAN'
    if ingredients.issubset(VEGETARIAN):
        return dish_name + ':' + ' VEGETARIAN'
    if ingredients.issubset(PALEO):
        return dish_name + ':' + ' PALEO'
    if ingredients.issubset(KETO):
        return dish_name + ':' + ' KETO'
    if ingredients.issubset(OMNIVORE):
        return dish_name + ':' + ' OMNIVORE'


from sets_categories_data import SPECIAL_INGREDIENTS

def tag_special_ingredients(dish):
    name, ingredients = dish
    return name, set(ingredients).intersection(SPECIAL_INGREDIENTS)

def compile_ingredients(dishes):
    return set.union(*dishes)


def separate_appetizers(dishes, appetizers):
    return list(set(dishes).difference(appetizers))


from sets_categories_data import example_dishes, EXAMPLE_INTERSECTION


def singleton_ingredients(dishes, intersection):
    all_ingredients = set.union(*dishes)
    return all_ingredients.difference(intersection)
    