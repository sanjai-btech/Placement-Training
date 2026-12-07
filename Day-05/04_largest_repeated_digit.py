num = abs(int(input("Enter a number: ")))
largest = -1

for digit in range(9, -1, -1):
    temp = num
    count = 0

    while temp > 0:
        last_digit = temp % 10

        if last_digit == digit:
            count = count + 1

        temp = temp // 10

    if count >= 2:
        largest = digit
        break

if largest == -1:
    print("No repeated digit")
else:
    print("Largest repeated digit =", largest)
