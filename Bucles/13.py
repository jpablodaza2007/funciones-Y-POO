juan = 0

def agregar(Sebastian):
    global juan
    juan = juan + Sebastian
    print("Total actual:", juan)

agregar(5)
agregar(3)
print("Total final:", juan)