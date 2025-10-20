n=int(input("Enter any number: "))
max=min=n #multiple assignment; assign the value of n
print("Enter any 09 numbers")
for i in range(1,10):
    m=int(input())
    if(m>max):
        max=m
    if(m<min):
        min=m
print()
print("Greatest number is= ", max)
print("Smallest number is= ", min)
