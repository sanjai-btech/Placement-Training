data = float(input())

if data <= 1:
    charge = 0
elif data <= 3:
    charge = 20
elif data <= 5:
    charge = 50
elif data <= 10:
    charge = 100
else:
    charge = 200

print("Additional Charge: Rs.", charge)
