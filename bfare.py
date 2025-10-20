d= int(input("Enter the distance travelled by the passenger (in km)= "))
if (d<=10):
    f=80
elif (d>10 and d<=20):
    f= 80+(6*(d-10))
elif (d>20 and d<=30):
    f= 80+60+(5*(d-20))
else:
    f= 80+60+50+(4*(d-30))

print ("The fare to be paid by the passenger = Rs.", f)
