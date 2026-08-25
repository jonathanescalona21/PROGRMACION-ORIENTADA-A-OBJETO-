class Tarjeta: 
    def __init__(self, nombre, cupoTotal, saldo): 
        self.nombre = nombre
        self.cupoTotal = cupoTotal 
        self.saldo = saldo

    def mostrarTarjeta(self):
        return "\nNombre    :    " + self.nombre +\
               "\nCupo total:    " + str(self.cupoTotal)+\
               "\nSaldo     :    " +str(self.saldo)

    def realizarCompra(self, monto):

        if self.saldo >= monto: 
            print("\nCompra realizada con exito")
            self.saldo -= monto
        else: 
            print("\nCompra supera el límite permitido")


    
    def aumentarCupo(self, monto):
        if monto <= 0:
            print("\nMonto debe ser mayor a cero")
        else: 
            self.cupoTotal += monto
            self.saldo += monto
                       

t = Tarjeta("Gabriela Avila", 500000, 300000)
print 
print(t.mostrarTarjeta())
t.realizarCompra(200000)
print(t.mostrarTarjeta())
t.aumentarCupo(200000)
print(t.mostrarTarjeta())


    