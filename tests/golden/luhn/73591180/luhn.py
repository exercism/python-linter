
class Luhn:
    def __init__(self, card_num):
        self.card_num = card_num

    def valid(self):
        # Remove os espaços em branco
        number = self.card_num.replace(" ", "")

        # Verifica se possui pelo menos dois dígitos
        if len(number) <= 1:
            return False

        # Verifica se todos os caracteres são números
        if not number.isdigit():
            return False

        # Converte a string em uma lista de números
        digits = [int(digit) for digit in number]

        # Inverte a lista para começar pela direita
        digits.reverse()

        total = 0

        for index, digit in enumerate(digits):
            # Dobra cada segundo dígito
            if index % 2 == 1:
                digit *= 2

                # Se for maior que 9, subtrai 9
                if digit > 9:
                    digit -= 9

            total += digit

        # Verifica se a soma é divisível por 10
        return total % 10 == 0
