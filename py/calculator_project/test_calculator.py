# test_calculator.py
import pytest
from calculator import calculate, format_transaction, save_transaction, load_transactions

def test_calculate_add():
    assert calculate(2, 3, "+") == 5
    assert calculate(2.5, 0.5, "+") == 3.0

def test_calculate_div_by_zero():
    with pytest.raises(ValueError):
        calculate(1, 0, "/")

def test_format_and_save_transaction(tmp_path):
    p = tmp_path / "tx.txt"
    rec = format_transaction(2, "+", 3, 5)
    save_transaction(str(p), rec)
    lines = load_transactions(str(p))
    assert len(lines) == 1
    assert "2 + 3 = 5" in lines[0]

def test_load_transactions_empty(tmp_path):
    p = tmp_path / "nonexistent.txt"
    lines = load_transactions(str(p))
    assert lines == []
