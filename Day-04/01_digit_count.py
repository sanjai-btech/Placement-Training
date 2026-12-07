num = abs(int(input()))
count = 0

if num == 0:
    print("1")
else:
    while num > 0:
        num //= 10
        count += 1
    print(count)
