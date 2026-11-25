#WHILE LOOPS
# i = 3
# while i != 0:
#     print("meow")
#     i = i-1 
#     # For this, we want to loop meow and after each loop we woukld subtract 1 from it 
     
# i = 1
# while i <= 3:
#     print ("meow")
#     i += 1

#FOR LOOPS
# You can create a for loop to run a range of items in a list 
# for i in range(3):
#     print("meow")
    
# for i in [0,1,2]:
#     print("meow")

#You can use the multiplication sign, but it 
# would print em in a straight line. Use the new line escape to have them on separate lines 
# and if you want to remove the extra whitespace,you add the end="" syntax
# print("meow\n" *4, end="")

# while True:
#     n = int(input("What's n? "))
#     if n > 0:
#         break
# for i in range(n):
#     print("meow")


def main():
    number = get_number()
    meow(number)
    
def get_number():
    while True:
        n = int(input("What's n? "))
        if n > 0:
            return n
        else:
            break
        
def meow(number):
    for i in range(number):
        print(meow)
        
main()
meow(4)