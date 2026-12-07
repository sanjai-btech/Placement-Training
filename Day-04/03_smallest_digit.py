n = abs(int(input()))

if n == 0:
    print("0")
else:
    min_value = 10
    while n > 0:
        digit = n % 10
        if digit < min_value:
            min_value = digit
        n //= 10

    print(min_value)
