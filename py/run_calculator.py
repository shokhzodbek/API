# calculator.py
from typing import List,  Union
from datetime import datetime


Number = Union[int, float]


class Calculator:

    def __init__(self) -> None:
        self.transactions: List[str] = []

    def add(self, a: Number, b: Number) -> Number:
        return a + b

    def sub(self, a: Number, b: Number) -> Number:
        return a - b

    def mul(self, a: Number, b: Number) -> Number:
        return a * b

    def div(self, a: Number, b: Number) -> Number:
        if b == 0:
            raise ZeroDivisionError("Division by zero is not allowed.")
        return a / b

 
    def _format_transaction(self, a: Number, op: str, b: Number, result: Number) -> str:
        ts = datetime.utcnow().isoformat(timespec="seconds") + "Z"

        def fmt(x):
            return int(x) if isinstance(x, float) and x.is_integer() else x
        return f"{ts} | {fmt(a)} {op} {fmt(b)} = {fmt(result)}"

    def record_transaction(self, a: Number, op: str, b: Number, result: Number) -> None:
        self.transactions.append(self._format_transaction(a, op, b, result))

    def get_transactions(self) -> List[str]:
        return list(self.transactions)

    def __repr__(self) -> str:
        return f"Calculator(transactions={len(self.transactions)})"

    # ---- Interactive runner (handles I/O) ----
    def run_interactive(self) -> None:

        running = True
        while running:
            try:
                cmd = input("Enter operation (+, -, *, /, history, exit): ").strip().lower()
                if cmd == "exit":
                    print("Goodbye.")
                    running = False
                    continue
                if cmd == "history":
                    if not self.transactions:
                        print("No transactions yet.")
                    else:
                        for t in self.transactions:
                            print(t)
                    continue

                if cmd not in {"+", "-", "*", "/"}:
                    print("Unknown command. Please enter +, -, *, /, history, or exit.")
                    continue

                raw_a = input("Enter first number: ").strip()
                raw_b = input("Enter second number: ").strip()
                try:
                    a = float(raw_a) if ('.' in raw_a or 'e' in raw_a.lower()) else int(raw_a)
                    b = float(raw_b) if ('.' in raw_b or 'e' in raw_b.lower()) else int(raw_b)
                except ValueError:
                    print("Invalid number input. Please enter numeric values.")
                    continue

                if cmd == "+":
                    result = self.add(a, b)
                elif cmd == "-":
                    result = self.sub(a, b)
                elif cmd == "*":
                    result = self.mul(a, b)
                else:  # cmd == "/"
                    try:
                        result = self.div(a, b)
                    except ZeroDivisionError as e:
                        print(e)
                        continue

                print(f"Result: {result}")
                self.record_transaction(a, cmd, b, result)

            except KeyboardInterrupt:
                print("\nInterrupted by user. Exiting.")
                running = False
            except Exception as e:
                print(f"Unexpected error: {e}")
                # in production we'd log this

# Allow running as a script
if __name__ == "__main__":
    Calculator().run_interactive()
