# calculator.py
from datetime import datetime
from typing import List, Union
import os

Number = Union[int, float]


def calculate(a: float, b: float, op: str) -> float:
    """
    Perform arithmetic operation.

    Args:
        a (float): first operand
        b (float): second operand
        op (str): one of '+', '-', '*', '/'

    Returns:
        float: result

    Raises:
        ValueError: if op unsupported or division by zero attempted.
    """
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        if b == 0:
            raise ValueError("Division by zero")
        return a / b
    raise ValueError("Unsupported operation")


def format_transaction(a: Number, op: str, b: Number, result: Number) -> str:
    """
    Format transaction as human-readable string with UTC timestamp.
    Example: "2025-10-21T20:00:00Z | 2 + 3 = 5"
    """
    ts = datetime.utcnow().replace(microsecond=0).isoformat() + "Z"

    def fmt(x: Number) -> str:
        if isinstance(x, float) and x.is_integer():
            return str(int(x))
        return str(x)

    return f"{ts} | {fmt(a)} {op} {fmt(b)} = {fmt(result)}"


def save_transaction(path: str, record: str) -> None:
    """Append a transaction record to file (creates file if not exists)."""
    with open(path, "a", encoding="utf-8") as f:
        f.write(record + "\n")


def load_transactions(path: str) -> List[str]:
    """Load transactions from file. If file doesn't exist return empty list."""
    if not os.path.exists(path):
        return []
    with open(path, "r", encoding="utf-8") as f:
        return [line.rstrip("\n") for line in f]


def main(path: str = "transactions.txt") -> None:
    """
    Interactive calculator loop. Commands:
    - +, -, *, /
    - history: show transactions
    - exit: quit
    """
    print("Simple calculator. Commands: + - * / | 'history' | 'exit'")
    while True:
        cmd = input("Enter operation (+, -, *, /, history, exit): ").strip().lower()
        if cmd == "exit":
            print("Goodbye.")
            break
        if cmd == "history":
            lines = load_transactions(path)
            if not lines:
                print("No transactions yet.")
            else:
                for l in lines:
                    print(l)
            continue
        if cmd not in {"+", "-", "*", "/"}:
            print("Unknown command. Please enter +, -, *, /, history, or exit.")
            continue

        raw_a = input("Enter first number: ").strip()
        raw_b = input("Enter second number: ").strip()
        try:
            a = float(raw_a)
            b = float(raw_b)
        except ValueError:
            print("Invalid number input. Please enter numeric values.")
            continue

        try:
            result = calculate(a, b, cmd)
        except ValueError as e:
            print(e)
            continue

        record = format_transaction(a, cmd, b, result)
        try:
            save_transaction(path, record)
        except Exception as e:
            print(f"Warning: could not save transaction: {e}")
        print(f"Result: {result}")


if __name__ == "__main__":
    main()
