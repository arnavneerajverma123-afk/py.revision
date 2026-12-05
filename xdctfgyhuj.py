while True:
    try:
        bill = float(input("Enter the shopping bill amount: "))
        if bill <= 0:
            print("Invalid bill! Please enter an amount greater than 0.")
            continue
        break
    except ValueError:
        print("Invalid input! Please enter a valid number.")
while True:
    try:
        discount = float(input("Enter discount percentage: "))
        if discount < 0 or discount > 100:
            print("Invalid discount! Enter a value between 0 and 100.")
            continue
        break
    except ValueError:
        print("Invalid input! Please enter a valid number.")
discount_amount = bill * discount / 100
final_amount = bill - discount_amount
print("\n----- SHOPPING BILL -----")
print("Original Bill: Rs.", round(bill, 2))
print("Discount:", discount, "%")
print("Discount Amount: Rs.", round(discount_amount, 2))
print("Final Amount to Pay: Rs.", round(final_amount, 2))
print("-------------------------")