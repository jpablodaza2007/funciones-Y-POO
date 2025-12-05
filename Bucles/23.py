def crear_contador():
    juan = 0
    
    def incrementar():
        nonlocal juan
        juan += 1
        return juan
    
    return incrementar

daza = crear_contador()
alcazar = crear_contador()

print("Contador 1:", daza())
print("Contador 1:", daza())
print("Contador 1:", daza())
print("Contador 2:", alcazar())   
print("Contador 2:", alcazar())   