juan = "Python es genial"
daza = 0
for pablo in juan.lower():
    if pablo in "aeiou":
        daza += 1
print(f"Vocales: {daza}")