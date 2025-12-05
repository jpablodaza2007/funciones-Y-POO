def calcular_precio(juan, daza=1, pablo=0, alcazar=0.21):
    precio_base = juan * daza
    precio_con_descuento = precio_base * (1 - pablo)
    precio_final = precio_con_descuento * (1 + alcazar)
    return precio_final

precio1 = calcular_precio(100)
precio2 = calcular_precio(100, 2)
precio3 = calcular_precio(100, pablo=0.1)
precio4 = calcular_precio(juan=100, alcazar=0.10)