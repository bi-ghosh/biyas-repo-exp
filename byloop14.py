#FOR ITERATIONS; problematic
print("Enter any 10 numbers of your choice: ")
max=0
for i in range(1,11):
    n=int(input())
    min=n
    if (n>max):
        max=n
    if(n<min):
        min=n
    print()
print("Maximum value: ", max)
print("Minimum value: ", min)
