
def grep(pattern, flags, files):
    result = []

    flags = flags.split()

    line_number = "-n" in flags
    only_files = "-l" in flags
    ignore_case = "-i" in flags
    invert = "-v" in flags
    exact_match = "-x" in flags

    multiple_files = len(files) > 1

    for file in files:
        found_match = False

        with open(file, "r") as f:
            for number, line in enumerate(f, start=1):

                text = line.rstrip("\n")

                search_text = text
                search_pattern = pattern

                if ignore_case:
                    search_text = text.lower()
                    search_pattern = pattern.lower()

                if exact_match:
                    matched = search_text == search_pattern
                else:
                    matched = search_pattern in search_text

                if invert:
                    matched = not matched

                if matched:
                    found_match = True

                    if not only_files:
                        output = ""

                        if multiple_files:
                            output += file + ":"

                        if line_number:
                            output += str(number) + ":"

                        output += text + "\n"
                        result.append(output)

        if only_files and found_match:
            result.append(file + "\n")

    return "".join(result)
