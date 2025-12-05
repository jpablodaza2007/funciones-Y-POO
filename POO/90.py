class ChatSimple:
    def __init__(self, juan):
        self.juan = juan
        self.daza = []
    
    def enviar_mensaje(self, pablo, alcazar):
        self.daza.append(f"{pablo}: {alcazar}")
        return "Mensaje enviado"
    
    def ver_mensajes(self):
        if not self.daza:
            return "No hay mensajes"
        return "\\n".join(self.daza)
    
    def limpiar_chat(self):
        self.daza = []
        return "Chat limpiado"

chat = ChatSimple("Sala POO")
print(chat.enviar_mensaje("Juan", "Hola!"))
print(chat.enviar_mensaje("María", "¿Cómo estás?"))
print(chat.ver_mensajes())