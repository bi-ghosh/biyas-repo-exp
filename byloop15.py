# m to n range numbers analysis
m=int(input("Enter the starting point: "))
n=int(input("Enter the terminating limit: "))
s1=s2=0
if(m<n):
    for i in range(m,n+1):
          if(i%2==0):
              s2=s2+i
          if(i%2!=0):
              s1=s1+i

    print("Sum of all odd numbers= ",s1)
    print("Sum of all even numbers= ",s2)
else:
    print ("Invalid input")
      
