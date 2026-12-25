class BankAccount:
    def __init__(self,owner,balance):
        self.owner=owner
        self.balance=balance

    def deposit(self,amount):
        if(amount<=0):
            print("Amount cannot be 0 or negative")
        else:
            self.balance+=amount
            print(f"Current balance is {self.balance}") 

    def withdraw(self,amount):
        if(amount> self.balance):
            print("Balance is insufficient")
        else:
            self.balance-=amount


