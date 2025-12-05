juan = [23, 45, 12, 67, 8, 90, 34]
daza = juan[0]
pablo = juan[0]
for alcazar in juan:
    if alcazar > daza:
        daza = alcazar
    if alcazar < pablo:
        pablo = alcazar
print(f"Máximo: {daza}, Mínimo: {pablo}")