"""Solve the Zebra Puzzle using constraint-based search."""

from itertools import permutations


COLORS = (
    "red",
    "green",
    "ivory",
    "yellow",
    "blue",
)

NATIONALITIES = (
    "Englishman",
    "Spaniard",
    "Ukrainian",
    "Norwegian",
    "Japanese",
)

PETS = (
    "dog",
    "snail",
    "fox",
    "horse",
    "zebra",
)

DRINKS = (
    "coffee",
    "tea",
    "milk",
    "orange juice",
    "water",
)

HOBBIES = (
    "dancing",
    "painting",
    "reading",
    "football",
    "chess",
)


def _create_house() -> dict:
    """Create and return an empty house."""
    return {
        "color": None,
        "nationality": None,
        "pet": None,
        "drink": None,
        "hobby": None,
    }


def _create_houses() -> list[dict]:
    """Create and return five empty houses."""
    return [_create_house() for _ in range(5)]


def _generate_arrangements(values, condition):
    """Yield arrangements that satisfy the supplied condition."""
    return (
        arrangement
        for arrangement in permutations(values)
        if condition(arrangement)
    )


def _assign_arrangement(
    houses: list[dict],
    arrangement: tuple,
    characteristic_type: str,
) -> None:
    """Assign an arrangement to a house characteristic."""
    for house, characteristic in zip(houses, arrangement):
        house[characteristic_type] = characteristic


def _find_house(
    houses: list[dict],
    characteristic: str,
) -> dict:
    """Find and return the house containing a characteristic."""
    return next(
        house
        for house in houses
        if characteristic in house.values()
    )


def _combine_arrangements(
    color_arrangement: tuple,
    nationality_arrangement: tuple,
    pet_arrangement: tuple,
    drink_arrangement: tuple,
    hobby_arrangement: tuple,
) -> list[dict]:
    """Combine one arrangement from each category into five houses."""
    houses = _create_houses()

    _assign_arrangement(houses, color_arrangement, "color")
    _assign_arrangement(
        houses,
        nationality_arrangement,
        "nationality",
    )
    _assign_arrangement(houses, pet_arrangement, "pet")
    _assign_arrangement(houses, drink_arrangement, "drink")
    _assign_arrangement(houses, hobby_arrangement, "hobby")

    return houses


def _valid_color_arrangement(colors: tuple) -> bool:
    """Check color clues."""
    ivory_index = colors.index("ivory")
    green_index = colors.index("green")

    return green_index == ivory_index + 1


def _valid_nationality_arrangement(
    colors: tuple,
    nationalities: tuple,
) -> bool:
    """Check nationality clues."""
    if nationalities[0] != "Norwegian":
        return False

    red_index = colors.index("red")
    englishman_index = nationalities.index("Englishman")

    return red_index == englishman_index


def _valid_drink_arrangement(
    colors: tuple,
    nationalities: tuple,
    drinks: tuple,
) -> bool:
    """Check drink clues."""
    if drinks[2] != "milk":
        return False

    green_index = colors.index("green")

    if drinks[green_index] != "coffee":
        return False

    ukrainian_index = nationalities.index("Ukrainian")

    return drinks[ukrainian_index] == "tea"


def _valid_pet_arrangement(
    nationalities: tuple,
    pets: tuple,
) -> bool:
    """Check pet clues."""
    spaniard_index = nationalities.index("Spaniard")

    return pets[spaniard_index] == "dog"


def _valid_hobby_arrangement(
    nationalities: tuple,
    hobbies: tuple,
) -> bool:
    """Check hobby clues."""
    japanese_index = nationalities.index("Japanese")

    return hobbies[japanese_index] == "chess"


def _is_valid_arrangement(houses: list[dict]) -> bool:
    """Return True if all remaining puzzle clues are satisfied."""
    reading_index = houses.index(_find_house(houses, "reading"))
    fox_index = houses.index(_find_house(houses, "fox"))
    painting_index = houses.index(_find_house(houses, "painting"))
    horse_index = houses.index(_find_house(houses, "horse"))
    norwegian_index = houses.index(_find_house(houses, "Norwegian"))
    blue_index = houses.index(_find_house(houses, "blue"))

    return all(
        (
            _find_house(houses, "Englishman")["color"] == "red",
            _find_house(houses, "Spaniard")["pet"] == "dog",
            _find_house(houses, "green")["drink"] == "coffee",
            _find_house(houses, "Ukrainian")["drink"] == "tea",
            _find_house(houses, "snail")["hobby"] == "dancing",
            _find_house(houses, "yellow")["hobby"] == "painting",
            _find_house(houses, "football")["drink"] == "orange juice",
            _find_house(houses, "Japanese")["hobby"] == "chess",
            houses[2]["drink"] == "milk",
            houses[0]["nationality"] == "Norwegian",
            abs(reading_index - fox_index) == 1,
            abs(painting_index - horse_index) == 1,
            abs(norwegian_index - blue_index) == 1,
        )
    )


def solve() -> list[dict]:
    """Find and return the house arrangement that satisfies all clues."""
    color_arrangements = _generate_arrangements(
        COLORS,
        _valid_color_arrangement,
    )

    for colors in color_arrangements:
        nationality_arrangements = _generate_arrangements(
            NATIONALITIES,
            lambda nationalities: _valid_nationality_arrangement(
                colors,
                nationalities,
            ),
        )

        for nationalities in nationality_arrangements:
            drink_arrangements = _generate_arrangements(
                DRINKS,
                lambda drinks: _valid_drink_arrangement(
                    colors,
                    nationalities,
                    drinks,
                ),
            )

            for drinks in drink_arrangements:
                pet_arrangements = _generate_arrangements(
                    PETS,
                    lambda pets: _valid_pet_arrangement(
                        nationalities,
                        pets,
                    ),
                )

                for pets in pet_arrangements:
                    hobby_arrangements = _generate_arrangements(
                        HOBBIES,
                        lambda hobbies: _valid_hobby_arrangement(
                            nationalities,
                            hobbies,
                        ),
                    )

                    for hobbies in hobby_arrangements:
                        houses = _combine_arrangements(
                            colors,
                            nationalities,
                            pets,
                            drinks,
                            hobbies,
                        )

                        if _is_valid_arrangement(houses):
                            return houses

    raise ValueError("No valid arrangement found.")


_SOLUTION = None


def _get_solution() -> list[dict]:
    """Return the cached puzzle solution."""
    global _SOLUTION

    if _SOLUTION is None:
        _SOLUTION = solve()

    return _SOLUTION


def drinks_water() -> str:
    """Return the nationality of the resident who drinks water."""
    houses = _get_solution()
    water_house = _find_house(houses, "water")

    return water_house["nationality"]


def owns_zebra() -> str:
    """Return the nationality of the resident who owns the zebra."""
    houses = _get_solution()
    zebra_house = _find_house(houses, "zebra")

    return zebra_house["nationality"]