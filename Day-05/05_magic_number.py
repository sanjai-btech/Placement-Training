num = int(input("Enter a number: "))
temp = abs(num)

while temp > 9:
    digit_sum = 0

    while temp > 0:
        digit = temp % 10
        digit_sum = digit_sum + digit
        temp = temp // 10

    temp = digit_sum

if num >= 0 and temp == 1:
    print("Magic Number")
else:
    print("Not a Magic Number")
