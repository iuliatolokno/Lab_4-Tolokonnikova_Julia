def fib_iterative(n):
    if n < 0:
        raise ValueError("число не может быть меньше 0")
    a = 0
    b = 1
    for i in range(n):
        a, b = b, a + b
    return a

def fib_recursive(n):
    if n < 0:
        raise ValueError("число не может быть меньше 0")
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fib_recursive(n - 1) + fib_recursive(n - 2)
