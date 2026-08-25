class Persona: 
    def __init__(self, nombre, apellido, edad): 
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad

    def mostrarPersona(self):
        return "\nNombre: " + self.nombre + "\nApellido: " + self.apellido + "\nEdad: " + str(self.edad) + "años"

p = Persona("Gabriela", "Avila", 22) 
print(p.mostrarPersona())

        