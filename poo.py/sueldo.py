class Sueldo: 
    def __init__(self, base, bono): 
        self.base = base
        self.bono = bono 

    def mostrarSueldo(self):
        total = self.base + self.bono
        return "\nBase: "+str(self.base) +\
               "\nBono: "+str(self.bono)+\
               "\nTotal: "+str(self.total)