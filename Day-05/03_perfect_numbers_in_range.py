limit = int(input("Enter the limit: "))

print("Perfect numbers are:")

for number in range(1, limit + 1):
    total = 0

    for i in range(1, number):
        if number % i == 0:
            total = total + i

    if total == number:
        print(number)
