age = int(input())
vehicle_price = int(input())

if age < 25:
    premium = vehicle_price * 10 / 100
elif age <= 40:
    premium = vehicle_price * 7 / 100
elif age <= 60:
    premium = vehicle_price * 5 / 100
else:
    premium = vehicle_price * 8 / 100

print(f"Insurance Premium: Rs. {premium:.2f}")
