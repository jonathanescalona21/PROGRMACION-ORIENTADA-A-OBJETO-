class Auto: 
    def __init__(self, marca, modelo, anio, color):
        self.marca = marca
        self.modelo = modelo
        self.anio = anio
        self.color = color 

    def __str__(self):
        txt = ("\nMarca: " + self.marca + "\nModelo: " + self.modelo + "\nAño: " + str(self.anio)  + "\nColor: " + self.color)
        return txt 

a = Auto("Toyota", "Yaris", 2020, "Rojo")
print (a)

c = Auto("Ferrari", "No sé", 2023, "Negro")
print(c)



#Ejemplo clase 

class Auto: 
    def __init__(self, marca, modelo, anio, color): 
        self.marca = marca
        self.modelo = modelo
        self.anio = anio 
        self.color = color

    def __str__(self): 
        txt = ("\nMarca: " + self.marca + "\nModelo: " + self.modelo + "\Año: " + str(self.anio) + "\nColor: " + self.color)
        return txt

b = Auto("Miata", "No sé", 2010, "Rosa")
print(b)

