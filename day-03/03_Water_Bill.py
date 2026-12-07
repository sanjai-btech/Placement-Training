litres = int(input())

if litres <= 1000:
    bill = litres * 0.5
elif litres <= 5000:
    bill = (1000 * 0.5) + (litres - 1000) * 1
elif litres <= 10000:
    bill = (1000 * 0.5) + (4000 * 1) + (litres - 5000) * 2
else:
    bill = (1000 * 0.5) + (4000 * 1) + (5000 * 2) + (litres - 10000) * 3

print(f"Water Bill: Rs. {bill:.2f}")
