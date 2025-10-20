#armstrong
n=int(input("Enter a number: "))
m=n
r=s=0
while (n>0):
    r=n%10
    s=s+(r**3)
    n=n//10
if(s==m):
    print(m, "is an arstrong number")
else:
    print(m, "is not an armstrong number")
