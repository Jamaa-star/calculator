# calculator.py
def add(a, b): return a + b
def subtract(a, b): return a - b
def multiply(a, b): return a * b
def divide(a, b): return a / b if b != 0 else "Error"
def power(a, b): return a ** b
def modulus(a, b): return a % b
def square_root(a): return a ** 0.5
def is_even(n): return n % 2 == 0
def is_odd(n): return n % 2 != 0
def max_of_two(a, b): return a if a > b else b
def min_of_two(a, b): return a if a < b else b
def absolute(n): return abs(n)
def factorial(n): return 1 if n == 0 else n * factorial(n-1)
