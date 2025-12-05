def fibonacci(juan):
    if juan <= 0:
        return 0
    elif juan == 1:
        return 1
    else:
        daza = 0
        pablo = 1
        for _ in range(2, juan + 1):
            alcazar = daza + pablo
            daza = pablo
            pablo = alcazar
        return pablo

print(f"Fibonacci(5): {fibonacci(5)}")
print(f"Fibonacci(10): {fibonacci(10)}")