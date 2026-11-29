bill_amount = float(input("Enter total bill amount (₹): "))
paid_amount = float(input("Enter amount paid (₹): "))

if paid_amount < bill_amount:
    due_amount = bill_amount - paid_amount
    print(f"Due amount: ₹{due_amount:.2f}")
elif paid_amount > bill_amount:
    change = paid_amount - bill_amount
    print(f"Change to return: {change:.2f}")
else:
    print("Bill paid in full. No due amount.")