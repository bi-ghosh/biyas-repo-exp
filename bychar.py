a = int (input ("Enter the 1st number: "))
b = int (input("Enter the 2nd number: "))
c = int(input("Enter the 3rd number: "))
y = str (input("Enter a character: "))

if(y=='S' or y=='s'):
    sum = a+b+c
    print("Sum of the numbers= ", sum)
elif (y=='P' or y=='p'):
    product = a*b*c
    print ("Product of the numbers= ", product)
        
else:
    print ("Invalid Character")
    
