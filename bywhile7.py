#neon number
n=int(input("Enter a number: "))
s=n**2
sum=r=0
while(s>0):
    r=s%10
    sum=sum+r
    s=s//10
if(sum==n):
    print(n, "is a neon number")
else:
    print(n, "is not a neon number")
