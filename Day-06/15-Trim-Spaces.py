s=input()
i=0
j=len(s)-1
while i<=j and s[i]==" ":
    i+=1
while j>=i and s[j]==" ":
    j-=1
print(s[i:j+1])
