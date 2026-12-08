def translate(text):
    vowel = ['o','i','a','e','u']
    special = ['xr','yt']
    # texts = text.replace(' ',' ,')
    texts = text.split()
    output = []
    for text in texts:
        if text[0] in vowel:
            output.append(text + 'ay')
        elif text[0:2] in special:
            output.append(text + 'ay')
        else:
            if text[0:2] == 'qu':
                output.append(text[2:] + text[:2] + 'ay')
            else:
                # for _ in range(text): range里面必须整数啊啊啊
                for _ in range(len(text)):
                    if _ == 0:
                        continue
                    
                    if text[_] == 'q' and text[_+1] == 'u':
                        # output.append(text[_+2:] + text[:_+2] + 'ay')这里的append有bug 因为当我检查到有一个条件符合之后没有跳出循环 循环还在继续 所以append list会一直进行
                        output.append(text[_+2:] + text[:_+2] + 'ay')
                        break
                    elif text[_] == 'y':
                        output.append(text[_:] + text[:_] + 'ay')
                        break
                        
                    elif text[_] in vowel:
                        output.append(text[_:] + text[:_] + 'ay')
                        break
    return " ".join(output)
                    

 # ------------------------ BUGGGGG 这里面的rule的使用时机还要看那个情况先出现!!!!
    # else:
    #     if 'qu' in text:
    #         # return text[index('qu'):] + text[index('qu')] + 'ay' 1. 找index写错 2. 这里只搬运了q
    #         return text[text.index('qu')+1:] + text[:text.index('qu') + 1] + 'ay'
    #     elif 'y' in text:
    #         return text[text.index('y'):] + text[:text.index('y')] + 'ay'
    #     else:
    #         vowel_list = [i for i in vowel if i in text]
    #         numlist = []
    #         for _ in vowel_list:
    #             # index = text.find(_) !!!!! 如果找不到会返回-1 !!!!!!!!
    #             numlist.append(text.find(_))
    #         return text[min(numlist):] + text[:min(numlist)] + 'ay'


 # ------------------------ BUGGGGG 这里面的rule的使用时机还要看那个情况先出现!!!!

