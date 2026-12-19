"""
Semana 2 - Programación Orientada a Objetos
Tema: Clases y objetos
Programa que representa estudiantes mediante una clase.
"""

class Estudiante:
    """Representa a un estudiante con sus datos académicos básicos."""

    def __init__(self, nombre, carrera, semestre, promedio):
        self.nombre = nombre
        self.carrera = carrera
        self.semestre = semestre
        self.promedio = promedio

    def mostrar_informacion(self):
        """Muestra los datos del estudiante."""
        print(f"Nombre: {self.nombre}")
        print(f"Carrera: {self.carrera}")
        print(f"Semestre: {self.semestre}")
        print(f"Promedio: {self.promedio}")

    def actualizar_promedio(self, nuevo_promedio):
        """Actualiza el promedio si está entre 0 y 10."""
        if 0 <= nuevo_promedio <= 10:
            self.promedio = nuevo_promedio
            print(f"Nuevo promedio de {self.nombre}: {self.promedio}")
        else:
            print("El promedio debe estar entre 0 y 10.")


# Creación de dos objetos de la clase Estudiante
estudiante1 = Estudiante("Andrea", "Tecnologías de la Información", 6, 8.5)
estudiante2 = Estudiante("Carlos", "Administración", 4, 9.0)

# Uso de los métodos con ambos objetos
print("--- Estudiante 1 ---")
estudiante1.mostrar_informacion()
estudiante1.actualizar_promedio(9.2)

print("\n--- Estudiante 2 ---")
estudiante2.mostrar_informacion()
estudiante2.actualizar_promedio(9.5)
