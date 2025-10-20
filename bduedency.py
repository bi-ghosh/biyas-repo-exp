#dudency number
n=int(input("Enter a number: "))
m=n
s,c=0,1
while (m>0):
    r=m%10
    s=s+r
    m=m//10
c=c*(s**3)
if(c==n):
    print(n, "is a duedency number")
else:
    print(n, "is not a duedency number")
