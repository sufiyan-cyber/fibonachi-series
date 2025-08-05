def fibonacci(n):
    fib_series = []
    a, b = 0, 1
    for _ in range(n):
        fib_series.append(a)
        a, b = b, a + b
    return fib_series

# Example: Get first 10 Fibonacci numbers
num_terms = 10
print("Fibonacci Series:", fibonacci(num_terms))
