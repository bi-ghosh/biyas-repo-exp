s=str(input("Enter a string: "))
l=len(s)
c=a=""
for i in range(0,l):
    c=c+s[i]
for j in range(-l,0):
    a=s[j]+a
    
if(c==a):
    print(s, "is palindrome")
else:
    print(s, "is not palindrome")
