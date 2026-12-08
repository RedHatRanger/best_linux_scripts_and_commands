#!/bin/python3
def fibonacci_generator(n):
    """Generator for Fibonacci numbers"""
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b

# Use Case with the 9th iteration
n = 9
fib_numbers = list(fibonacci_generator(n))
print(f"First {n} Fibonacci numbers: {fib_numbers}")
