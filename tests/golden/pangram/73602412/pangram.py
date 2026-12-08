def is_pangram(sentence):
    '''思路：先将sentence字符串全部大写（str.upper()）或小写（str.lower()）
    因为全字母句遍历后一定输出26个字母，这一特性完成检验每个字母是否都在sentence中'''
    sentence = sentence.upper()
    '''sentence.lower()'''
    for word in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        if word not in sentence:
            return False
    return True
    pass
