num = abs(int(input("Enter a number: ")))

for digit in range(10):
    temp = num
    count = 0

    while temp > 0:
        last_digit = temp % 10

        if last_digit == digit:
            count = count + 1

        temp = temp // 10

    if count > 0:
        print(digit, "appears", count, "time(s)")

if num == 0:
    print("0 appears 1 time(s)")
