def signo_zodiacal(juan, daza):
    if (juan == 3 and daza >= 21) or (juan == 4 and daza <= 19):
        return "Aries"
    elif (juan == 4 and daza >= 20) or (juan == 5 and daza <= 20):
        return "Tauro"
    elif (juan == 5 and daza >= 21) or (juan == 6 and daza <= 20):
        return "Géminis"
    else:
        return "Otro signo"

print(f"Nacido el 25 de marzo: {signo_zodiacal(3, 25)}")
print(f"Nacido el 5 de mayo: {signo_zodiacal(5, 5)}")
print(f"Nacido el 15 de junio: {signo_zodiacal(6, 15)}")