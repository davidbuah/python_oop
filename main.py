from bank_account import BankAccount
from savings_account import SavingsAccount

account=BankAccount("Ama",100)

try:
    account.deposit(-500)
except ValueError as error:
    print(error)

print(account.balance)




savings = SavingsAccount("Kofi", 200, 0.05)

savings.add_interest()     # 200 + 10 = 210
savings.withdraw(100)      # 210 - 100 = 110

try:
    savings.withdraw(80)   # would leave 30
except ValueError as error:
    print(error)

print(savings.balance)     # 110.0