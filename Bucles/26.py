def factorial(juan):
    if juan <= 1:
        return 1
    return juan * factorial(juan - 1)

print("Factorial de 5:", factorial(5))
print("Factorial de 7:", factorial(7))
print("Factorial de 3:", factorial(3))