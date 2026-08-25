class Auto: 
    def __init__(self): #El constructor sin parametros de la clase inicializa los atributos
        self.marca = "Toyota"
        self.modelo = "Yaris"
        self.anio = 2020
        self.color = "Azul" 
        #self se usa para inicicalizar !!! 
    def __str__(self):
        txt = ("\nMarca: "+self.marca+"\nModelo "+self.modelo+"\nAño: "+str(self.anio)+"\nColor: "+self.color) #llamo a los atributos al poner +self.""
        return txt 
a = Auto() 
print(a) 