"""
Tarea Semana 2 - Programación Orientada a Objetos
Universidad Estatal Amazónica (UEA)
Estudiante: Lorena Paola Quezada [Apellido]

Programa que representa un objeto del mundo real (un estudiante)
mediante el uso de una clase en Python.
"""


class Estudiante:
    """Representa a un estudiante universitario."""

    def __init__(self, nombre, carrera, nivel, promedio):
        # Atributos de la clase
        self.nombre = nombre
        self.carrera = carrera
        self.nivel = nivel
        self.promedio = promedio

    def presentarse(self):
        """Muestra en pantalla la información del estudiante."""
        print(f"Hola, mi nombre es {self.nombre}.")
        print(f"Estudio {self.carrera} y estoy en el nivel {self.nivel}.")
        print(f"Mi promedio actual es {self.promedio}.")

    def actualizar_promedio(self, nuevo_promedio):
        """Actualiza el promedio del estudiante."""
        self.promedio = nuevo_promedio
        print(f"El promedio de {self.nombre} fue actualizado a {self.promedio}.")

    def esta_aprobando(self):
        """Indica si el estudiante aprueba (promedio mínimo de 7)."""
        if self.promedio >= 7:
            return f"{self.nombre} está aprobando."
        return f"{self.nombre} necesita mejorar su promedio."


# Programa principal: creación y uso de objetos
if __name__ == "__main__":
    # Objeto 1
    estudiante1 = Estudiante("Lorena Quezada", "Tecnologías de la Información", 1, 8.5)

    # Objeto 2
    estudiante2 = Estudiante("Carlos Mora", "Tecnologías de la Información", 1, 6.5)

    print("--- Estudiante 1 ---")
    estudiante1.presentarse()
    print(estudiante1.esta_aprobando())

    print("\n--- Estudiante 2 ---")
    estudiante2.presentarse()
    print(estudiante2.esta_aprobando())

    print("\n--- Actualizando promedio del estudiante 2 ---")
    estudiante2.actualizar_promedio(7.8)
    print(estudiante2.esta_aprobando())
