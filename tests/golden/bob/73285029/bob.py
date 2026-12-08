def response(prompt):
    whitesp=[""," ", "    ", "\t"]
    if prompt.strip().endswith("?"):
        if prompt.isupper():
            return "Calm down, I know what I'm doing!"
        return "Sure."
    elif prompt.isupper():
        return "Whoa, chill out!"
    else:
        for char in whitesp:
            if prompt.strip()=="":
                return "Fine. Be that way!"
        else:
            return "Whatever."
            
        
