n=int(input("Enter a number: "))
print("The digits of the number are: ")
d=s=0
while (n>0):
    d=n%10
    print(d)
    s=s+d
    n=n//10
print("The sum of the digits= ",s)
