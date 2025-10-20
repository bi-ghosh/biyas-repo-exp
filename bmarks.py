a = str(input("Enter the name of the student: "))
m1=int(input("Enter the marks in English: "))
m2= int(input("Enter the marks in Mathematics: "))
m3= int(input("Enter the marks in Science: "))
if((m1+m3)/2 >= 80 and m2>=80):
    print (a, "is alloted Pure Science")
elif ((m1+m3)/2>=80 and m2>=60):
    print (a, "is alloted Bio Science")
elif ((m1+m2+m3)/3<60):
    print (a, "is alloted Commerce")
else:
    print(a, "is alloted Humanities")
