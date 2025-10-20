#niven no.
n = int(input("Enter a number: "))
m=n
s=r=0
while (n>0):
    r=n%10
    s=s+r
    n=n//10
if(m%s==0):
    print(m, "is a niven no.")
else:
    print(m, "is not a niven no.")
