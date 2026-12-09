n = int(input())
a = list(map(int, input().split()))

b = list(set(a))

if len(b) < 2:
    print("NONE")
else:
    m = max(b)
    b.remove(m)
    print(max(b))
