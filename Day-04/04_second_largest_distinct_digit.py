num = abs(int(input()))
max_value = -1
second_max = -1

if num == 0:
    print("-1")
else:
    while num > 0:
        digit = num % 10
        if digit > max_value:
            second_max = max_value
            max_value = digit
        elif digit < max_value and digit > second_max:
            second_max = digit
        num //= 10

    print(second_max)
