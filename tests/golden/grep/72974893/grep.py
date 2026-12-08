import os


def grep(pattern, flags, files):
    """Search files for pattern, honoring grep-style flags."""
    flag_list = flags.split()
    show_line_numbers = "-n" in flag_list
    show_file_only = "-l" in flag_list
    ignore_case = "-i" in flag_list
    invert = "-v" in flag_list
    exact_line = "-x" in flag_list

    # 多个文件时，匹配行前加文件名
    multiple_files = len(files) > 1

    output = []
    matched_files = []

    for filename in files:
        with open(filename, "r") as f:
            lines = f.read().splitlines()

        file_matched = False
        for line_number, line in enumerate(lines, start=1):
            # 匹配判断
            if exact_line:
                if ignore_case:
                    matched = line.lower() == pattern.lower()
                else:
                    matched = line == pattern
            else:
                if ignore_case:
                    matched = pattern.lower() in line.lower()
                else:
                    matched = pattern in line

            if invert:
                matched = not matched

            if matched:
                file_matched = True
                if show_file_only:
                    continue
                # 组装行前缀
                prefix = ""
                if multiple_files:
                    prefix += filename + ":"
                if show_line_numbers:
                    prefix += str(line_number) + ":"
                output.append(prefix + line)

        if file_matched:
            matched_files.append(filename)

    if show_file_only:
        return "".join(name + "\n" for name in matched_files)

    if not output:
        return ""
    return "\n".join(output) + "\n"