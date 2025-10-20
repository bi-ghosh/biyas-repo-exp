l=eval(input("Enter the list elements: ")) 
s=0
for i in range (len (l)) :
    s=s+(l[i])

average=s/(len(l))
print("sum of the list elements= ",s)
print("average of the list elements= ",average)
