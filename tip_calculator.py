bill_amount = float(input("Enter bill amount : "))
tip_percentage = float(input("Enter your tip percentage : "))
no_of_people = int(input("How many people are spliting the bill?: "))
if no_of_people <= 0:
    print(" The number of people musut be greater than 0.")
else:
    tip_amount = bill_amount * tip_percentage/100
    total = bill_amount + tip_amount
    amount = total/no_of_people
print("=" * 40)
print(f"""
      !!!!RECIEPT FOR PURCHASE!!!!
      Sub-total : {bill_amount:.2f}
      Tip : {tip_amount:.2f}
      -----------------------------------
      Total : {total:.2f}
      Amount_per_person : {amount:.2f}
      
      """)
print("=" * 40)
