n = int(input())
temp = n
count = 0
value = 0

while n > 0:
    n //= 10
    count += 1

n = temp
while n > 0:
    digit = n % 10
    value += digit ** count
    n //= 10

if temp == value:
    print("Armstrong Number")
else:
    print("Not Armstrong Number")
