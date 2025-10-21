# test_calculator.py
import pytest
from calculator import Calculator

def test_add():
    c = Calculator()
    assert c.add(2, 3) == 5
    assert c.add(2.5, 1.5) == 4.0

def test_sub():
    c = Calculator()
    assert c.sub(5, 3) == 2
    assert c.sub(3, 5) == -2

def test_mul():
    c = Calculator()
    assert c.mul(4, 2) == 8
    assert c.mul(2.5, 2) == 5.0

def test_div():
    c = Calculator()
    assert c.div(10, 2) == 5
    with pytest.raises(ZeroDivisionError):
        c.div(1, 0)

def test_transactions_recording():
    c = Calculator()
    r = c.add(2, 3)
    c.record_transaction(2, "+", 3, r)
    assert len(c.get_transactions()) == 1
    assert "+" in c.get_transactions()[0]
