#factors
fact,c=1,0
n=int(input("Enter any number of your choice: "))
print("All the factors of", n, "are :")
for i in range(1,n+1):
    if(n%i==0):
        c=c+1
        print(i)
print()
print("The number of factors are: ", c)
        
