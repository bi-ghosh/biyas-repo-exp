n=int(input("Enter a number: "))
c=0
for i in range(1, n+1):
    if(n%i==0 and i!=n):
        c=c+i

print()
if(c==n):
    print(n, "is a perfect number")
else:
    print(n, "is not a perfect number")
