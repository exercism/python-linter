def  dispatch(hey_bob: str)->str:

    stripped_bob:str = hey_bob.strip()
    
    if ( stripped_bob is "" or None ) : 
        return "Fine. Be that way!"
    elif stripped_bob.isupper() and stripped_bob.endswith("?"):
      return "Calm down, I know what I'm doing!"
    elif stripped_bob.isupper():
        return "Whoa, chill out!"
    elif stripped_bob.endswith("?"):
        return "Sure."
    else:
        return "Whatever."
        
def response(hey_bob):

    return dispatch(hey_bob)
