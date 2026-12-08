def transpose(text):
    text_list = text.split("\n")
    max_len = max([len(item) for item in text_list])
    padded = [item.ljust(max_len) for item in text_list]
    res = []
    for j,col in enumerate(zip(*padded)):
        last = max(i for i,line in enumerate(text_list) if j < len(line))
        res.append("".join(col[:last+1]))
    
    return "\n".join(res)
    
