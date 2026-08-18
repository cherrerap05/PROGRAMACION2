# class ---> define una clase, molde
# estudiante ---> es el nombre del molde
# self ----> objeto que se está creando
# __init__ ----> actúa como constructor de una clase. se ejecuta automáticamente e inializa
# los atributos del objeto

# atributos: nombre, edad, programa académico caracteristica del objeto
# métodos (qué puede hacer): estudiar(), presentar_examen(), entregar_proyecto()

class Estudiante:
    def __init__(self, nombre, edad, programa):
        self.nombre = nombre
        self.edad = edad
        self.programa = programa

    def estudiar(self):
        print(f"{self.nombre} está estudiando")
    
# objetos y métodos
# objetos: se crean llamando la clase como una función ----> objeto=clase()
# método: se llama referenciando el objeto seguido de la función que deseo ejecutar

class Estudiante:
    def __init__(self, nombre, edad, programa):
        self.nombre = nombre
        self.edad = edad
        self.programa = programa

    def estudiar(self):
        print(f"{self.nombre} está estudiando")
    
#crear objetos
e1 = Estudiante("Juan", 20, "Ingeniería")
e2 = Estudiante("Ana", 22, "Sistemas")

e1.estudiar()  # Juan está estudiando
e2.estudiar()  # Ana está estudiando

# Atributos

# 2 tipos de atributos:
# 1. Atributos de instancia: son propios de cada objeto, son particulares para cada instancia (objeto)
# 2. Atributos de clase: son compartidos por todos los objetos de la clase (e1, e2, e3...)

# Tipos de métodos

# métodos de instancia: acciones que realiza cada objeto
# - acceder y modificar atributos del objeto
# - acceden a otros métodos
# - modifican el estado del objeto

# métodos de clase: trabaja con la clase, no con un objeto individual
# - acceder o modificar los atributos de clase
# - crear objetos de forma controlada
# - representa comportamientos "globales"
# - no pueden acceder a los atributos de clase

# métodos estáticos: es una función común colocada dentro de una clase
# - pertenece a la clase (por organización)
# - no reciben self
# - no recibe cls
# - no necesita datos del objeto ni de la clase
# - no puede modificar el estado de una instancia
# - no modifica los atributos de clase

"""Crear una clase"""

class Estudiante:
    institucion="Universidad CES"
    total_estudiantes=0 #cuenta los objetos creados

    def __init__(self, nombre, edad, programa):
        self.nombre = nombre
        self.edad = edad
        self.programa = programa
        Estudiante.total_estudiantes += 1 #incrementa el contador de objetos creados

    def estudiar(self):
        print(f"{self.nombre} está estudiando {self.programa}")

#crear objetos o instancias
e1 = Estudiante("Sofía", 20, "Ingeniería")
e2 = Estudiante("Alex", 37, "Ing. electrónica")

e1.estudiar()
e2.estudiar()

#acceder a uno de los atributos
print(e1.edad)
print(e2.nombre)

class Estudiante:
    institucion="Universidad CES"
    total_estudiantes=0 #cuenta los objetos creados

    def __init__(self, nombre, edad, programa):
        self.nombre = nombre
        self.edad = edad
        self.programa = programa

    def estudiar(self):
        print(f"{self.nombre} está estudiando {self.programa}")

#Modificar un atributo del objeto
def cambio_carrera(self):
    self.programa = "Medicina"
    print(f"Ahora{self.nombre} estudia {self.programa}")
e1 = Estudiante("Johana", 24, "Ing. Biomédica")
print(e1.programa)  
e1.cambio_carrera()
print(e1.programa)

