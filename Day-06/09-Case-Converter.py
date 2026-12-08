s=input()
r=""
for c in s:
    if "a"<=c<="z":
        r+=chr(ord(c)-32)
    elif "A"<=c<="Z":
        r+=chr(ord(c)+32)
    else:
        r+=c
print(r)
