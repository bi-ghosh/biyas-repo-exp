l=eval(input("Enter the list elements: "))
s,p=0,1
for i in range(len(l)):
    if(l[i]%2==0):
        s=s+l[i]
    elif(l[i]%2!=0):
        p=p*l[i]
print("sum of the even integers= ",s)
print("product of the odd integers= ",p)
