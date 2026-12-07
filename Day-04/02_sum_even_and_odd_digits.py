num = abs(int(input()))
even_sum = 0
odd_sum = 0

while num > 0:
    digit = num % 10
    if digit % 2 == 0:
        even_sum += digit
    else:
        odd_sum += digit
    num //= 10

print(f"Sum of even digits={even_sum}")
print(f"Sum of odd digits={odd_sum}")
