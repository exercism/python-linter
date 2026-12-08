def grep(pattern, flags, files):
    # Determine which flags are set
    n, l, i, v, x = "-n" in flags, "-l" in flags, "-i" in flags,\
                    "-v" in flags, "-x" in flags
    if i:
        pattern = pattern.lower()
    # Check if single file or more than 1
    multi = len(files) > 1
    output = ""
    for file in files:
        for line_num, line in enumerate(open(file).readlines()):
            if i:
                this_line = line.lower()
            else:
                this_line = line
            # Check if line of interest - pattern in it or all of it
            keep = not x and pattern in this_line or pattern + '\n' == this_line
            # v is omit so omit if it's true and keep isn't & keep if vice versa
            if v ^ keep:
                if l:
                    output += file + "\n"
                    # that's it for this file
                    break
                if multi:
                    output += f'{file}:'
                if n:
                    output += f'{line_num+1}:'
                output += line
                
    return output


