def addition(x, y):
    sum = x + y
    return sum

def subtraction(x, y):
    difference = x - y
    return difference

def division(x, y):
    quotiant = x / y
    return int(quotiant)

def multiplication(x, y):
    product = x * y
    return product

def percent(x, total):
    percentage = (x * 100) / total
    return percentage

print("The sum is equal to",addition(500, 145))
print("The difference is equal to", subtraction(900, 450))
print("The quotiant is equal to", division(120, 6))
print("The product is equal to", multiplication(70, 20))
print("The percentage is", percent(36, 50), "%")