#NESTED NO.9; the backtracker
q=1
print("The pattern is as printed: ")
print()
for a in range (1,9, +2):
    p=q
    for b in range (7, a-1, -1):
        print(p, " ", end=' ')
        p=p+1
    
    print()
