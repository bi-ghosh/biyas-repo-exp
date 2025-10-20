n1=int(input("Enter the starting of range: "))
n2=int(input("Enter the end limit of range: "))
print("The perfect squares in the range are: ")
for i in range(n1,n2):
    s=i**2
    if(s**(1/2)==i):
        print(s)
        
            
