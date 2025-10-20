n=int(input("Enter any number of your choice: "))
m=n
a=0
while (n>0):
    r=(n%10)
    a= a*10+r
    n=n//10
print()
if(a==m):
    print(m, "is a palindromic number")
else:
    print(m, "is not a palindromic number")
    
