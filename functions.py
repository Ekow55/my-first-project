def main():
    x = int (input(" Whats x? "))
    print("x squared is", square(x))
    
def square(n):
    return n**2 # or pow(n,2)


# Assigning functions to exact words
# def hello(to = "world"):
#     print("hello,", to)
# hello()
# name = input("Whats your name? ")
# hello(name)

main()