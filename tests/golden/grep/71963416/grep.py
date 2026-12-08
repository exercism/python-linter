def grep(pattern, flags, files):

    lines_with_pattern = ""
    counter = 0
    should_search_pattern = True
    
    for file in files:
        counter = 0
        f = open(file, "r", encoding="utf-8")
        for linea in f:
            aux_linea = linea
            counter += 1
            if "-i" in flags:
                linea = linea.upper()
                pattern = pattern.upper()
            if "-v" in flags:
                should_search_pattern = False
            if "-x" in flags:
                if (pattern != linea.strip("\n")) == bool(should_search_pattern):
                    continue
            if (pattern in linea) == bool(should_search_pattern):
                if "-l" in flags:
                    if file not in lines_with_pattern:
                        lines_with_pattern = lines_with_pattern + file + "\n"
                else:
                    if "-n" in flags:
                        aux_linea = str(counter) + ":" + aux_linea
                    if len(files) > 1:
                        aux_linea = file + ":" + aux_linea
                    
                    lines_with_pattern = lines_with_pattern + aux_linea
                

    
    return lines_with_pattern
