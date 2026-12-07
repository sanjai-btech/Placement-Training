n = int(input())

if n == 0:
    print("1")
else:
    sum_digits = 0
    while n > 0:
        digit = n % 10
        factorial = 1

        for i in range(1, digit + 1):
            factorial *= i

        sum_digits += factorial
        n //= 10

    print(sum_digits)
