def is_armstrong_number(number):
    total_value = 0
    unique_value = 0
    length = len(str(number))
    number_str = str(number)
    for i in range(0, length):
        unique_value = int(number_str[i])**length
        total_value += unique_value
    if total_value==number:
        return True
    return False

def main():
    is_armstrong_number()

if __name__ == "__main__":
    sys.exit(main())