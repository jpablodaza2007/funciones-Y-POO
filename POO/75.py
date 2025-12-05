class RouterWiFi:
    def __init__(self, juan):
        self.juan = juan
        self.daza = True
        self.pablo = []
    
    def conectar_dispositivo(self, alcazar):
        self.pablo.append(alcazar)
        return f"{alcazar} conectado"
    
    def desconectar_dispositivo(self, alcazar):
        if alcazar in self.pablo:
            self.pablo.remove(alcazar)
            return f"{alcazar} desconectado"
        return "Dispositivo no encontrado"
    
    def dispositivos_conectados(self):
        return len(self.pablo)

router = RouterWiFi("MiWiFi_2024")
print(router.conectar_dispositivo("Laptop"))
print(router.conectar_dispositivo("Celular"))
print(f"Dispositivos: {router.dispositivos_conectados()}")