def es_numero(juan):
    return juan.isdigit()

print(f"'123' es número: {es_numero('123')}")
print(f"'abc' es número: {es_numero('abc')}")
print(f"'12a' es número: {es_numero('12a')}")