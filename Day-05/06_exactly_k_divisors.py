num = int(input("Enter a number: "))
k = int(input("Enter K: "))
count = 0

if num > 0:
    for i in range(1, num + 1):
        if num % i == 0:
            count = count + 1

if count == k:
    print("Yes, it has exactly", k, "divisors")
else:
    print("No, it does not have exactly", k, "divisors")
