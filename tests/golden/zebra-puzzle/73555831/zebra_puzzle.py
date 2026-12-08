
from itertools import permutations


def drinks_water():
    return solve()["water"]


def owns_zebra():
    return solve()["zebra"]


def solve():
    houses = range(5)
    arrangements = permutations(houses)

    # Nationalities
    for englishman, spaniard, ukrainian, norwegian, japanese in permutations(houses):

        # Clue 10: Norwegian lives in the first house
        if norwegian != 0:
            continue

        # Clue 2: Englishman lives in the red house
        # Clue 15: Norwegian lives next to the blue house
        for red, green, ivory, yellow, blue in permutations(houses):
            if englishman != red:
                continue

            if green != ivory + 1:
                continue

            if abs(norwegian - blue) != 1:
                continue

            if yellow == red or yellow == green or yellow == ivory or yellow == blue:
                continue

            # Beverages
            for coffee, tea, milk, orange_juice, water in permutations(houses):
                if coffee != green:
                    continue

                if tea != ukrainian:
                    continue

                if milk != 2:
                    continue

                # Hobbies
                for dancing, painting, reading, football, chess in permutations(houses):
                    if painting != yellow:
                        continue

                    if football != orange_juice:
                        continue

                    if chess != japanese:
                        continue

                    # Pets
                    for dog, snails, fox, horse, zebra in permutations(houses):
                        if dog != spaniard:
                            continue

                        if snails != dancing:
                            continue

                        if abs(reading - fox) != 1:
                            continue

                        if abs(painting - horse) != 1:
                            continue

                        # All clues are satisfied
                        nationalities = {
                            "Englishman": englishman,
                            "Spaniard": spaniard,
                            "Ukrainian": ukrainian,
                            "Norwegian": norwegian,
                            "Japanese": japanese
                        }

                        beverages = {
                            "coffee": coffee,
                            "tea": tea,
                            "milk": milk,
                            "orange juice": orange_juice,
                            "water": water
                        }

                        pets = {
                            "dog": dog,
                            "snails": snails,
                            "fox": fox,
                            "horse": horse,
                            "zebra": zebra
                        }

                        water_drinker = next(
                            person for person, position in nationalities.items()
                            if position == water
                        )

                        zebra_owner = next(
                            person for person, position in nationalities.items()
                            if position == zebra
                        )

                        return {
                            "water": water_drinker,
                            "zebra": zebra_owner
                        }


# Example
print(drinks_water())
print(owns_zebra())
