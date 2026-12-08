
def grep(pattern, flags, files):
    result = []

    ignore_case = "-i" in flags.split()
    invert = "-v" in flags.split()
    exact_match = "-x" in flags.split()
    show_line_number = "-n" in flags.split()
    show_filename_only = "-l" in flags.split()

    for filename in files:
        matching_lines = []

        with open(filename, "r") as file:
            lines = file.readlines()

        for line_number, line in enumerate(lines, start=1):
            text = line.rstrip("\n")

            if ignore_case:
                search_text = text.lower()
                search_pattern = pattern.lower()
            else:
                search_text = text
                search_pattern = pattern

            if exact_match:
                matched = search_text == search_pattern
            else:
                matched = search_pattern in search_text

            if invert:
                matched = not matched

            if matched:
                matching_lines.append((line_number, text))

        if show_filename_only:
            if matching_lines:
                result.append(filename)
            continue

        for line_number, text in matching_lines:
            output = text

            if show_line_number:
                output = str(line_number) + ":" + output

            if len(files) > 1:
                output = filename + ":" + output

            result.append(output)

    if result:
        return "\n".join(result) + "\n"

    return ""

