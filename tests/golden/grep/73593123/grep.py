def grep(pattern, flags, files):
    flag_set = set(flags.split())

    line_number = "-n" in flag_set
    file_name_only = "-l" in flag_set
    ignore_case = "-i" in flag_set
    invert = "-v" in flag_set
    exact_match = "-x" in flag_set

    results = []

    for filename in files:
        found_match = False

        with open(filename) as file:
            lines = file.readlines()

        for number, line in enumerate(lines, start=1):
            line = line.rstrip("\n").rstrip("\r")

            search_line = line
            search_pattern = pattern

            if ignore_case:
                search_line = search_line.lower()
                search_pattern = search_pattern.lower()

            if exact_match:
                matched = search_line == search_pattern
            else:
                matched = search_pattern in search_line

            if invert:
                matched = not matched

            if matched:
                found_match = True

                if file_name_only:
                    break

                output = ""

                if len(files) > 1:
                    output += filename + ":"

                if line_number:
                    output += str(number) + ":"

                output += line
                results.append(output)

        if file_name_only and found_match:
            results.append(filename)

    if results:
        return "\n".join(results) + "\n"

    return ""
    