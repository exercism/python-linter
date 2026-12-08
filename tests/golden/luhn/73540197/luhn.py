class Luhn:
    def __init__(self, card_num):
        self.clean_card_number = str(card_num).replace(' ','')[::-1]
        
    def valid(self):
        if len(self.clean_card_number) == 1:
            return False

        char_check = all(char.isdigit() for char in self.clean_card_number)
        if char_check == False:
            return False

        self.double_list = []
        for index in range(1,len(self.clean_card_number),2):
            self.double = int(self.clean_card_number[index])*2
            if self.double > 9:
                self.double_list.append(self.double - 9)
            else:
                self.double_list.append(self.double)
        
        self.static_list = [int(self.clean_card_number[index]) for index in range(0,len(self.clean_card_number),2)]
    
        if (sum(self.double_list) + sum(self.static_list)) % 10 == 0:
            return True
        return False
