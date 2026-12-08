BRACKETS_MAPPING: dict[str, str] = {
    "(":    ")",
    "[":    "]",
    "{":    "}"
}
BRACKETS_SET: set[str] = set(list( BRACKETS_MAPPING.keys()) + list( BRACKETS_MAPPING.values()))


def is_paired(input_string: str) -> bool:
    next_closing_bracket: list[str] = []
    for ch in input_string:
        
        match ch:
            case _ if ch not in BRACKETS_SET:
                continue
            case _ if ch in BRACKETS_MAPPING:
                next_closing_bracket.append( BRACKETS_MAPPING[ch] )
            case possible_bogus_closer_bracket if len(next_closing_bracket) == 0 or possible_bogus_closer_bracket != next_closing_bracket[-1]:
                return False
            case _:
                # len > 0 and have match on expected closing bracket
                next_closing_bracket.pop()

    return not len(next_closing_bracket)