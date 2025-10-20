n=int(input("Enter a number: "))
while(n>0):
    r=n%10
    max=min=r
    n=n//10
    if(r>max):
        max=r
    elif(r<min):
        min=r
print("The maximum among the digits is: ",max)
print("The minimum among the digits is: ", min)
