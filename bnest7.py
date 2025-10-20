#NESTED NO.7
q,i="*","#"
print("The pattern is as printed: ")
print()
for a in range (1,6):
    p=q
    for b in range (1, a+1):
        if(b%2==0):
            print (i, " ", end=' ')
        else:
            print(p, " ", end=' ')
        
    
    print()
