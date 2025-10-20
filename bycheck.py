a = int(input("Enter a number: "))
if(a>=0 and a<=9):
    print("The entered number is 1-digit")
    s1= a**2
    print ("Square is= ", s1)

elif(a>=10 and a<=99):
    print ("The entered number is 2-digit")
    s2= a**(1/2)
    print ("Square root is= ", s2)

elif(a>=100 and a<=999):
    print ("The entered number is 3-digit")
    s3= a**3
    print ("cube is= ", s3)

else:
    print ("Number is more than 3 digits")
