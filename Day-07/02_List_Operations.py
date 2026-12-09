a = list(map(int, input().split()))
op = input().strip().lower()

if op == "append":
    x = int(input())
    a.append(x)
elif op == "insert":
    i, x = map(int, input().split())
    a.insert(i, x)
elif op == "remove":
    x = int(input())
    if x in a:
        a.remove(x)
elif op == "pop":
    if a:
        a.pop()

print(*a)
