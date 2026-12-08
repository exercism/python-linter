def grep(pattern, flags, files):
    result = []

    for file in files:
        with open(file) as f:
            lines = f.readlines()

        found = False

        for number, line in enumerate(lines, start=1):
            text = line.rstrip("\n")

            search = pattern.lower() if "-i" in flags else pattern
            compare = text.lower() if "-i" in flags else text

            match = compare == search if "-x" in flags else search in compare

            if "-v" in flags:
                match = not match

            if match:
                found = True

                if "-l" not in flags:
                    if len(files) > 1:
                        prefix = f"{file}:"
                    else:
                        prefix = ""

                    if "-n" in flags:
                        prefix += f"{number}:"

                    result.append(prefix + line)

        if found and "-l" in flags:
            result.append(file + "\n")

    return "".join(result)