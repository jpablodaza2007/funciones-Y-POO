class Semaforo:
    def __init__(self):
        self.juan = "rojo"
    
    def cambiar(self):
        if self.juan == "rojo":
            self.juan = "amarillo"
        elif self.juan == "amarillo":
            self.juan = "verde"
        else:
            self.juan = "rojo"
        return f"Luz: {self.juan}"
    
    def estado_actual(self):
        return self.juan

semaforo = Semaforo()
print(f"Estado: {semaforo.estado_actual()}")
print(semaforo.cambiar())
print(semaforo.cambiar())
print(semaforo.cambiar())
print(semaforo.cambiar())