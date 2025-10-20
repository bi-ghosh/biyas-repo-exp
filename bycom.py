a = int(input("Enter the monthly sale: Rs."))
fa= 500
com = ((21.5)/100)*a
if (com>4200):
    bcom= (5/100)*com
    net = fa+com+bcom
    print ("Total payment = Rs.", net)
else:
    net = fa+com
    print ("Total payment = Rs.", net)
    
