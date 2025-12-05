juan = [1, 2, 3, 4, 5, 6]
for daza in range(0, len(juan), 2):
    if daza + 1 < len(juan):
        alcazar = juan[daza] + juan[daza + 1]
        print(f"{juan[daza]} + {juan[daza + 1]} = {alcazar}")