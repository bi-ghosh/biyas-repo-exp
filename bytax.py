a = str (input("Enter your name: "))
n1 = int(input("Enter your age: "))
n2 = int(input("Enter your taxable income: Rs."))

if (n1<=60):
    print("Your income tax with other details are as follows")
    
    if(n2<=500000):
        net= 0
        
    elif (n2>500000 and n2<=750000):
        net = (n2-500000)*0.1
        
    elif (n2>750000 and n2<=1000000):
        net = ((n2-750000)*0.2)+30000
        
    else:
        net = ((n2-1000000)*0.3)+90000
       
else:
    print ("Wrong Category")
print()    
print ("Name: ", a)
print("Taxable income= Rs.", n2)
print("Income Tax= Rs.",net)
