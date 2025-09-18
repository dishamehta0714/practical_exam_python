

print("Welcome to the Bill Splitter App!\n")

while True:
 
    bill = float(input("Enter total bill amount: "))

    people = int(input("Enter number of people: "))

    pecentage= int(input("Enter tip percentage (0/5/10/15/20): "))


   
    amount_tip = (pecentage / 100) * bill

    total_bill= bill + amount_tip

    person = total_bill / people



    print(f"Tip Amount: ₹{amount_tip:}")

    print(f"Total Bill (with Tip): ₹{total_bill:}")

    print(f"Each person should pay: ₹{person:}\n")


    bill=input("Would you like to calculate another bill? (y/n): ")

    if bill != 'y':
        print("Thank you for using this App!")
        break

