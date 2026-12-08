def exchange_money(budget, exchange_rate):
    exchanging_value = float(budget) / float(exchange_rate)
    return exchanging_value 
print(exchange_money(127.5, 1.2))

def get_change(budget, exchanging_value):
    exchange_currency = budget - exchanging_value
    return exchange_currency
print(get_change(127.5 , 120))

def get_value_of_bills(denomination, number_of_bills):
    total_value_currency = int(denomination) * number_of_bills
    return total_value_currency
print(get_value_of_bills(5 , 128))

def get_number_of_bills(amount, denomination):
    unit_amount_number = float(amount) // int(denomination)
    return unit_amount_number
print(get_number_of_bills(127.5, 5))

def get_leftover_of_bills(amount, denomination):
    leftover_of_bills = (amount %denomination) 
    return leftover_of_bills
print( get_leftover_of_bills(127.5 , 20) )

def exchangeable_value(budget, exchange_rate, spread, denomination):
    x = spread / 100
    percent_spread_exchange_rate = x *  exchange_rate
    ultimate_exchange_rate = percent_spread_exchange_rate + exchange_rate
    exchangeable = ((budget/ultimate_exchange_rate ) // denomination) * denomination
    return int(exchangeable)
print(exchangeable_value(127.25 , 1.2 , 10 ,20))