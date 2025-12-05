class BibliotecaSimple:
    def __init__(self):
        self.juan = []
    
    def agregar_libro(self, daza):
        self.juan.append({"titulo": daza, "prestado": False})
        return f"'{daza}' agregado"
    
    def prestar(self, daza):
        for libro in self.juan:
            if libro["titulo"] == daza and not libro["prestado"]:
                libro["prestado"] = True
                return f"'{daza}' prestado"
        return "Libro no disponible"
    
    def devolver(self, daza):
        for libro in self.juan:
            if libro["titulo"] == daza and libro["prestado"]:
                libro["prestado"] = False
                return f"'{daza}' devuelto"
        return "Libro no encontrado"

biblio = BibliotecaSimple()
print(biblio.agregar_libro("Python Básico"))
print(biblio.prestar("Python Básico"))
print(biblio.devolver("Python Básico"))