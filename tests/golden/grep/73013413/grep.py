
"""Search files for lines matching a fixed string."""


def grep(search_string, flags, files):
    """Return lines from files that match the search string."""

    # Convert the flags string into a set for convenient lookup.
    flag_set = set(flags.split())

    show_line_numbers = "-n" in flag_set
    show_file_names = "-l" in flag_set
    ignore_case = "-i" in flag_set
    invert_match = "-v" in flag_set
    match_entire_line = "-x" in flag_set

    # Case-insensitive matching.
    if ignore_case:
        search_string = search_string.casefold()

    results = []
    multiple_files = len(files) > 1

    for filename in files:
        matching_lines = []

        # Read the current file line by line.
        with open(filename, "r") as input_file:
            for line_number, line in enumerate(input_file, start=1):

                # Remove the newline character for comparison.
                line_content = line.rstrip("\n")

                if ignore_case:
                    line_content = line_content.casefold()

                # Check whether the line matches.
                if match_entire_line:
                    is_match = line_content == search_string
                else:
                    is_match = search_string in line_content

                # Reverse the matching result when -v is specified.
                if invert_match:
                    is_match = not is_match

                if is_match:
                    matching_lines.append((line_number, line))

        # The -l flag takes precedence over all other output flags.
        if show_file_names:
            if matching_lines:
                results.append(filename + "\n")
            continue

        # Format matching lines.
        for line_number, line in matching_lines:
            output_line = ""

            # Add the filename when searching multiple files.
            if multiple_files:
                output_line += filename + ":"

            # Add the line number when -n is specified.
            if show_line_numbers:
                output_line += str(line_number) + ":"

            output_line += line
            results.append(output_line)

    return "".join(results)
