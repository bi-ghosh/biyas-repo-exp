#(1*2)+(2*3)+(3*4)+...+(19*20)
print("Series: (1*2)+(2*3)+...(19*20)")
sum=0
for i in range(1,20):
     sum = sum+(i*(i+1))

print("Sum of the series= ", sum)
