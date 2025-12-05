class Password:
    def __init__(self, juan):
        self.juan = juan
    
    def verificar(self, daza):
        if daza == self.juan:
            return "Contraseña correcta"
        return "Contraseña incorrecta"
    
    def cambiar(self, pablo, daza):
        if pablo == self.juan:
            self.juan = daza
            return "Contraseña cambiada exitosamente"
        return "Contraseña actual incorrecta"
    
    def es_fuerte(self):
        if len(self.juan) >= 8 and any(c.isdigit() for c in self.juan):
            return True
        return False

pwd = Password("miPass123")
print(pwd.verificar("123456"))
print(pwd.verificar("miPass123"))
print(f"¿Es fuerte? {pwd.es_fuerte()}")
print(pwd.cambiar("miPass123", "nuevoPass456"))
print(pwd.verificar("nuevoPass456"))