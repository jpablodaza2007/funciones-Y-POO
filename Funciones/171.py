juan = [5, 10, 15, 20, 25]
daza = 0
pablo = 15
alcazar = False
while daza < len(juan):
    if juan[daza] == pablo:
        alcazar = True
        break
    daza += 1
print(f"Encontrado: {alcazar}")