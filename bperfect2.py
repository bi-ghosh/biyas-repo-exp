print("All the perfect squares between 1 and 50 are as follows: ")
for i in range(1,51):
    s=(i**2)
    if(s**(1/2)==i):
        print(s)
