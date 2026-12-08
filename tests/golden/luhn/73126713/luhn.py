class Luhn:
    def __init__(self, card_num):        
        card_num = card_num.replace(" ", "")
        
        if len(card_num) <= 1:
            self.value = "1"
        else:
            try:
                int(card_num)
                self.value = card_num
            except:
                self.value = "1"
            

    def valid(self):

        number = str(self.value)
        
        double_list = [int(x) for x in number[-2::-2]]
        single_list = [int(x) for x in number[-1::-2]]
        doubled_list = []
        for x in double_list:
            doubled = x * 2
            if doubled >9:
                doubled -= 9
            doubled_list.append(doubled)

        sum_total = sum(doubled_list) + sum(single_list)
        return sum_total % 10 == 0

        
                