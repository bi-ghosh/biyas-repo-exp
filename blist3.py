l=eval(input("Enter the list elements: "))
n=int(input("Enter a number to be searched: "))
flag= False
for i in range(len(l)):
    if(l[i]==n):
        flag=True
        break
if(flag==True):
    print("Search successful")
else:
    print("Search unsuccessful")
        
