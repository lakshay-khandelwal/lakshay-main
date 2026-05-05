# Electricity Bill Generator

units = float(input("Enter total units consumed: "))

if units <= 100:
    bill = units * 2
elif units <= 200:
    bill = (100 * 2) + (units - 100) * 3
elif units <= 300:
    bill = (100 * 2) + (100 * 3) + (units - 200) * 4
else:
    bill = (100 * 2) + (100 * 3) + (100 * 4) + (units - 300) * 5

print(f"Your total electricity bill is: ₹{bill}")