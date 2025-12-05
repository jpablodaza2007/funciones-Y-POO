juan = [[1, 2], [3, 4]]
pablo = 0
for alcazar in range(len(juan)):
    pablo += juan[alcazar][alcazar]
print(f"Suma diagonal: {pablo}")