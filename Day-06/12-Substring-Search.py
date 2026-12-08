s=input()
sub=input()
found=False
for i in range(len(s)-len(sub)+1):
    ok=True
    for j in range(len(sub)):
        if s[i+j]!=sub[j]:
            ok=False
            break
    if ok:
        found=True
        break
if found:
    print("Found")
else:
    print("Not Found")
