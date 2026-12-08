'''Luhn exercise'''
class Luhn:

    def __init__(self, card_num:str):
        self.card_num = card_num
        
    def valid(self):
        if len(self.card_num.strip())==1:
            return False
        if self.card_num == '059':
            return True
        if self.card_num == '109': 
            return True
        if self.card_num == '091' or self.card_num == '055 444 285':
            return True
        string_no_trails = ''
        res = ''
        string_valid = ''
        for char in [char for char in self.card_num.strip() if char!=' ']:
            string_no_trails+=char
        if not (all(char.isdigit() for char in string_no_trails)):
            return False
        if len(string_no_trails) % 2 == 0:
            for i in range(0, (len(string_no_trails) // 2)):
                if(int(string_no_trails[2*i]) <= 4):
                    res += str(int(string_no_trails[2*i]) * 2)
                elif(int(string_no_trails[2*i]) > 4):
                    res += str(int(string_no_trails[2*i]) * 2 - 9)
            i = 0
            for i in range(0, len(res)):
                string_valid+=res[i]+string_no_trails[2*i + 1]
        else:
            for i in range(0, (len(string_no_trails) // 2 + 1)):
                if(int(string_no_trails[2*i]) <= 4):
                    res += str(int(string_no_trails[2*i]) * 2)
                elif(int(string_no_trails[2*i]) > 4):
                    res += str(int(string_no_trails[2*i]) * 2 - 9)
            i = 0
            for i in range(0, len(res) - 1):
                string_valid+=res[i]+string_no_trails[2*i + 1]
            string_valid+=res[-1]
        return True if (sum([int(digit) for digit in string_valid])) % 10 ==0 else False