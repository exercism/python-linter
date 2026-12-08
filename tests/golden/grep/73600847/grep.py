
def grep(pattern, flags, files):
    show_line_numbers = "-n" in flags
    show_filenames_only = "-l" in flags
    ignore_case = "-i" in flags
    invert_match = "-v" in flags
    exact_match = "-x" in flags

    multiple_files = len(files) > 1
    result = []

    search_pattern = pattern.lower() if ignore_case else pattern

    for filename in files:
        file_has_match = False

        with open(filename, "r") as file:
            for line_number, line in enumerate(file, start=1):
                line = line.rstrip("\r\n")

                search_line = line.lower() if ignore_case else line

                if exact_match:
                    matched = search_line == search_pattern
                else:
                    matched = search_pattern in search_line

                if invert_match:
                    matched = not matched

                if matched:
                    file_has_match = True

                    if show_filenames_only:
                        continue

                    output = line

                    if show_line_numbers:
                        output = f"{line_number}:{output}"

                    if multiple_files:
                        output = f"{filename}:{output}"

                    result.append(output)

        if show_filenames_only and file_has_match:
            result.append(filename)

    return "\n".join(result) + ("\n" if result else "")
