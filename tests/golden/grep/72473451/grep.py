def grep(pattern, flags, files):
    result = []

    for filename in files:
        with open(filename) as file:
            lines = file.readlines()

        file_matches = False

        for line_number, line in enumerate(lines, start=1):
            text = line.rstrip("\n")

            if "-i" in flags:
                matched = pattern.lower() in text.lower()
                if "-x" in flags:
                    matched = pattern.lower() == text.lower()
            else:
                matched = pattern in text
                if "-x" in flags:
                    matched = pattern == text

            if "-v" in flags:
                matched = not matched

            if matched:
                file_matches = True

                if "-l" not in flags:
                    output = text

                    if len(files) > 1:
                        output = filename + ":" + output

                    if "-n" in flags:
                        if len(files) > 1:
                            output = filename + ":" + str(line_number) + ":" + text
                        else:
                            output = str(line_number) + ":" + output

                    result.append(output)

        if "-l" in flags and file_matches:
            result.append(filename)

    return "".join(line + "\n" for line in result)