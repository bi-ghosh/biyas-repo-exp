n= int(input("Enter a number: "))
if (n%3==0):
    if(n%5==0):
        print(n, "is divisible by both 3 and 5")
    else:
        print(n, "is only divisible by 3 and not 5")
elif (n%5==0 and n%3!=0):
    print (n, "is only divisible by 5 and not by 3")
else:
    print (n, "is neither divisible by 3 or 5")
    
