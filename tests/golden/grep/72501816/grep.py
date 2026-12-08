def grep(pattern, flags, files):
    result = []

    flag_set = set(flags.split()) if isinstance(flags, str) else set(flags)

    ignore_case = "-i" in flag_set
    invert_match = "-v" in flag_set
    line_number = "-n" in flag_set
    matching_files = "-l" in flag_set
    entire_line = "-x" in flag_set

    if ignore_case:
        pattern = pattern.lower()

    for filename in files:
        with open(filename, "r") as file:
            for number, line in enumerate(file, start=1):
                text = line.rstrip("\n")
                compare_text = text.lower() if ignore_case else text

                if entire_line:
                    matched = compare_text == pattern
                else:
                    matched = pattern in compare_text

                if invert_match:
                    matched = not matched

                if matched:
                    if matching_files:
                        if filename not in result:
                            result.append(filename)
                        break

                    output = ""

                    if len(files) > 1:
                        output += filename + ":"

                    if line_number:
                        output += str(number) + ":"

                    output += text
                    result.append(output)

    return "".join(line + "\n" for line in result)
    
    