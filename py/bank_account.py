from typing import List

class BankAccount():
    def __init__(self,owner:str,balance:float=0.0):
        self.owner = owner
        self.balance = balance
        self.transaction:List[str] = []

    def deposet(self,amount):
        if amount < 0:
            return ValueError("Amount must be positive")
        
        self.balance+=amount
        self.transaction.append(f"Deposited {amount} balance is now {self.balance}")


    def withdraw(self,amount):
        if amount < 0:
            return ValueError("Insufficient funds")
        
        self.balance-=amount
        self.transaction.append(f"Withdraw is {amount} balance is now {self.balance}")

    def __repr__(self):
        return F"BanckAccount owner is {self.owner} account balance is {self.balance}"
    
    def get_transactions(self)->List[str]:
        return self.transaction
    
    