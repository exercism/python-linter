def grep(pattern, flags, files):
    options = flags.split()
    numbered = "-n" in options
    names_only = "-l" in options
    ignore_case = "-i" in options
    invert = "-v" in options
    whole_line = "-x" in options

    needle = pattern.lower() if ignore_case else pattern
    prefix_names = len(files) > 1
    output = ""

    for name in files:
        with open(name) as handle:
            for number, raw in enumerate(handle, start=1):
                line = raw.rstrip("\n")
                haystack = line.lower() if ignore_case else line
                found = haystack == needle if whole_line else needle in haystack
                if found == invert:
                    continue
                if names_only:
                    output += name + "\n"
                    break
                label = (name + ":" if prefix_names else "") + (
                    f"{number}:" if numbered else ""
                )
                output += label + line + "\n"
    return output
