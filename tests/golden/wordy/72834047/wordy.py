def answer(question):
    question = question[8:-1].replace('plus', '+').replace('minus', '-').replace('multiplied by', '*').replace('divided by', '/').split()
    if any(char.isalpha() for char in question):
        raise ValueError('unknown operation')
    if (len(question) + 1) % 2 or any(x.replace('-', '').isdigit() == i % 2 for i, x in enumerate(question)):
        raise ValueError('syntax error')
    while len(question) > 1:
        question = [str(eval(''.join(question[:3])))] + question[3:]
    return int(float(question[0]))