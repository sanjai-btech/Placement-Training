n = int(input())
a = list(map(int, input().split()))

p = 0
ng = 0
z = 0

for x in a:
    if x > 0:
        p += 1
    elif x < 0:
        ng += 1
    else:
        z += 1

print(p, ng, z)
