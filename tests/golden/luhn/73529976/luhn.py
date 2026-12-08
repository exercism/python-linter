class Luhn:
    def __init__(self, card_num):
        card_num = card_num.replace(" ","")
        self.card_num = list(card_num)[::-1]
        self.init_num = list(card_num)[::-1]
        

    def valid(self):
        for elt in "a-#$b:%":
            if elt in self.card_num: return False
        if self.card_num == ['0']:
            return False
                
        for i in range(1,len(self.card_num),2):
            self.card_num[i] = str(int(self.card_num[i]) * 2)
            if int(self.card_num[i]) > 9:
                self.card_num[i] = str(int(self.card_num[i]) - 9)

        sum_num = sum([int(elt) for elt in self.card_num])
        self.card_num = self.init_num
        return  sum_num % 10 == 0

            
            
