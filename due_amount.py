amount= int(input("Enter your bill amount: "))
pay_amount= int(input("Enter the money you have: "))
due = amount - pay_amount
while due >= 0:
    if due == 0:
        print("You have payed the bill.")
    if due > 0:
        print(f"You still have to pay ${due}")
    break