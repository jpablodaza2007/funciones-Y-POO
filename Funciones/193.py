juan = "python"
pablo = ""
for alcazar, pablo in enumerate(juan):
    if alcazar % 2 == 0:
        pablo += pablo.upper()
    else:
        pablo += pablo.lower()
print(pablo)