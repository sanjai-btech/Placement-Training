weight = float(input())

if weight <= 1:
    cost = 40
elif weight <= 5:
    cost = 70
elif weight <= 10:
    cost = 120
else:
    cost = 200

print("Shipping Cost: Rs.", cost)
