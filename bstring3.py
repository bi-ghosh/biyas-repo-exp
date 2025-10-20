s=str(input("Enter a string: "))
lo=up=di=c=0
l=len(s)
for ch in range (0,l):
    if(s[ch].isupper()== True):
        up=up+1
    elif(s[ch].islower()==True):
        lo=lo+1
    elif(s[ch].isdigit()==True):
        di=di+1
    else:
        c=c+1
print("The no. of uppercase in", s, "is = ", up)
print("The no. of lowercase in", s, "is = ", lo)
print("The no. of digits in", s, "is = ", di)
print("The no. of special character in", s, "is = ", c)
