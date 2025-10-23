from typing import List

class BankAccount:
    """A simple representation of a bank account."""

    def __init__(self, owner: str, balance: float = 0.0):
        self.owner = owner
        self._balance = balance   # protected (encapsulated)
        self._transactions: List[str] = []

    def deposit(self, amount: float) -> None:
        """Deposit money into the account."""
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self._balance += amount
        self._transactions.append(f"Deposited {amount}. Balance: {self._balance}")

    def withdraw(self, amount: float) -> None:
        """Withdraw money, ensuring balance never goes negative."""
        if amount <= 0:
            raise ValueError("Withdraw amount must be positive")
        if amount > self._balance:
            raise ValueError("Insufficient funds")
        self._balance -= amount
        self._transactions.append(f"Withdrew {amount}. Balance: {self._balance}")

    @property
    def balance(self) -> float:
        """Read-only access to balance."""
        return self._balance

    def get_transactions(self) -> List[str]:
        """Return a copy of the transaction history."""
        return list(self._transactions)

    def __repr__(self) -> str:
        return f"BankAccount(owner={self.owner!r}, balance={self._balance})"


class SavingAccount(BankAccount):
    def __init__(self, owner:str, balance:float=0,interest_rate:float=0.05):
        super().__init__(owner, balance)
        self.interest_rate = interest_rate

    def apply_interest(self):
        interest = self._balance*self.interest_rate
        self._balance +=interest
        self._transactions.append(f"Interest {interest} balance {self.balance}")
    
    def __repr__(self):
        return f"SavingAccount  {self.owner} {self.balance}"
