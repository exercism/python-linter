
from itertools import permutations


def solve():
    houses = (1, 2, 3, 4, 5)

    # Generate possible house positions for each category.
    for color_pos in permutations(houses):
        colors = dict(zip(
            ["red", "green", "ivory", "yellow", "blue"],
            color_pos
        ))

        # Green house is immediately right of ivory.
        if colors["green"] != colors["ivory"] + 1:
            continue

        # Norwegian is in house 1, and blue is next to him.
        if colors["blue"] != 2:
            continue

        for nationality_pos in permutations(houses):
            nationalities = dict(zip(
                ["Englishman", "Spaniard", "Ukrainian",
                 "Norwegian", "Japanese"],
                nationality_pos
            ))

            if nationalities["Norwegian"] != 1:
                continue

            if nationalities["Englishman"] != colors["red"]:
                continue

            for drink_pos in permutations(houses):
                drinks = dict(zip(
                    ["coffee", "tea", "milk",
                     "orange juice", "water"],
                    drink_pos
                ))

                if drinks["coffee"] != colors["green"]:
                    continue

                if drinks["tea"] != nationalities["Ukrainian"]:
                    continue

                if drinks["milk"] != 3:
                    continue

                for hobby_pos in permutations(houses):
                    hobbies = dict(zip(
                        ["dancing", "painting", "reading",
                         "football", "chess"],
                        hobby_pos
                    ))

                    if hobbies["painting"] != colors["yellow"]:
                        continue

                    if hobbies["football"] != drinks["orange juice"]:
                        continue

                    if hobbies["chess"] != nationalities["Japanese"]:
                        continue

                    for pet_pos in permutations(houses):
                        pets = dict(zip(
                            ["dog", "snail", "fox", "horse", "zebra"],
                            pet_pos
                        ))

                        if pets["dog"] != nationalities["Spaniard"]:
                            continue

                        if pets["snail"] != hobbies["dancing"]:
                            continue

                        if abs(hobbies["reading"] - pets["fox"]) != 1:
                            continue

                        if abs(hobbies["painting"] - pets["horse"]) != 1:
                            continue

                        return drinks, nationalities, pets


def drinks_water():
    drinks, nationalities, pets = solve()

    for person, position in nationalities.items():
        if position == drinks["water"]:
            return person


def owns_zebra():
    drinks, nationalities, pets = solve()

    for person, position in nationalities.items():
        if position == pets["zebra"]:
            return person
