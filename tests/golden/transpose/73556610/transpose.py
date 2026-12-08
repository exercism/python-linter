def transpose(text: str) -> str:
    lines = text.split("\n")
    width = max(map(len, lines))
    result = []

    for col in range(width):
        # Index of the bottom-most row that reaches this column
        last = max(row for row, line in enumerate(lines) if col < len(line))

        # Pad shorter rows only up to that point
        result.append("".join(
            line[col] if col < len(line) else " "
            for line in lines[:last + 1]
        ))

    return "\n".join(result)


if __name__ == "__main__":
    examples = ["ABC\nDEF", "ABC\nDE", "AB\nDEF", "A \nB "]

    for example in examples:
        print(repr(example), "->", repr(transpose(example)))