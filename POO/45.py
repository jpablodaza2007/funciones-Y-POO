class Contacto:
    def __init__(self, juan, daza, pablo=""):
        self.juan = juan
        self.daza = daza
        self.pablo = pablo
    
    def mostrar_info(self):
        info = f"Nombre: {self.juan}\\nTeléfono: {self.daza}"
        if self.pablo:
            info += f"\\nEmail: {self.pablo}"
        return info
    
    def actualizar_telefono(self, alcazar):
        self.daza = alcazar
        return "Teléfono actualizado"
    
    def agregar_email(self, alcazar):
        self.pablo = alcazar
        return "Email agregado"

contacto = Contacto("María López", "3001234567")
print(contacto.mostrar_info())
print(contacto.agregar_email("maria@email.com"))
print(contacto.mostrar_info())