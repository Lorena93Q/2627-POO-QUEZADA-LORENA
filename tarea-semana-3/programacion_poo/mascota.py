"""
Archivo mascota.py
Define la clase Mascota, que representa una mascota del mundo real.
Aquí se aplica la abstracción: solo se modelan los datos y
comportamientos importantes (nombre, especie, edad, información y sonido).
"""


class Mascota:
    """Clase que representa a una mascota."""

    def __init__(self, nombre, especie, edad):
        # Atributos de la clase
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Muestra de forma organizada la información de la mascota."""
        print("\n===== INFORMACIÓN DE LA MASCOTA =====")
        print(f"Nombre : {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad   : {self.edad} año(s)")
        print("=====================================")

    def hacer_sonido(self):
        """Muestra el sonido que hace la mascota según su especie."""
        sonidos = {
            "perro": "Guau guau",
            "gato": "Miau miau",
            "ave": "Pío pío",
            "conejo": "...(el conejo mueve la nariz en silencio)",
        }
        sonido = sonidos.get(self.especie.lower(), "Hace un sonido desconocido")
        print(f"{self.nombre} dice: {sonido}")
