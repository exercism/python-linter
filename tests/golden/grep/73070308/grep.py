
import re


def grep(pattern, flags, files):
    result = []

    flag_value = 0

    if "-i" in flags:
        flag_value = re.IGNORECASE

    invert = "-v" in flags
    exact = "-x" in flags
    show_line = "-n" in flags
    show_file = "-l" in flags

    regex = re.compile(pattern, flag_value)

    for filename in files:
        with open(filename, "r") as file:
            lines = file.readlines()

        file_found = False

        for number, line in enumerate(lines, start=1):
            text = line.rstrip("\n")

            if exact:
                matched = regex.fullmatch(text) is not None
            else:
                matched = regex.search(text) is not None

            if invert:
                matched = not matched

            if matched:
                file_found = True

                if show_file:
                    continue

                output = ""

                if len(files) > 1:
                    output += filename + ":"

                if show_line:
                    output += str(number) + ":"

                output += text

                result.append(output)

        if show_file and file_found:
            result.append(filename)

    return "\n".join(result) + ("\n" if result else "")
