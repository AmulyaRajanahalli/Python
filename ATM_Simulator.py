balance=10000

print("1.Check Balance")
print("2.Deposite")
print("3.Withdraw")

choice=int(input("Enter your choice:"))

if choice==1:
    print("Balance:",balance)
    
elif choice==2:
    amount=int(input("Enter deposite amount:"))
    balance+=amount
    print("New Balance:",balance)

elif choice==3:
    amount=int(input("Enter withdrawl amount:"))
    if amount<=balance:
        balance-=amount
        print("New Balance:",balance)
    else:
        print("Insufficient balance")

else:
    print("Invalid choice")
        







    
