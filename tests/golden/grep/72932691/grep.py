"""Implement a simplified version of the grep command."""
import re
def grep(pattern, flags, files):
    """Search files for lines matching a regular expression pattern."""
    regex_flags = re.IGNORECASE if "-i" in flags else 0
    save_when_found = True if "-v" not in flags else False
    if "-x" in flags:
        pattern = f"^{pattern}$"
    regex = re.compile(pattern,regex_flags)   
    result = []
    for filename in files:
        with open(filename, "r") as file:
            for nline, line in enumerate(file, start=1): 
                found = regex.search(line) is not None
                if (found and save_when_found) or (
                    not found and not save_when_found
                ):
                    result.append((filename,nline,line))
    if "-l" in flags: 
        matching_files = {filename for (filename,nline,line) in result}
        return "".join(f"{filename}\n" for filename in files if filename in matching_files)
    if "-n" in flags:
        if len(files) > 1:
            return "".join(f"{filename}:{nline}:{line}" for (filename,nline,line) in result)
        return "".join(f"{nline}:{line}" for (filename,nline,line) in result)
    if len(files) > 1:
        return "".join(f"{filename}:{line}" for (filename,nline,line) in result)
    return "".join(line for (filename,nline,line) in result)