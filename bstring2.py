s=str(input("Enter a string of your choice: "))
s1=""
c=s.lower()
l= len(c)
for ch in range(0,l):
    if(c[ch]=="e"):
        u=c[ch].replace("e","*")
        s1=s1+u
    else:
        s1=s1+c[ch]
print("The final string is: ",s1)
