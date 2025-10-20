n=int(input("Enter a number: "))
m=n
s=0
p=1
while(m>0):
    r=m%10
    s=s+r
    p=p*r
    m=m//10
if(s==p):
    print(n,"is a spy number")
else:
    print(n, "is not a spy number")
