a = int(input("Enter a number: "))
if (a>=0 and a%2==0):
    print ("The number is positive even. ", a+2, a+4, a+6)
elif (a<0 and a%2!=0):
    print ("The number is negative odd. ", a-2, a-4, a-6)
else:
    print ("The number is neither a positive even nor negative odd")
