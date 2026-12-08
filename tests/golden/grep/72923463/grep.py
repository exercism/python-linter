def grep(pattern, flags, files):
    def match_line(line, pattern, flags):
        if '-x' in flags:
            if '-i' in flags:
                return line.lower() == pattern.lower()
            return line == pattern
        if '-i' in flags:
            return pattern.lower() in line.lower()
        return pattern in line

    multiline = len(files) > 1
    results = []

    for file in files:
        try:
            with open(file, 'r') as f:
                lines = f.read().splitlines()
        except Exception:
            continue

        file_matches = []
        for idx, line in enumerate(lines, 1):
            matched = match_line(line, pattern, flags)
            if '-v' in flags:
                matched = not matched
            if not matched:
                continue

            if '-l' in flags:
                file_matches.append(line)
                break

            parts = []
            if multiline:
                parts.append(file)
            if '-n' in flags:
                parts.append(str(idx))
            parts.append(line)
            file_matches.append(':'.join(parts))

        if '-l' in flags:
            if file_matches:
                results.append(file)
        else:
            results.extend(file_matches)

    if not results:
        return ''
    return '\n'.join(results) + '\n'