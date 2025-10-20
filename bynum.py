a = int(input("Enter the 1st number: "))
b = int(input("Enter the 2nd number: "))

if(a!=b):
    print ("Both numbers are unequal")
    
    if (a<b):
        s= a**2
        c= b**3
        d = c-s
        print ("Square of the smaller number is = ", s)
        print ("Cube of the greater number is =", c)
        print ("Difference between the results =", d)
        

    else:
        s= b**2
        c = a**3
        d= c-s
        print ("Square of the smaller number is = ", s)
        print ("Cube of the greater number is =", c)
        print ("Difference between the results =", d)
        
else:
    print ("Both numbers are equal")
