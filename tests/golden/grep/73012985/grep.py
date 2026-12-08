def grep(pattern, flags, files):
    result = ""

    for filename in files:
        with open(filename, "r") as file:
            lines = file.readlines()

        for line_number, line in enumerate(lines, start=1):
            text = line.rstrip("\n")

            if "-i" in flags:
                search_pattern = pattern.lower()
                search_text = text.lower()
            else:
                search_pattern = pattern
                search_text = text

            if "-x" in flags:
                match = search_pattern == search_text
            else:
                match = search_pattern in search_text

            if "-v" in flags:
                match = not match

            if match:
                if "-l" in flags:
                    result += filename + "\n"
                    break

                output = text

                if "-n" in flags:
                    output = f"{line_number}:{output}"

                if "-h" not in flags and (
                    "-H" in flags or len(files) > 1
                ):
                    output = f"{filename}:{output}"

                result += output + "\n"

    return result