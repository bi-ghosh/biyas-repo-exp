#fibonacci numbers
a= -1
b=1
c=0
print ("FIBONACCI NUMBERS: ")
for i in range(1,13):
    c=a+b
    print(c)
    a=b #swap
    b=c #swap 
