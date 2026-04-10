class BankAccount_skgp:
    def __init__(self, account_name, balance):
        self.account_name = account_name
        self.balance = balance
    
    def deposit_skgp(self, amount):
        self.balance += amount
        print("Deposit successful")
    
    def withdraw_skgp(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Withdrawal successful")
        else:
            print("Insufficient balance")
    
    def display_balance_skgp(self):
        print("Balance:", self.balance)

account_skgp = BankAccount_skgp("Juan", 5000)
account_skgp.deposit_skgp(1000)
account_skgp.withdraw_skgp(2000)
account_skgp.display_balance_skgp()
