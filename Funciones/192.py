juan = "Python es genial"
pablo = 0
for alcazar in juan.lower():
    if alcazar.isalpha() and alcazar not in "aeiou":
        pablo += 1
print(f"Consonantes: {pablo}")