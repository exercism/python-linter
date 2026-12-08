def grep(pattern, flags, files):
    output = ""
    if "-i" in flags:
        pattern = pattern.lower()
    for file in files:
        lines = open(file, "r").readlines()
        for linenum in range(len(lines)):
            line = lines[linenum]
            if "-i" in flags:
                line = line.lower()
            if line[:-1] == pattern and "-v" not in flags:
                if "-l" in flags:
                    output += file + "\n"
                    break
                if len(files) > 1:
                    output += file + ":"
                if "-n" in flags:
                    output += f"{linenum + 1}:"
                output += lines[linenum]
            elif pattern in line and "-v" not in flags and "-x" not in flags:
                if "-l" in flags:
                    output += file + "\n"
                    break
                if len(files) > 1:
                    output += file + ":"
                if "-n" in flags:
                    output += f"{linenum + 1}:"
                output += lines[linenum]
            elif pattern not in line and "-v" in flags and "-x" not in flags:
                if "-l" in flags:
                    output += file + "\n"
                    break
                if len(files) > 1:
                    output += file + ":"
                if "-n" in flags:
                    output += f"{linenum + 1}:"
                output += lines[linenum]
            elif line[:-1] != pattern and "-x" in flags and "-v" in flags:
                if "-l" in flags:
                    output += file + "\n"
                    break
                if len(files) > 1:
                    output += file + ":"
                if "-n" in flags:
                    output += f"{linenum + 1}:"
                output += lines[linenum]
    return output