n = int(input())
a = list(map(int, input().split()))
x = int(input())

b = []

for num in a:
    if num != x:
        b.append(num)

print(*b)
