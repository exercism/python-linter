def grep(pattern, flags, files):
    flags = flags.split()

    line_number_flag = "-n" in flags
    file_name_flag = "-l" in flags
    case_insensitive = "-i" in flags
    invert_flag = "-v" in flags
    entire_line_flag = "-x" in flags

    multiple_files = len(files) > 1

    result = []

    for filename in files:
        with open(filename) as file:
            lines = file.readlines()

        matches = []

        for number, raw_line in enumerate(lines, start=1):
            line = raw_line.rstrip("\r\n")

            search_line = line
            search_pattern = pattern

            if case_insensitive:
                search_line = line.casefold()
                search_pattern = pattern.casefold()

            if entire_line_flag:
                matched = search_line == search_pattern
            else:
                matched = search_pattern in search_line

            if invert_flag:
                matched = not matched

            if matched:
                matches.append((number, raw_line))

        # -l takes precedence over -n
        if file_name_flag:
            if matches:
                result.append(filename + "\n")
            continue

        for number, raw_line in matches:
            output = ""

            if multiple_files:
                output += filename + ":"

            if line_number_flag:
                output += str(number) + ":"

            output += raw_line
            result.append(output)

    return "".join(result)
    