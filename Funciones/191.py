juan = "anilina"
pablo = ""
for alcazar in range(len(juan) - 1, -1, -1):
    pablo += juan[alcazar]
daza = juan == pablo
print(f"¿Es palíndromo?: {daza}")