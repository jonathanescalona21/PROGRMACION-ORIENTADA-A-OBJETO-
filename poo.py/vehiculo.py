class Vehiculo:
    def __init__(self, color, ruedas):
        self.color = color
        self.ruedas = ruedas
       
    def __str__(self):
        return "\nColor  :"+self.color+\
               "\nRuedas :"+str(self.ruedas)
               
class Auto(Vehiculo):
    def __init__(self,color,ruedas,velocidad):
        super().__init__(color,ruedas)
        self.velocidad = velocidad
       
    def __str__(self):
        return super().__str__()+"\nVelocidad :"+str(self.velocidad)

class Moto(Vehiculo):
    def __init__(self,color,ruedas,velocidad):
        super().__init__(color,ruedas)
        self.velocidad = velocidad
       
    def __str__(self):
            return super().__str__()+"\nVelocidad :"+str(self.velocidad)    

v = Vehiculo("Azul",4)
print(v)

a = Auto("Rojo",4,200)
print(a)

m = Moto("amarillo",6,250)
print(m)