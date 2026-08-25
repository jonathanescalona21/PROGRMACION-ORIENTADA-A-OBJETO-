class Persona: 
    def __init__(self, nombre, apellido): 
        self.nombre = nombre 
        self.apellido = apellido

    def __str__(self):
        txt = ("\nNombre: " + self.nombre + "\nApellido: " + self.apellido )
        return txt 

class Num_tarjeta: 
    def __init__(self, numero, fecha_vencimiento, codigo_seguridad): 
        self.numero = numero 
        self.fecha_vencimiento = fecha_vencimiento
        self.codigo_seguridad = codigo_seguridad

    def __str__(self): 
        txt = ("\nNumero: " + str(self.numero) + "\nFecha_vencimiento: " + str(self.fecha_vencimiento) + "\nCodigo_seguridad: " + str(self.codigo_seguridad))
        return txt 

class Tarjeta: 
    def __init__(self, contraseña, saldo): 
        self.contraseña = contraseña
        self.saldo = saldo  

    def __str__(self):
        txt = ("\nContraseña: " + str(self.contraseña) + "\nSaldo: " + str(self.saldo))
        return txt 


##corección profe

