#NESTED NO.5
q=1
print("The pattern is as printed: ")
print()
for a in range (1,6):
    p=q
    for b in range (1, a+1):
        print(p, " ", end=' ')
        p=p+2
    q=q+2
    print()
