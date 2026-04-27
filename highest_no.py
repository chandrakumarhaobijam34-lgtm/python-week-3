a=int(input("Enter the 1st no:"))
b=int(input("Enter the 2nd no:"))
c=int(input("Enter the 3rd no:"))
if(a>b and b>c):
    print(a,"is the largest no")
elif(b>a and a>c):
    print(b,"is the largest no")
else:
    print(c,"is the largest no")