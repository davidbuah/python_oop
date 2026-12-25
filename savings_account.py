from bank_account import BankAccount

class SavingsAccount(BankAccount):
    def __init__(self,owner,balance,interest_rate):
        super().__init__(owner,balance)
        self.interest_rate=interest_rate

    def add_interest(self):
        self.balance+=self.interest_rate*self.balance

    def withdraw(self, amount):
        if self.balance - amount < 50:
            raise ValueError("You cannot make this withdrawal")
        super().withdraw(amount)