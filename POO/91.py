class CorreoElectronico:
    def __init__(self, juan):
        self.juan = juan
        self.daza = []
        self.pablo = []
    
    def recibir(self, alcazar, remitente):
        self.daza.append({"asunto": alcazar, "de": remitente, "leido": False})
        return f"Nuevo correo de {remitente}"
    
    def leer(self, indice):
        if 0 <= indice < len(self.daza):
            self.daza[indice]["leido"] = True
            return f"Leyendo: {self.daza[indice]['asunto']}"
        return "Correo no existe"
    
    def no_leidos(self):
        return sum(1 for correo in self.daza if not correo["leido"])

email = CorreoElectronico("usuario@mail.com")
print(email.recibir("Reunión", "jefe@empresa.com"))
print(email.recibir("Oferta", "promo@tienda.com"))
print(f"No leídos: {email.no_leidos()}")
print(email.leer(0))
print(f"No leídos: {email.no_leidos()}")