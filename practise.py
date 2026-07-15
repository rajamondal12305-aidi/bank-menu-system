#BANKING SYSTEM 

balance = 1000

#function 1
def deposit(balance , amount):
    return balance + amount

#function 2
def withdraw(balance, amount):
    return balance - amount

#function 3
def check_balance(balance):
    print("Current Balance :", balance)

while True:
    
    print("\n ===== Bank Menu =====")
    print("1.Deposit")
    print("2.Withrdaw")
    print("3.Check Balance")
    print("4.Exit")
    choice = int(input("Enter your choice :"))
    
    if choice == 1:
        amount = int(input("Enter your deposit amount :"))
        balance = deposit(balance, amount)
        print("Current balance =", balance)

    elif choice == 2:
        amount = int(input("Enter your withdraw amount :"))
        if amount <= balance:
            balance = withdraw(balance, amount)
            print("Current balance is =", balance)
        else:
            print("Insufficient Balance!")
        
    elif choice == 3:
         check_balance(balance)
   
    else:
        print("Thank you for using our bank !")
        break
