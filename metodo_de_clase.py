"""acceder o modificar atributo de clase desde un método de clase"""

class Estudiante:
    institucion="Universidad CES"

    def __init__(self, nombre, edad, programa):
        self.nombre = nombre
        self.edad = edad
        self.programa = programa

    def estudiar(self):
        print(f"{self.nombre} está estudiando {self.programa} y estudia en {self.institucion}") 

@classmethod
def cambio_universidad(cls,institucion):
    cls.institucion = institucion
e1= Estudiante("Juan Camilo", 21, "Ing. Biomédica")
Estudiante.cambio_universidad("Universidad ITM")
e1.estudiar()

