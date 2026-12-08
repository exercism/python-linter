def grep(pattern, flags, files):
    results = []

    for filename in files:
        matched_file = False

        with open(filename) as file:
            lines = file.readlines()

            for line_number, line in enumerate(lines, start=1):
                line = line.rstrip('\n')

                search_pattern = pattern
                search_line = line

                if "-i" in flags:
                    search_pattern = pattern.lower()
                    search_line = line.lower()

                if "-x" in flags:
                    match = search_pattern == search_line
                else:
                    match = search_pattern in search_line

                if "-v" in flags:
                    match = not match

                if match:
                    matched_file = True

                    if "-l" not in flags:
                        if "-n" in flags:
                            line = f"{line_number}:{line}"
                        
                        if len(files) > 1:
                            line = f"{filename}:{line}"
                            
                        results.append(line)

        if "-l" in flags and matched_file:
            results.append(filename)

    return "\n".join(results) + "\n" if results else ""