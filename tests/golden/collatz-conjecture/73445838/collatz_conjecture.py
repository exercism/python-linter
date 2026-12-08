"""Get Collatz Conjecture Count"""

def steps(number):
    if number <= 0:
        raise ValueError("Only positive integers are allowed")

    return get_collatz_conjecture_count(number)

def get_collatz_conjecture_count(number):
    """
    
    """
    if number == 1:
        return 0
    if number % 2 == 0:
        return get_collatz_conjecture_count(number / 2) + 1
    return get_collatz_conjecture_count(number * 3 + 1) + 1