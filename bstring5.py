s=str(input("Enter a string: "))
c=s.upper()
s1=s2=final=""
l=len(c)
for i in range(0,l):
    s1=s1+c[i]
    if (c[i]=="A" or c[i]=="E" or c[i]=="I" or c[i]=="O" or c[i]=="U"):
        s2=s2+c[i]
final=s2+s1+"AY"
print(s, "in piglatin form is: ", final)
        
