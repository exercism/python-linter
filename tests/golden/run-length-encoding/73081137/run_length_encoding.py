def decode(string):
    # C * 앞에있는 숫자 => 숫자가 없으면 1로 취급
    if not string:
        return string
    #문자열이 시작되는 인덱스 찾고 그앞에 숫자있으며 ㄴ곱하고 문자열이면 곱하기 1
    index_list = [[index,c] for index, c in enumerate(string) if not c.isdigit()]
    answer_list =[]
    for index , item in enumerate(index_list):
        #"12WB12W3B24WB" [[2, 'W'], [3, 'B'], [6, 'W'], [8, 'B'], [11, 'W'], [12, 'B']]
        #전 아이템: index index_list[index-1][0]
        if index ==0:
            if string[0:item[0]] =='':
                answer_list.append('1')
            else:
                answer_list.append(string[0:item[0]])    
        elif string[index_list[index-1][0]+1:item[0]] == '':
            answer_list.append('1')
        else:
            answer_list.append(string[index_list[index-1][0]+1:item[0]])
    word_list = [c for c in string if not c.isdigit()]
    answer_tuple = tuple(zip(answer_list, word_list))
    answer = ""
    for x , y in answer_tuple:
        answer+= y*int(x)
    return answer
            
            
        


def encode(string):
    count = 1
    word_list = []
    if not string:
        return string
    for index , c in enumerate(string):
        if index > 0 and  c == string[index-1]:
            count +=1
        elif index > 0 and c != string[index-1]:
            word_list.append([string[index-1], count])
            count=1
    if index == len(string)-1:
        word_list.append([string[index],count])
    answer =""
    for item in word_list:
        if item[1]==1:
            answer += item[0]
        else:
            answer += str(item[1])+item[0]

    return answer
