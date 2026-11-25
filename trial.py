# name = str(input("What's your name? "))
# age = int(input("How old are you? "))

# print(f"Hello {name}, you are {age} years old")

# num1 = int(input("Enter the first number: "))
# num2 = int(input("Enter the second number: "))
# print(f"Addition: {num1+num2}")
# print(f"Difference: {num2-num1}")
# print(f"Product: {num1*num2}")
# print(f"Division: {num1/num2} ")

#Exercise 3
# def greet():
#     name = str(input("Enter your name: "))
#     print(f"Hello, {name}! Welcome to Python Programming")
    
# greet()

#Exercise 4
def calc():
    origin_price = int(input("Enter original price: "))
    profit_margin = (origin_price/2)
    selling_price = origin_price + profit_margin
    profit = selling_price - origin_price
    print(f"Selling price: {selling_price}")
    print(f"Profit:{profit}")
    return selling_price

calc()