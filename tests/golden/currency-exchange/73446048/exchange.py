"""Functions for calculating steps in exchanging currency.

Python numbers documentation: https://docs.python.org/3/library/stdtypes.html#numeric-types-int-float-complex

Overview of exchanging currency when travelling: https://www.compareremit.com/money-transfer-tips/guide-to-exchanging-currency-for-overseas-travel/
"""



def exchange_money(budget, exchange_rate):
    """calculate estimated value after exchange"""    
    new_budget = budget/exchange_rate
    return new_budget

print(f"the new budget is", exchange_money(150,1.2))



def get_change(budget, exchanging_value):
    currency_left = budget - exchanging_value
    return currency_left 
print(f"get change", get_change(127.5, 120.0))
    

    


def get_value_of_bills(denomination, number_of_bills):
    get_value = int(denomination*number_of_bills)
    return get_value
print(f"the value of the bills is", get_value_of_bills(124, 5))
    

    


def get_number_of_bills(amount, denomination):
    
    number_of_bills = amount//denomination
    return number_of_bills

print(f"the number of bills is", get_number_of_bills(204, 20))
    


def get_leftover_of_bills(amount, denomination):
    

    leftover_bills = amount - ((amount//denomination)*denomination)
    return leftover_bills
print(f"the leftover bills are", get_leftover_of_bills(230, 20))


def exchangeable_value(budget, exchange_rate, spread, denomination):
    
    new_value = ((budget/(exchange_rate+(exchange_rate*(spread/100))))//denomination)*denomination
    

    return int(new_value)
print(f"new value", exchangeable_value(204, 1.2, 10, 20))
