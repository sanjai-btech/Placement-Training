n = int(input())
a = list(map(int, input().split()))

e = []
o = []

for x in a:
    if x % 2 == 0:
        e.append(x)
    else:
        o.append(x)

print(*e)
print(*o)
