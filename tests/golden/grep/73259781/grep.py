def grep(pattern, flags, files):
    show_number = "-n" in flags
    ignore_case = "-i" in flags
    invert      = "-v" in flags
    exact       = "-x" in flags
    only_names  = "-l" in flags
    multi       = len(files) > 1

    pat = pattern.lower() if ignore_case else pattern

    def is_hit(text):
        target = text.lower() if ignore_case else text
        matched = (target == pat) if exact else (pat in target)
        return matched != invert

    def hits(filename):
        with open(filename) as f:
            for lineno, raw in enumerate(f, start=1):
                text = raw.rstrip("\n")
                if is_hit(text):
                    yield lineno, text

    def render(name, lineno, text):
        name_part = f"{name}:" if multi else ""
        num_part  = f"{lineno}:" if show_number else ""
        return f"{name_part}{num_part}{text}"

    if only_names:
        lines = [name for name in files if next(hits(name), None) is not None]
    else:
        lines = [
            render(name, lineno, text)
            for name in files
            for lineno, text in hits(name)
        ]

    return "".join(f"{line}\n" for line in lines)