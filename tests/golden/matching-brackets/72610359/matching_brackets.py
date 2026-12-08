BRACKETS_MAPPING: dict[str, str] = {"(": ")", "[": "]", "{": "}"}
BRACKETS_SET: set[str] = set(
    list(BRACKETS_MAPPING.keys()) + list(BRACKETS_MAPPING.values())
)


def is_paired(input_string: str) -> bool:
    next_closing_bracket: list[str] = []
    for ch_to_test in input_string:
        match ch_to_test:
            case _ if ch_to_test not in BRACKETS_SET:
                continue
            case _ if ch_to_test in BRACKETS_MAPPING:
                next_closing_bracket.append(BRACKETS_MAPPING[ch_to_test])
            case possible_bogus_closer_bracket if (
                len(next_closing_bracket) == 0
                or possible_bogus_closer_bracket != next_closing_bracket[-1]
            ):
                return False
            case _:
                # len > 0 and have match on expected closing bracket
                next_closing_bracket.pop()

    return not len(next_closing_bracket)
