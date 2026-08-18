class Estudiante:
    institucion="Universidad CES"

    def __init__(self, nombre, edad, programa):
        self.nombre = nombre
        self.edad = edad
        self.programa = programa

    def estudiar(self):
        print(f"{self.nombre} está estudiando {self.programa}")

def cambio_carrera(self):
    self.programa = "Medicina"
    print(f"Ahora{self.nombre} estudia {self.programa}")

    e1= Estudiante("Johana", 24, "Ing. Biomédica")
    e1.estudiar()
    e1.cambio_carrera()

    