import re


def grep(pattern, flags, files):
    result = []
    flag_set = set(flags.split())

    regex_flags = re.IGNORECASE if "-i" in flag_set else 0
    regex = re.compile(pattern, regex_flags)

    for filename in files:
        with open(filename) as file:
            lines = file.readlines()

        for number, line in enumerate(lines, start=1):
            text = line.rstrip("\n")

            matched = bool(regex.search(text))

            if "-x" in flag_set:
                matched = bool(regex.fullmatch(text))

            if "-v" in flag_set:
                matched = not matched

            if matched:
                if "-l" in flag_set:
                    result.append(filename)
                    break

                output = ""

                if "-H" in flag_set or len(files) > 1:
                    output += filename + ":"

                if "-n" in flag_set:
                    output += str(number) + ":"

                output += text
                result.append(output)

    return "\n".join(result) + ("\n" if result else "")