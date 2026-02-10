from python.bank.bankSystem import Customer

customers={}

def create_account():
    name=input("Enter the Name : ")
    age=int(input("Enter the Age : "))
    balance=float(input("Enter the initial balance : "))

    customer=Customer(name,age,balance)
    acco_no=customer.account.get_account_no()

    customers[acco_no]=customer
    print("\nAccount Created Succesfully")
    print("\nYour Account No. : ",acco_no)

def details():
    acco_no=input("Enter the Account No : ")
    customer=customers.get(acco_no)

    if customer:
        print(customer.details())
    else:
        print("\nAccount Not Found\n")

def deposit():
    acco_no=input("Enter the Account No : ")
    amount=float(input("Enter the Amount to be deposited : "))
    customer=customers.get(acco_no)

    if customer:
        try:
            customer.deposit(amount)
        except ValueError as e:
            print(e)
    else:
        print("\nAccount Not Found.\n")

def withdrawl():
    acco_no=input("Enter the Account No : ")
    amount=float(input("Enter the Amount to be deposited : "))
    customer=customers.get(acco_no)

    if customer:
        try:
            print(f"Balance : customer.withdrawl(amount)")
        except ValueError as e:
            print(e)
    else:
        print("\nAccount Not Found.\n")

def balance():
    acco_no=input("Enter the Account No : ")
    customer=customers.get(acco_no)

    if customer:
        customer.balance
    else:
        print("\nAccount Not Found\n")

def main():
    while True:
        print("\n1. Create New Account")
        print("2. Details of Account")
        print("3. Deposit")
        print("4. Withdrawl")
        print("5. Check Balance")
        print("6. Exit\n")

        choice=int(input("Enter your Choice : "))

        match choice:
            case 1:
                create_account()
            case 2:
                details()
            case 3:
                deposit()
            case 4:
                withdrawl()
            case 5:
                balance()
            case 6:
                print("\nThank you choosing our bank system")
                break
            case _:
                print("\nInvalid Input\n")

if __name__=="__main__":
    main()

