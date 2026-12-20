"""
Programa 1: Programación Tradicional
Sistema de gestión de mascotas usando solo variables y funciones
(sin clases ni objetos).
"""


def solicitar_datos():
    """Solicita por teclado los datos de la mascota y los devuelve."""
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota: ")

    # Se repite la pregunta hasta que la edad sea un número entero válido
    while True:
        edad_texto = input("Ingrese la edad de la mascota (en años): ")
        if edad_texto.isdigit():
            edad = int(edad_texto)
            break
        print("Edad no válida. Ingrese un número entero.")

    return nombre, especie, edad


def mostrar_informacion(nombre, especie, edad):
    """Muestra de forma organizada la información de la mascota."""
    print("\n===== INFORMACIÓN DE LA MASCOTA =====")
    print(f"Nombre : {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad   : {edad} año(s)")
    print("=====================================")


def main():
    """Función principal: registra y muestra la información."""
    print("--- Registro de mascotas (Programación Tradicional) ---")
    nombre, especie, edad = solicitar_datos()
    mostrar_informacion(nombre, especie, edad)


# Punto de entrada del programa
main()
