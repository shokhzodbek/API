import pytest
from bank_account import BankAccount

def test_deposet():
    account = BankAccount("Ali",2000)
    account.deposet(300)
    assert account.balance==2300
    assert "Deposit 500 balance is now 1500" in account.get_transactions()

def test_withdraw():
    account = BankAccount('Sardor',2000)
    account.withdraw(500)
    assert account.balance == 1500
    assert "Withdraw 1500 balance is now 1500" in account.get_transactions()

    with pytest.raises(ValueError):
        account.withdraw(1500)

def test_trans_history():
    account = BankAccount("Ali")
    account.deposet(800)
    account.withdraw(400)
    transactions = account.get_transactions()
    assert len(transactions)==2
    assert "Deposit 800 balance is now 800"
    assert "Withdraw 400 balance is now 400"
