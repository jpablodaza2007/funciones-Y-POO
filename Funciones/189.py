for juan in range(2, 21):
    pablo = True
    for alcazar in range(2, juan):
        if juan % alcazar == 0:
            pablo = False
            break
    if pablo:
        print(juan)