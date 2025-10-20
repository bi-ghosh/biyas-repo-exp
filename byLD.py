a1= str(input ("Are you F/M? "))
if (a1=='F'):
    a2= str(input("Madam, Enter your name: "))
elif (a1=='M'):
    a2=str(input("Sir, Enter your name: "))
    
n1 = int(input("Enter the amount of purchase= Rs."))
a3 = str(input("Enter the type of purchase L/D? "))

if (a3=='L'):
    if (n1<=25000):
        d=0
        net= n1-d
    elif (n1>25001 and n1<=50000):
        d= n1*(5/100)
        net= n1-d
    elif(n1>50001 and n1<=100000):
        d= n1* (7.5/100)
        net= n1-d
    else:
        d = n1* (10/100)
        net= n1-d

if (a3=='D'):
    if (n1<= 25000):
        d = n1*(5/100)
        net= n1-d
    elif (n1> 25001 and n1<= 50000):
        d = n1*(7.5/100)
        net = n1-d
    elif (n1>50001 and n1<=100000):
        d = n1*(10/100)
        net= n1-d
    else:
        d = n1*(15/100)
        net= n1-d

print ("Name of the customer: ", a2)
print ("Net amount to be paid= Rs.", net)
    
    
