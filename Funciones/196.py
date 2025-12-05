juan = [10, 15, 12, 20, 18]
pablo = []
for alcazar in range(1, len(juan)):
    pablo.append(juan[alcazar] - juan[alcazar - 1])
print(pablo)