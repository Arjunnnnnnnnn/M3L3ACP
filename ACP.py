bill=float(input("Enter bill amount: "))
paid=float(input("Enter amount paid: "))
change=paid-bill
print(f"Bill Amount: {bill}")
print(f"Amount Paid: {paid}")
if change > 0:
    print(f"Change to return: {change}")
else:
    pass