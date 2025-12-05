def primer_elemento(juan):
    if len(juan) > 0:
        return juan[0]
    return None

print(f"Primer elemento de [1,2,3]: {primer_elemento([1,2,3])}")
print(f"Primer elemento de ['a','b']: {primer_elemento(['a','b'])}")