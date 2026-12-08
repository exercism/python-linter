#1 :Estimate value after exchange
def exchange_money (budget,exchange_rate):            # the amount of money you recive in exchanged_value
    """
    this function gives back the amount of money 
    you would receive in the foregin currency
    """
    return budget / exchange_rate
#2 :Calculate currency left after an exchange
def get_change(budget,exchanging_value):             # the amount of budget left after exchanging some of it 
    """
    this function gives back the remaining amount
    of your money after exhanging some part of it.
    """
    return budget - exchanging_value
#3 :Calculate value of bills
def get_value_of_bills(denomination,number_of_bills): # the total value for certaing number of bills you might exchange
    """
    This function gives the value of your
    exhchnaged_bills in totall
    """
    return denomination * number_of_bills
#4 :Calculate number of bills
def get_number_of_bills(amount,denomination):         # number of bills recieved after exchange
    """
    this function gives back the number of 
    foregin bill you would recieve in an exchange. 
    """
    return int(amount / denomination)
#5 :Calculate leftover after exchanging into bills
def get_leftover_of_bills(amount,denomination):
    """
    this function gives back the leftover of your money 
    after exchange in foreign currency
    """
    return float(amount % denomination )
#6 :Calculate value after exchange
def exchangeable_value(budget,exchange_rate,spread,denomination):
    """
    thid function gives back the final amount 
    you would recive after exchnaging your money.
    """
    actual_rate = exchange_rate + (exchange_rate * spread / 100 )
    exchanged = exchange_money(budget,actual_rate)
    return int(exchanged // denomination) * denomination

budget = 500
exchange_rate = 1.4
spread = 1.3
denomination = 15

print("\n\t💷 Exchnage_money without any fee included : ",exchange_money(budget,exchange_rate))
print("\n\t💷 Money left after exchange :" , get_change(budget, exchanging_value= 500) )
print("\n\t💷 The Value of exchnaged_bills :", get_value_of_bills(denomination , 23.80) )
print("\n\t💷 Bills fitting :" ,get_number_of_bills(357.142, denomination))
print("\n\t💷 Leftover after bills:", get_leftover_of_bills(500,denomination))
print("\n\t💷 Final exchangeable :", exchangeable_value(budget,exchange_rate,spread,denomination) )