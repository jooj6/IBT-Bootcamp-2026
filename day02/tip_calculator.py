bill_total = 10000
friends = 5

customers = ["yohannes", "yonas", "Abel", "tamiru", "hermon"]

def total_bill(total, friends, tip_rate=0.10):
    tip = total * tip_rate
    total_with_tip = total + tip

    print(f"Waiter received a tip of: {tip:.2f} ETB")

    return total_with_tip / friends

split = total_bill(bill_total, friends)

print(f"\nTotal Bill: {bill_total:.2f} ETB")
print(f"Tip Amount: {bill_total * 0.10:.2f} ETB")
print(f"Each friend will pay: {split:.2f} ETB\n")

for customer in customers:
    print(f"{customer} will pay: {split:.2f} ETB")