class Luhn:
    def __init__(self, card_num):
        self.card_num = card_num

    def valid(self):
        self.new_list = []
        for element in self.card_num:
            if element.isdigit():
                self.new_list.append(int(element))
            elif element == " ":
                continue
            else:
                return False
        if len(self.new_list) <= 1:
            return False
        self.new_list.reverse()
        for indexer in range(1, len(self.new_list), 2):
            self.new_list[indexer] *= 2
            if self.new_list[indexer] > 9:
                self.new_list[indexer] -= 9
        summarizer = sum(self.new_list)
        if summarizer % 10 == 0:
            return True
        else:
            return False

        

