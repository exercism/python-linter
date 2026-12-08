class PhoneNumber:
    def __init__(self, number):
        number = self.clean_number(number)
        length = len(number)

        if length <10:
            raise ValueError("must not be fewer than 10 digits")
        if length >11:
            raise ValueError("must not be greater than 11 digits")
        if length == 11: 
            if number[0] != "1":
                raise ValueError("11 digits must start with 1")
            else:
                final_num = number[1:]
        if length ==10:
            final_num = str(number)
        
        if final_num[0]== "0":
            raise ValueError("area code cannot start with zero")
        if final_num[0]== "1":
            raise ValueError("area code cannot start with one")
        if final_num[3]== "0":
            raise ValueError("exchange code cannot start with zero")
        if final_num[3]== "1":
            raise ValueError("exchange code cannot start with one")            
        if any(c.isalpha() for c in final_num):
            raise ValueError("letters not permitted")
        if not final_num.isdigit():
            raise ValueError("punctuations not permitted")

        self.number = final_num
        self.area_code = final_num[:3]
        self.prettys = f"({self.area_code})-{final_num[3:6]}-{final_num[6:]}"
    
    def clean_number(self, num:str):
        things_to_clean = ",()-_+. "
        for n in things_to_clean:
            num = num.replace(n,"")
        return num

    def pretty(self):
        return self.prettys
