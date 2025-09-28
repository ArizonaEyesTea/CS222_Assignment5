def fahrenheit_to_celsius(f):
    if not isinstance(f, (int, float)):
        raise TypeError("Input must be a numeric value (int or float).")
    
    celsius = (f - 32) * 5.0 / 9.0
    return celsius

def fibonacci(n):
    if not isinstance(n, int):
        raise TypeError("Input 'n' must be an integer.")
    if n < 0:
        raise ValueError("Input 'n' must be a non-negative integer.")

    if n == 0:
        return 0
    if n == 1:
        return 1

    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b

if __name__ == '__main__':
    print(f"100 Fahrenheit = {fahrenheit_to_celsius(100):.2f} Celsius")
    print(f"Fibonacci(8) = {fibonacci(8)}")
    