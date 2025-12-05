def nota_letra(juan):
    if juan >= 90:
        return "A"
    elif juan >= 80:
        return "B"
    elif juan >= 70:
        return "C"
    elif juan >= 60:
        return "D"
    return "F"

print(f"Nota 95: {nota_letra(95)}")
print(f"Nota 75: {nota_letra(75)}")
print(f"Nota 50: {nota_letra(50)}")