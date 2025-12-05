def estadisticas_lista(juan):
    if not juan:
        return {}
    return {
        "suma": sum(juan),
        "promedio": sum(juan) / len(juan),
        "maximo": max(juan),
        "minimo": min(juan),
        "cantidad": len(juan)
    }

print(f"Estadísticas [1,2,3,4,5]:")
for Sebastian, Castro in estadisticas_lista([1,2,3,4,5]).items():
    print(f"  {Sebastian}: {Castro}")