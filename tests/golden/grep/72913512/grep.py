def grep(pattern, flags, files):
    pass

def grep(pattern, flags, files):
    options = set(flags.split())
    line_numbers = "-n" in options
    names_only = "-l" in options
    ignore_case = "-i" in options
    invert = "-v" in options
    whole_line = "-x" in options

    needle = pattern.lower() if ignore_case else pattern
    show_filename = len(files) > 1
    output = []

    for filename in files:
        with open(filename) as f:
            for number, raw_line in enumerate(f, start=1):
                line = raw_line.rstrip("\n")
                haystack = line.lower() if ignore_case else line

                matched = (haystack == needle) if whole_line else (needle in haystack)
                if matched == invert:
                    continue

                if names_only:
                    output.append(f"{filename}\n")
                    break  # one entry per file is enough

                prefix = ""
                if show_filename:
                    prefix += f"{filename}:"
                if line_numbers:
                    prefix += f"{number}:"
                output.append(f"{prefix}{line}\n")

    return "".join(output)