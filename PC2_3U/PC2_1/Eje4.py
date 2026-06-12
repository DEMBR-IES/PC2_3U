#Poo4_DEMBR

class Fabrica():
    def init (self, llantas, color, precio):
        self._llantas =llantas
        self._color = color
        self._precio = precio

class Moto (Fabrica):
    def cantidad(self):
        print('La cantidad de llantas: {}\nEl color es: {}\nEl precio es: {}'.format(
            self._llantas, self._color, self._precio))

class Carro (Fabrica):
    def cantidad(self):
        print('La cantidad de llantas: {}\nEl color es: {}\nEl precio es: {}'.format(
        self. llantas, self._color, self._precio))

print('OBJETO = moto')
moto  = Moto(2, "Gris", "Q.200")
moto.cantidad()
print('OBJETO = carro')
carro = Carro(4, "Negro", "Q:600")
carro.cantidad()