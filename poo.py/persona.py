#ejercicio 1 
class Persona: 
    def __init__(self):
        self.nombre = "Sin nombre"
        self.edad = 0

    def __str__(self):
        txt = ("\nNombre: " + self.nombre + "\nEdad: " + str(self.edad))
        return txt
        

p = Persona ()
print(p)

#ejercicio 2

class Persona: 
    def __init__(self, nombre, edad):
        self.nombre = nombre 
        self.edad = edad

    def __str__(self):
        txt = ("\nNombre: " + self.nombre + "\nEdad: " + str(self.edad))
        return txt 


p1 = Persona("Gabriela", 22)
p2 = Persona("Victoria", 21)

p1.mostrar_datos()
p2.mostrar_datos()

#ejercicio 3

class Automovil: 
    def __init__(self, marca, modelo, anio):
        self.marca = marca
        self.modelo = modelo
        self.anio = anio
    def __str__(self): 
        txt = ("\nMarca: " + self.marca + "\nModelo: " + self.modelo + "\nAño: " + str(self.anio))
        return txt 

a1 = Automovil("Kia", "Rio5", 2020)
a2 = Automovil("Ford", "Mustang", 2014)

print(a1)
print(a2)


#ejercicio 4 

class Libro: 
    def __init__(self):
        self.titulo = "Sin titulo"
        self.autor = "Autor desconocido"

    def __str__(self): 
        txt = ("\nTitulo: " + self.titulo + "\nAutor: " + self.autor)
        return txt 
1 = Libro() 
print(1)


#ejercicio 5 

class Producto: 
    def __init__(self, nombre, precio):
        self.nombre = nombre 
        self.precio = precio 

    def __str__(self): 
        txt = ("\nNombre: " + self.nombre + "\nPrecio: $" + str(self.precio))
        return txt 

p1 = Producto("Notebook", 650000)
p2 = Producto("Mouse", 15000)
p3 = Producto("Teclado", 25000)

print(p1)
print(p2)
print(p3)


#ejercicio 6

class Estudiante: 
    def __init__(self): 
        self.nombre = "Sin nombre"
        self.curso = "Sin curso"

    def __str__(self):
        txt = ("\nNombre: " + self.nombre + "\nCurso: " + self.curso)
        return txt 

e = Estudiante() 
print(e)


#ejercicio 7 

class CuentaBancaria: 
    def __init__(self, titular, saldo): 
        self.titular = titular 
        self.saldo = saldo 

    def depositar(self, cantidad): 
        self.saldo = self.saldo + cantidad 

    def __str__(self): 
        txt = ("\nTitular: " + self.titular + "\nSaldo: $" + str(self.saldo))
        return txt  

c1 = CuentaBancaria("Gabriela Avila", 100000)
print("Saldo inicial:")
print(c1)

c1.depositar(50000)
print("\nDespués del depósito:")
print(c1)

#ejercicio 8

class Rectangulo: 
    def __init__(self, largo, ancho): 
        self.largo = largo
        self.ancho = ancho 

    def calcular_area(self): 
        return self.largo * self.ancho 

r1 = Rectangulo(10,5)

print("Largo: ", r1.largo)
print("Ancho: ", r1.ancho)
print("Área: ", r1.calcular_area())

#ejercicio 9 

class Celular: 
    def __init__(self, marca, modelo, precio): 
        self.marca = marca
        self.modelo = modelo
        self.precio = precio 

    def __str__(self):
        txt = ("\nMarca: " + self.marca + "\nModelo: " + self.modelo + "\nPrecio: $ " + str(self.precio))
        return txt

c1 = Celular("Samsung", "Galaxy S20", 900000)
c2 = Celular("Apple", "Iphone 15", 1099999)

print(c1)
print(c2)

#ejercicio 10

class Mascota: 
    def __init__(self):
        self.nombre = "Sin nombre"
        self.tipo = "Desconocido"

    def __str__(self):
        txt = ("\nNombre: " + self.nombre + "\nTipo: " + self.tipo)
        return txt

m = Mascota()
print(m)
