"""
Problem-1: Create a small calculator which performs Addition, Subtraction,
Multiplication and Division using a class.

Inputs (each on a new line):
  a : float
  b : float
  operation : string (one of: addition, subtraction, multiplication, division)
              You may also use: add/sub/mul/div or + - * /

Output:
  single number (result) printed to stdout
"""
from typing import Callable

class Calculator:
    def __init__(self):
        self.ops = {
            "addition": lambda a, b: a + b,
            "add": lambda a, b: a + b,
            "+": lambda a, b: a + b,
            "subtraction": lambda a, b: a - b,
            "subtract": lambda a, b: a - b,
            "sub": lambda a, b: a - b,
            "-": lambda a, b: a - b,
            "multiplication": lambda a, b: a * b,
            "multiply": lambda a, b: a * b,
            "mul": lambda a, b: a * b,
            "*": lambda a, b: a * b,
            "division": lambda a, b: a / b,
            "divide": lambda a, b: a / b,
            "div": lambda a, b: a / b,
            "/": lambda a, b: a / b,
        }

    def calculate(self, a: float, b: float, operation: str) -> float:
        key = operation.strip().lower()
        if key not in self.ops:
            raise ValueError("Unsupported operation: " + operation)
        if key in {"division", "divide", "div", "/"} and b == 0:
            raise ZeroDivisionError("Division by zero.")
        return self.ops[key](a, b)


if __name__ == "__main__":
    import sys

    try:
        a_str = sys.stdin.readline().strip()
        b_str = sys.stdin.readline().strip()
        op = sys.stdin.readline().strip()
        a = float(a_str)
        b = float(b_str)

        calc = Calculator()
        result = calc.calculate(a, b, op)
        print(result)
    except Exception as e:
        print(f"Error: {e}")
