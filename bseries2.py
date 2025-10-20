#sum of(1+2)+(1+3)+(1+4)+...+(1+20)
print("Series: (1+2)+(1+3)+(1+4)+...+(1+20)")
sum,a = 0,1
for i in range(2,21):
    sum = sum+(a+i)
print("Sum of the series= ",sum)
    
