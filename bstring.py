s=str(input("Enter any word of your choice: "))
l=len(s)
c1=c2=0
print("The number of vowels are: ")
for ch in range(0,l):
    if(s[ch]=="A" or s[ch]=="a" or s[ch]== "E" or s[ch]=="e" or s[ch]=="I" or s[ch]=="i" or s[ch]=="O" or s[ch]=="o" or s[ch]=="U" or s[ch]=="u"):
        c1=c1+1
        print(s[ch])
    else:
        c2=c2+1
        print()
print("The no. of vowels are: ",c1)
print("The no. of consonants are: ", c2)
