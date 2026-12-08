def commands(binary_str):
    string=[]
    for index,i in enumerate(binary_str[::-1]):
        if index==0 and i == '1':
            string.append('wink')
        if index==1 and i=='1':
            string.append('double blink')
        if index==2 and i =='1':
            string.append('close your eyes')
        if index==3 and i =='1':
            string.append('jump')
        if index==4 and i =='1':
            return string[::-1]
    return string
        
    pass
