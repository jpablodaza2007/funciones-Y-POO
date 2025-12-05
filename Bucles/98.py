def mcm(juab, daza):
    def mcd_interno(a, b):
        while b:
            a, b = b, a % b
        return a
    return abs(juab * daza) // mcd_interno(juab, daza)

print(f"MCM de 4 y 6: {mcm(4, 6)}")
print(f"MCM de 12 y 15: {mcm(12, 15)}")