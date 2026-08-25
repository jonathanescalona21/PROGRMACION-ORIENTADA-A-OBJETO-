class Auto: 
    def __init__(self,marca,modelo,anio,color): #Constructor CON parametros
        self.marca = marca #marca queda guardado dentro de SELF.MARCA para después poder mostrarmelo 
        self.modelo = modelo 
        self.anio = anio 
        self.color = color
    
    def __str__(self): #Mostrar parametros
        txt = ("\nMarca: "+self.marca+"\nModelo: "+self.modelo+"\nAño: "+str(self.anio)+"\nColor: "+self.color)
        return txt
#clase principal MAIN
a = Auto ("Kia", "Rio5", 2021, "Rojo")
print(a)

a = Auto ("Ford", "Mustang", 2015, "Amarillo")      
print(a)