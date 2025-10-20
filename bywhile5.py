#automorphic number
n=int(input("Enter a number: "))
s=n**2
while(s>0):
    r=s%10
    if(r==n):
        print(n, "is automorphic")
