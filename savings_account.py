from bank_account import BankAccount

class SavingsAccount(BankAccount):
    def __init__(self,owner,balance,interest_rate):
        super().__init__(owner,balance)
        self.interest_rate=interest_rate

    def add_interest(self):
        pass