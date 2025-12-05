juan = [
    {"nombre": "Ana", "nota": 85},
    {"nombre": "Carlos", "nota": 92},
    {"nombre": "Berta", "nota": 78}
]

daza = sorted(juan, key=lambda pablo: pablo["nota"], reverse=True)
print(daza)