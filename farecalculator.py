# Bus Ticket Fare Calculator

base_fare = 100
age = int(input("Enter your age: "))

if age <= 5:
    fare = 0
elif age <= 12:
    fare = base_fare * 0.5  # 50% discount
elif age >= 60:
    fare = base_fare * 0.7  # 30% discount
else:
    fare = base_fare

print(f"Your ticket fare is: ₹{fare}")