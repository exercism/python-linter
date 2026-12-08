def index_order(rails, message_length):
    """Returns the index every letter of a message must go to in order to form a rail fence cipher.
    Ex: [0, 4, 1, 3, 2] : {abcde} -> {aebdc}"""
    c = 2 * (rails-1)
    list_indexes = []
    for i in range(rails): 
        line = filter(lambda n : (n-i)%c==0 or (n+i)%c==0, [n for n in range(message_length)])
        list_indexes += line
    return list_indexes

def encode(message, rails):
    """Encodes a message using a rail fence cipher"""
    return "".join([message[i] for i in index_order(rails, len(message))])

def decode(encoded_message, rails):
    """Decodes a message using a rail fence cipher"""
    character_order = index_order(rails, len(encoded_message))
    decoded_message = ["?" for _ in range(len(encoded_message))]
    for encoded_index, decoded_index in enumerate(character_order):
        decoded_message[decoded_index] = encoded_message[encoded_index]
    return "".join(decoded_message)