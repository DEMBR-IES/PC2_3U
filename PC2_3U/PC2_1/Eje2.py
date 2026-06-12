#Poo_DEMBR

class Persona():
    def __init__(self, n, e):
        self.nombre = n
        self.edad = e

    def cumpleanios(self):
        self.edad += 1

p = Persona(input("Ingrese su nombre: "), int(input("Ingrese su edad: ")))

p.cumpleanios()
p.cumpleanios()

print(f'{p.nombre} cumple {p.edad} anios')