
from itertools import permutations
from functools import lru_cache


@lru_cache(maxsize=1)
def solve_puzzle():
    positions = range(5)
    perms = list(permutations(positions))

    for red, green, ivory, yellow, blue in perms:

        # Green house is immediately right of ivory.
        if green != ivory + 1:
            continue

        for english, spaniard, ukrainian, norwegian, japanese in perms:

            # Nationality constraints.
            if english != red:
                continue

            if norwegian != 0:
                continue

            if abs(norwegian - blue) != 1:
                continue

            for coffee, tea, milk, orange, water in perms:

                # Drink constraints.
                if coffee != green:
                    continue

                if tea != ukrainian:
                    continue

                if milk != 2:
                    continue

                for dancing, painting, reading, football, chess in perms:

                    # Hobby constraints.
                    if painting != yellow:
                        continue

                    if football != orange:
                        continue

                    if chess != japanese:
                        continue

                    for dog, snail, fox, horse, zebra in perms:

                        # Pet constraints.
                        if dog != spaniard:
                            continue

                        if snail != dancing:
                            continue

                        if abs(reading - fox) != 1:
                            continue

                        if abs(painting - horse) != 1:
                            continue

                        nationality = {
                            english: "Englishman",
                            spaniard: "Spaniard",
                            ukrainian: "Ukrainian",
                            norwegian: "Norwegian",
                            japanese: "Japanese"
                        }

                        return nationality[water], nationality[zebra]


def drinks_water():
    return solve_puzzle()[0]


def owns_zebra():
    return solve_puzzle()[1]
    
