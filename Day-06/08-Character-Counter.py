s=input()
for i in range(len(s)):
    seen=False
    for j in range(i):
        if s[i]==s[j]:
            seen=True
            break
    if not seen:
        n=0
        for c in s:
            if c==s[i]:
                n+=1
        print(s[i],n)
