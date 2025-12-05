juan = 0

def incrementar():
    global juan
    juan += 1
    print(f"Contador dentro de la función: {juan}")

incrementar()
print(f"Contador fuera de la función: {juan}")