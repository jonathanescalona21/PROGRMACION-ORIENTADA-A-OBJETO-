from sueldo import Sueldo
from persona import Persona

s = Sueldo(900000, 60000)
p = Persona("Gabriela Avila", 22, s)
print(p.mostrarPersona())