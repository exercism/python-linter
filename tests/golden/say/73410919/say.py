def number_converter(number):

    ones_and_hundreds_digit = {
        1: 'one',
        2: 'two',
        3: 'three',
        4: 'four',
        5: 'five',
        6: 'six',
        7: 'seven',
        8: 'eight',
        9: 'nine'
    }

    tens_digit_teen = {
        11: 'eleven',
        12: 'twelve',
        13: 'thirteen',
        14: 'fourteen',
        15: 'fifteen',
        16: 'sixteen',
        17: 'seventeen',
        18: 'eighteen',
        19: 'nineteen'
    }

    tens_digit = {
        2: 'twenty',
        3: 'thirty',
        4: 'forty',
        5: 'fifty',
        6: 'sixty',
        7: 'seventy',
        8: 'eighty',
        9: 'ninety'
    }
    
    output_text = []
    number = list(str(int(number)).zfill(3))
    
    for index,value in enumerate(number):
        if index == 0:
            output_text.append(ones_and_hundreds_digit.get(int(value),''))
            if output_text[0] != '':
                output_text[0] = output_text[0] + ' hundred '
        elif index == 1:
            if int(number[index]) == 1:
                output_text.append(tens_digit_teen.get(int(value+number[-1]),'ten'))
                break
            elif int(number[index]) > 1:
                if int(number[-1]) > 0:
                    output_text.append(tens_digit.get(int(value))+'-')
                else:
                    output_text.append(tens_digit.get(int(value)))
                    break
            else:
                output_text.append('')
        elif index == 2:
            if int(number[index]) >= 1:
                output_text.append(ones_and_hundreds_digit.get(int(value)))
            else:
                output_text.append('')

    joined_text = ''.join(output_text)
    
    return ' '.join(joined_text.split())

def say(number):
    if number < 0 or number > 999_999_999_999:
        raise ValueError("input out of range")

    if number == 0:
        return 'zero'
    
    text = str(number)
    number_holder = []
    
    for index in range(1,len(str(number))+1,3):
        if index == 1:
            number_holder.append(text[-int(index)-2:])
        else:
            number_holder.append(text[-int(index)-2:-int(index)+1])
    
    number_holder.reverse()
    
    suffix_based_on_len = {
        2: ' thousand',
        3: ' million',
        4: ' billion',
    }
    
    output_text = []
    for index in range(len(number_holder)):
        suffix = suffix_based_on_len.get(len(number_holder)-index,'')
        
        if number_holder[index] != '000':
            output_text.append((number_converter(number_holder[index])+suffix))
    
    return ' '.join(output_text)