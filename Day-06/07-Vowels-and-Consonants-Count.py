s=input()
v=0
c=0
for x in s:
    if x in "aeiouAEIOU":
        v+=1
    elif ("a"<=x<="z") or ("A"<=x<="Z"):
        c+=1
print("Vowels:",v)
print("Consonants:",c)
