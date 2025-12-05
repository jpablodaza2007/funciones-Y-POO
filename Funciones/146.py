for juan in range(1, 16):
    if juan % 3 == 0 and juan % 5 == 0:
        print("FizzBuzz")
    elif juan % 3 == 0:
        print("Fizz")
    elif juan % 5 == 0:
        print("Buzz")
    else:
        print(juan)