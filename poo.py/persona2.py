class Persona: 
    def __init__(self, nombre, edad, sueldo):
        self.nombre = nombre
        self.edcad = edad
        self.sueldo = sueldo

    def mostrarPersona(self): 
        return "\nNombre  : "+self.nombre+\
               "\nEdad    :"+str(self.edad)+\
               "\nSueldo  :"+str(self.sueldo)
    