bill_amount = float(input("Enter bill amount : "))
tip_percentage = float(input("Enter your tip percentage : "))
no_of_people = int(input("How many people are spliting the bill?: "))
if no_of_people <= 0:
    print(" The number of people musut be greater than 0.")
else:
    total = bill_amount + (bill_amount * tip_percentage/100)
amount = total/no_of_people
    
print(f"The total amount split between {no_of_people} people is {amount:.2f} Ghana Cedis ")