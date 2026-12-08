from itertools import permutations


def _solve():
    # Houses are indexed 0, 1, 2, 3, 4 (left to right)
    # 1. Colors: Red, Green, Ivory, Yellow, Blue
    for colors in permutations(["Red", "Green", "Ivory", "Yellow", "Blue"]):
        # Clue 6: Green is immediately to the right of Ivory
        if colors.index("Green") - colors.index("Ivory") != 1:
            continue

        # 2. Nationalities: Englishman, Spaniard, Ukrainian, Norwegian, Japanese
        for nations in permutations(["Englishman", "Spaniard", "Ukrainian", "Norwegian", "Japanese"]):
            # Clue 10: Norwegian lives in the first house
            if nations[0] != "Norwegian":
                continue
            # Clue 2: Englishman lives in the red house
            if nations.index("Englishman") != colors.index("Red"):
                continue
            # Clue 15: Norwegian lives next to the blue house
            if abs(nations.index("Norwegian") - colors.index("Blue")) != 1:
                continue

            # 3. Drinks: Coffee, Tea, Milk, Orange Juice, Water
            for drinks in permutations(["Coffee", "Tea", "Milk", "Orange Juice", "Water"]):
                # Clue 9: Middle house drinks milk
                if drinks[2] != "Milk":
                    continue
                # Clue 4: Green house drinks coffee
                if colors.index("Green") != drinks.index("Coffee"):
                    continue
                # Clue 5: Ukrainian drinks tea
                if nations.index("Ukrainian") != drinks.index("Tea"):
                    continue

                # 4. Hobbies: Dancing, Painter, Reading, Football, Chess
                for hobbies in permutations(["Dancing", "Painter", "Reading", "Football", "Chess"]):
                    # Clue 8: Yellow house is a painter
                    if colors.index("Yellow") != hobbies.index("Painter"):
                        continue
                    # Clue 13: Football player drinks orange juice
                    if hobbies.index("Football") != drinks.index("Orange Juice"):
                        continue
                    # Clue 14: Japanese person plays chess
                    if nations.index("Japanese") != hobbies.index("Chess"):
                        continue

                    # 5. Pets: Dog, Snail, Fox, Horse, Zebra
                    for pets in permutations(["Dog", "Snail", "Fox", "Horse", "Zebra"]):
                        # Clue 3: Spaniard owns the dog
                        if nations.index("Spaniard") != pets.index("Dog"):
                            continue
                        # Clue 7: Snail owner likes dancing
                        if pets.index("Snail") != hobbies.index("Dancing"):
                            continue
                        # Clue 11: Reading is next to the fox
                        if abs(hobbies.index("Reading") - pets.index("Fox")) != 1:
                            continue
                        # Clue 12: Painter is next to the horse
                        if abs(hobbies.index("Painter") - pets.index("Horse")) != 1:
                            continue

                        water_drinker = nations[drinks.index("Water")]
                        zebra_owner = nations[pets.index("Zebra")]
                        return water_drinker, zebra_owner


_WATER_DRINKER, _ZEBRA_OWNER = _solve()


def drinks_water():
    return _WATER_DRINKER


def owns_zebra():
    return _ZEBRA_OWNER
