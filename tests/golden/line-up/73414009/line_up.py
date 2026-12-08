def line_up(name, number):
    if not 0<number<1000:
        raise ValueError("number not in range")
    endings = {1:"st",2:'nd',3:'rd',"else":"th"}
    string_list = list(str(number))
    try:
        *rest, second, last = string_list
    except ValueError:
        try:
            second,last = string_list
        except ValueError:
            try:
                last = string_list[0]
            except KeyError:
                last=0
    finally:
        try:
            if second=='1' or int(last)>3 or last==0:
                end = endings['else']
            else:
                try:
                    end = endings[int(last)]
                except KeyError:
                    end = 'th'
        except UnboundLocalError:
            if int(last)>3 or last==0:
                end = endings['else']
            else:
                try:
                    end = endings[int(last)]
                except KeyError:
                    end = 'th'
       
    out = f'{name}, you are the {number}{end} customer we serve today. Thank you!'
    return out

