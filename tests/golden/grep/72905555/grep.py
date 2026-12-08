def grep(pattern, flags, files):
    result = []

    flag_set = set(flags.split())

    multiple_files = len(files) > 1

    for filename in files:
        with open(filename, "r") as file:
            lines = file.readlines()

        file_matches = []

        for line_number, line in enumerate(lines, start=1):
            text = line.rstrip("\n")

            search_text = text
            search_pattern = pattern

            if "-i" in flag_set:
                search_text = search_text.lower()
                search_pattern = search_pattern.lower()

            if "-x" in flag_set:
                matched = search_text == search_pattern
            else:
                matched = search_pattern in search_text

            if "-v" in flag_set:
                matched = not matched

            if matched:
                if "-l" in flag_set:
                    file_matches = [filename]
                    break

                output = ""

                if multiple_files:
                    output += filename + ":"

                if "-n" in flag_set:
                    output += str(line_number) + ":"

                output += text
                file_matches.append(output)

        result.extend(file_matches)

    if not result:
        return ""

    return "\n".join(result) + "\n"