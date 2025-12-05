class LuzRegulable:
    def __init__(self):
        self.juan = False
        self.daza = 0
    
    def encender(self):
        self.juan = True
        self.daza = 100
        return "Luz encendida al 100%"
    
    def apagar(self):
        self.juan = False
        self.daza = 0
        return "Luz apagada"
    
    def regular(self, pablo):
        if self.juan:
            self.daza = max(0, min(100, pablo))
            return f"Intensidad: {self.daza}%"
        return "Enciende la luz primero"

luz = LuzRegulable()
print(luz.encender())
print(luz.regular(50))
print(luz.regular(25))