def exchange_money(budget, exchange_rate):
    return budget / exchange_rate
#print(exchange_money(127.5, 1.20))

def get_change(budget, exchanging_value):
    return budget - exchanging_value
print(get_change(463000, 5000))

def get_value_of_bills(denomination, number_of_bills):
    return denomination * number_of_bills
#print ("R", get_value_of_bills(17, 5))

def get_number_of_bills(amount, denomination):
    return int(amount // denomination)
#print (get_number_of_bills(127.5, 5))

def get_leftover_of_bills(amount, denomination):
    return amount % denomination
#print (get_leftover_of_bills(127.5, 20))

def exchangeable_value(budget, exchange_rate, spread, denomination):
    return (int(budget / (exchange_rate * (1 + spread / 100))) // denomination) * denomination
print (exchangeable_value(127.25, 1.20, 10, 20))
