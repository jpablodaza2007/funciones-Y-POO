def par_impar_lista(juan):
    daza = sum(1 for alcazar in juan if alcazar % 2 == 0)
    pablo = len(juan) - daza
    return {"pares": daza, "impares": pablo}

print(f"En [1,2,3,4,5,6]: {par_impar_lista([1,2,3,4,5,6])}")
print(f"En [10,15,20,25]: {par_impar_lista([10,15,20,25])}")