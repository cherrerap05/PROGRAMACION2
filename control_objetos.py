"""control en la creación de objetos"""


class Estudiante:
    def __init__(self, nombre, edad, programa):
        self.nombre = nombre
        self.edad = edad
        self.programa = programa

    def estudiar(self):
        print(f"{self.nombre} está estudiando {self.programa} y estudia en {self.institucion}")

@classmethod
def crear(cls,nombre,edad,programa):
    if edad <18:
        print("Edad es inválida")
        return None
    else:
        print("Creado existosamente")
        return cls(nombre, edad, programa)
e1=Estudiante.crear("Fernan",20,"Ing. Biomédica")
e1.estudiar() #-------> sale error porque hay datos vacíos
