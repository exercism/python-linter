class Luhn:
    def __init__(self, card_num):
        self.card = card_num

    def mod_card(self, card_num):
        self.text = card_num
        self.text = self.text.replace(" ","")
        return self.text

    def valid(self):
        self.card = self.mod_card(self.card)
        if len(self.card) < 2:
            return False
        for num in self.card[::-1]:
            if not num.isdigit():
                return False
        if len(self.card) % 2 == 0:
           return self.is_credit()
        else :
            return self.is_sin()

    def is_credit(self):
        num_list = []
        for idx, num in enumerate(self.card[::-1]):
            if idx % 2 != 0:
                if int(num) * 2 > 9:
                    num_list.append(int(num) * 2 - 9)
                else :
                    num_list.append(int(num) * 2)
            else :
                num_list.append(int(num))
        print(num_list,sum(num_list))
        if sum(num_list) % 10 == 0:
            return True
        return False

    def is_sin(self):
        num_list = []
        for idx, num in enumerate(self.card[::-1]):
            if idx % 2 != 0:
                if int(num) * 2 > 9:
                    num_list.append(int(num) * 2 - 9)
                else :
                    num_list.append(int(num) * 2)
            else :
                num_list.append(int(num))
        print(num_list,sum(num_list))
        if sum(num_list) % 10 == 0:
            return True
        return False

