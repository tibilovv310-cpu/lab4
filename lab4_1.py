class BankAccount:
    def __init__(self, account_number, balance):
        self.account_number = account_number
        
        self.__balance = balance
    def deposit(self, amount):
        self.__balance += amount
        print(f"Deposited :{amount}\nNew balance: {self.__balance}")
    
    def get_balance(self):
        return self.__balance
    
account = BankAccount(account_number="123456",
                      balance=1500)
account.deposit(1000)
print(account.get_balance())
# account.__balance 