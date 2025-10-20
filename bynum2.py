print("Enter 50 numbers including both '+'ve and '-'ve: ")
s1=s2=0
n1=n2=0
for i in range(0,51):
    n=int(input())
    if(n>0):
        n1=n1+1
        s1=s1+n

    elif(n<0):
        n2=n2+1
        s2=s2+n
print ("The number of positive numbers is= ", n1)
print ("The sum of the positive numbers is= ", s1)
print ("The number of negative numbers is= ", n2)
print ("The sum of the negative numbers is= ", s2)
