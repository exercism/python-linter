"""Complete the exercism Grep exercice"""
import re


def grep(pattern, flags, files):
    """
    Pattern : The string to search for
    Flags : Special behaviours
    Files : The files to search
    return : str : Lines in the files that match the pattern
    """
    result = ""
        
    case_insensitive = "-i" in flags
    add_line_number  = "-n" in flags
    return_title     = "-l" in flags
    match_whole_line = "-x" in flags
    invert_program   = "-v" in flags
    add_file         = len(files) > 1

    if case_insensitive:
        reg_flags = re.I
    else:
        reg_flags = re.NOFLAG
    
    if match_whole_line:
        pattern = "^" + pattern + "\n"
    
    reg_pattern = re.compile(pattern, reg_flags)
    
    for file in files:
        with open(file) as text:
            for index, line in enumerate(text):
                if check_for_pattern(line, invert_program, reg_pattern):
                    if return_title:
                        result += file + "\n"
                        break
                    if add_file:
                        result += file + ":"
                    if add_line_number:
                        result += str(index + 1) + ":"
                    result += line
                    
    return result

def check_for_pattern(line, invert_program, reg_pattern):
    """
    Redirect the program to the correct way to analyse the problem, depending on if it needs to       match the whole line
    Result : True or False
    """
    return invert_program != bool(reg_pattern.search(line))