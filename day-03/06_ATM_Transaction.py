amount = int(input())

if amount <= 0:
    fee = 0
    print("Invalid Amount")
elif amount <= 1000:
    fee = 10
elif amount <= 5000:
    fee = 20
else:
    fee = 30

if amount > 0:
    print("Transaction Fee: Rs.", fee)
    print("Total Amount: Rs.", amount + fee)
