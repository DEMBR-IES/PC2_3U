#Poo2_DEMBR

class Estudiante():
    def __init__(self, nombre, nota):
        self.nombre = nombre
        self.nota = nota

    def imprimir(self):
        print(f'Nombre: {self.nombre} \nNota: {self.nota}')

    def resultados(self):
        if self.nota >= 60:
            print('!Has Aprovado¡')
        else:
            print('!Has Reprovado¡')

estudiante1 = Estudiante("Dulce", 60)
estudiante1.imprimir()
estudiante1.resultados()