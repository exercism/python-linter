def response(hey_bob):
    "Function predicts bob's response"
    cleaned_txt=hey_bob.strip ().strip (" 123456789\):")
    if cleaned_txt.isupper () and cleaned_txt.endswith ("?"):
        answer="Calm down, I know what I'm doing!"
    elif cleaned_txt.endswith ("?") :
        answer= "Sure."
    elif cleaned_txt.isupper ():
        answer="Whoa, chill out!"
    elif cleaned_txt=="" :
        answer="Fine. Be that way!"
    else:
        answer="Whatever."
    return answer
    
