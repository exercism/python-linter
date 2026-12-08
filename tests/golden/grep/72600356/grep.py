def grep(pattern, flags, files):
    pass
def grep(pattern, flags, files):
    """Search files for lines matching a fixed string."""

    if isinstance(flags, str):
        flags = flags.split()

    show_line_numbers = "-n" in flags
    list_files = "-l" in flags
    ignore_case = "-i" in flags
    invert_match = "-v" in flags
    exact_match = "-x" in flags

    result = []

    for filename in files:
        matched_file = False

        with open(filename, "r") as file:
            for line_number, line in enumerate(file, start=1):
                line = line.rstrip("\n")
                text = line
                search = pattern

                if ignore_case:
                    text = text.lower()
                    search = search.lower()

                if exact_match:
                    matched = text == search
                else:
                    matched = search in text

                if invert_match:
                    matched = not matched

                if matched:
                    matched_file = True

                    if not list_files:
                        output = line

                        if show_line_numbers:
                            output = f"{line_number}:{output}"

                        if len(files) > 1:
                            output = f"{filename}:{output}"

                        result.append(output)

        if list_files and matched_file:
            result.append(filename)

    return "".join(line + "\n" for line in result)