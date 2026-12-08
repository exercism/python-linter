def cipher_text(plain_text):
    # Normalize the input by removing non-alphanumeric characters and converting to lowercase
    normalized_text = ''.join(filter(str.isalnum, plain_text)).lower()

    # Determine the number of columns for the square
    length = len(normalized_text)
    if length == 0:
        return ""

    import math
    columns = math.ceil(math.sqrt(length))
    

    # Create the square by splitting the normalized text into rows
    rows = [normalized_text[i:i + columns] for i in range(0, length, columns)]
   

    # Read the square column-wise to create the ciphertext
    ciphertext = []
    for col in range(columns):
        for row in rows:
            if col < len(row):
                ciphertext.append(row[col])
        ciphertext.append(' ')  # Add a space after each column
    result = ''.join(ciphertext).rstrip()  # Remove trailing space
    
    #ensuring that spaces are padded
    m = result.split()
    l = len(m[0])
    final = []
    if any(len(i) < l for i in m):
        for i in m:
            print(f"1: {i}")
            if len(i) < l:
                i += ' '
            final.append(i)
        result = ' '.join(final)
    return result

answer = "clu hlt io "
print(cipher_text("Chill out.") == answer)  # Output: "tsf hiu isn"
