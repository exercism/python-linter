
def grep(pattern, flags, files):
    result = []

    # Convert flags into a list
    flags = flags.split()

    line_number = "-n" in flags
    only_files = "-l" in flags
    ignore_case = "-i" in flags
    invert = "-v" in flags
    exact_match = "-x" in flags

    multiple_files = len(files) > 1

    for filename in files:
        matched_file = False

        with open(filename, "r") as file:
            lines = file.readlines()

        for number, line in enumerate(lines, start=1):
            original_line = line.rstrip("\n")

            # Prepare text for comparison
            search_line = original_line
            search_pattern = pattern

            if ignore_case:
                search_line = search_line.lower()
                search_pattern = search_pattern.lower()

            # Check for a match
            if exact_match:
                match = search_line == search_pattern
            else:
                match = search_pattern in search_line

            # Invert the match if required
            if invert:
                match = not match

            if match:
                matched_file = True

                if only_files:
                    continue

                output = ""

                if multiple_files:
                    output += filename + ":"

                if line_number:
                    output += str(number) + ":"

                output += original_line

                result.append(output)

        # Output filename only when -l is specified
        if only_files and matched_file:
            result.append(filename)

    # Return a single string with a trailing newline
    if not result:
        return ""

    return "\n".join(result) + "\n"

