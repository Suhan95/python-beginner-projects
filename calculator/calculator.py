while True:
    n1=float(input("\nEnter the first Number : "))
    op=input("Enter the Operator( + , - , * , / ) : ")
    n2=float(input("Enter the second Number : "))
    
    if op=='+':
        print("Result : ",int(n1+n2))
    elif op=='-':
        print("Result : ",int(n1-n2 ))
    elif op=='*':
        print("Result : ",int( n1*n2))
    elif op=='/':
        if n2!=0:
            print("Result : ",n1/n2 )
        else:
            print("Division By Zero Error, Not Allowed!!!")
    else:
        print("Invalid Input !,please Enter correct operator")

    ans=input("\nDo you want to Continue(y/n) ?\n")
    if ans.lower()=='n':
        break
print("Caluclator Stopped...")
