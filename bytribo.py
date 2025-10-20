#tribonacci
a= -1
b=1
c=0
print("Tribonacci numbers: ")
for i in range(1,10):
    d=a+b+c
    print(d)
    a=b
    b=c
    c=d
