"""Solve the Zebra Puzzle using constraint-based search."""

from collections.abc import Callable, Iterator
from itertools import combinations, permutations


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


def _generate_arrangements(
    values: tuple,
    condition: Callable[[tuple], bool],
) -> Iterator[tuple]:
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
    """Check the color clues."""
    ivory_index = colors.index("ivory")
    green_index = colors.index("green")

    return green_index == ivory_index + 1


def _valid_nationality_arrangement(
    colors: tuple,
    nationalities: tuple,
) -> bool:
    """Check the nationality clues."""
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
    """Check the drink clues."""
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
    """Check the pet clues."""
    spaniard_index = nationalities.index("Spaniard")

    return pets[spaniard_index] == "dog"


def _valid_hobby_arrangement(
    colors: tuple,
    nationalities: tuple,
    pets: tuple,
    drinks: tuple,
    hobbies: tuple,
) -> bool:
    """Check the hobby clues."""
    snail_index = pets.index("snail")
    dancing_index = hobbies.index("dancing")

    if snail_index != dancing_index:
        return False

    yellow_index = colors.index("yellow")

    if hobbies[yellow_index] != "painting":
        return False

    football_index = hobbies.index("football")

    if drinks[football_index] != "orange juice":
        return False

    japanese_index = nationalities.index("Japanese")

    return hobbies[japanese_index] == "chess"


def _valid_remaining_clues(houses: list[dict]) -> bool:
    """Check the clues that require neighboring houses."""
    reading_index = houses.index(_find_house(houses, "reading"))
    fox_index = houses.index(_find_house(houses, "fox"))

    painting_index = houses.index(_find_house(houses, "painting"))
    horse_index = houses.index(_find_house(houses, "horse"))

    norwegian_index = houses.index(_find_house(houses, "Norwegian"))
    blue_index = houses.index(_find_house(houses, "blue"))

    return all(
        (
            abs(reading_index - fox_index) == 1,
            abs(painting_index - horse_index) == 1,
            abs(norwegian_index - blue_index) == 1,
        )
    )


def _find_solution_for_drinks(
    colors: tuple,
    nationalities: tuple,
    drinks: tuple,
) -> list[dict] | None:
    """Search pet and hobby arrangements for a valid solution."""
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
                colors,
                nationalities,
                pets,
                drinks,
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

            if _valid_remaining_clues(houses):
                return houses

    return None


def _find_solution_for_nationality(
    colors: tuple,
    nationalities: tuple,
) -> list[dict] | None:
    """Search drink, pet, and hobby arrangements for a solution."""
    drink_arrangements = _generate_arrangements(
        DRINKS,
        lambda drinks: _valid_drink_arrangement(
            colors,
            nationalities,
            drinks,
        ),
    )

    for drinks in drink_arrangements:
        solution = _find_solution_for_drinks(
            colors,
            nationalities,
            drinks,
        )

        if solution is not None:
            return solution

    return None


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
            solution = _find_solution_for_nationality(
                colors,
                nationalities,
            )

            if solution is not None:
                return solution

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
    water_house = _find_house(_get_solution(), "water")

    return water_house["nationality"]


def owns_zebra() -> str:
    """Return the nationality of the resident who owns the zebra."""
    zebra_house = _find_house(_get_solution(), "zebra")

    return zebra_house["nationality"]