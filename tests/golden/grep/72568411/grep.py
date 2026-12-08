def grep(pattern, flags, files):
    result = []
    
    # Parse flags into easily readable boolean variables
    show_line_nums = "-n" in flags
    only_filenames = "-l" in flags
    case_insensitive = "-i" in flags
    invert_match = "-v" in flags
    exact_match = "-x" in flags
    
    # We only prepend the filename if there is more than one file being searched
    multiple_files = len(files) > 1
    
    for file in files:
        with open(file, 'r') as f:
            for line_num, line in enumerate(f.readlines(), 1):
                
                # Strip the trailing newline strictly for the comparison
                clean_line = line.rstrip('\n')
                
                # Apply case insensitivity if the flag is present
                match_line = clean_line.lower() if case_insensitive else clean_line
                match_pattern = pattern.lower() if case_insensitive else pattern
                
                # Check for an exact line match or a substring match
                if exact_match:
                    is_match = (match_line == match_pattern)
                else:
                    is_match = (match_pattern in match_line)
                    
                # Invert the result if the -v flag is present
                if invert_match:
                    is_match = not is_match
                    
                # If the line matches our criteria, format it for the output
                if is_match:
                    if only_filenames:
                        result.append(file + "\n")
                        break  # Stop checking this file, we only need its name once
                    
                    # Build the prefix based on the active flags and file count
                    prefix = ""
                    if multiple_files:
                        prefix += f"{file}:"
                    if show_line_nums:
                        prefix += f"{line_num}:"
                        
                    # Append the prefix to the original line (which still has its newline)
                    result.append(prefix + line)
                    
    # Join everything together into a single string
    return "".join(result)