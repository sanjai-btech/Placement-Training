n = int(input())
a = list(map(int, input().split()))

p = []
ng = []

for x in a:
    if x > 0:
        p.append(x)
    elif x < 0:
        ng.append(x)

print(*p)
print(*ng)
