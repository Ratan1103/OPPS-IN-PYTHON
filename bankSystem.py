class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def details(self):
        return f"Details : \nName : {self.name}\nAge : {self.age}"
    
class Account:
    __account_counter=1000
    def __init__(self,balance):
        Account.__account_counter += 1
        self.__accountno=Account.__account_counter
        self.__balance=balance
    
    def get_account_no(self):
        return f"ABC01AN{self.__accountno}E"
    @property
    def balance(self):
        return self.__balance
    
    @balance.setter
    def balance(self,new_bal):
        self.__balance=new_bal

    def credited(self,amount):
        if amount<=0:
            raise ValueError("Amount should not be in negative.")
        self.balance=self.balance+amount

    def debited(self,amount):
        if amount<=0:
            raise ValueError("Amount should not be in negative.")
        if amount > self.balance:
            raise ValueError("Insufficient Funds")
        
        self.balance=self.balance-amount

class Customer(Person):
    def __init__(self, name, age,balance):
        super().__init__(name, age)
        self.account=Account(balance)

    def deposit(self,amount):
        self.account.credited(amount)

    def withdrawl(self,amount):
        self.account.debited(amount)

    def details(self):
        return (
            f"Account Details\n"
            f"Name : {self.name}\n"
            f"Age : {self.age}\n"
            f"Account No : {self.account.get_account_no()}\n"
            f"Balance : {self.account.balance}"
        )


    