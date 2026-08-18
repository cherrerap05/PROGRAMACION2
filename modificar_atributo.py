"""modificando atributo de clase"""

class Estudiante:
    institucion="Universidad CES"

    def __init__(self, nombre, edad, programa):
        self.nombre = nombre
        self.edad = edad
        self.programa = programa

    def estudiar(self):
        print(f"{self.nombre} está estudiando {self.programa} y estudia en {self.institucion}")

e1= Estudiante("Emmanuel", 21, "Ing. Biomédica")
e1.estudiar()
e1.institucion="Universidad ITM"
e1.estudiar()

