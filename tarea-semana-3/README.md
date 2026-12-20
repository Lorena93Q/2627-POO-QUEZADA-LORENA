# Tarea Semana 3: Programación Tradicional vs. Programación Orientada a Objetos en Python

**Estudiante:** Lorena Paola Quezada [Apellido]
**Asignatura:** Programación Orientada a Objetos

## Descripción de los programas

Se desarrolló un pequeño sistema de gestión de mascotas con dos enfoques distintos. Ambos programas resuelven el mismo problema: registrar y mostrar la información básica de una mascota (nombre, especie y edad).

### Programa 1: Programación Tradicional (`programacion_tradicional/tradicional.py`)
Utiliza únicamente variables y funciones, sin clases ni objetos. Solicita los datos por teclado con la función `solicitar_datos()` y los muestra de forma organizada con `mostrar_informacion()`. Los datos viajan de una función a otra como parámetros.

**Ejecución:**
```
cd programacion_tradicional
python tradicional.py
```

### Programa 2: Programación Orientada a Objetos (`programacion_poo/`)
Está separado en dos archivos:
- `mascota.py`: define la clase `Mascota` con los atributos `nombre`, `especie` y `edad`, y los métodos `mostrar_informacion()` y `hacer_sonido()`.
- `main.py`: crea tres objetos de la clase `Mascota` y ejecuta sus métodos.

**Ejecución:**
```
cd programacion_poo
python main.py
```

## Estructura del repositorio

```
programacion_tradicional/
└── tradicional.py
programacion_poo/
├── main.py
└── mascota.py
README.md
```

## Reflexión: diferencias entre Programación Tradicional y POO

En la programación tradicional los datos y las funciones están separados. Para mostrar la información de una mascota hay que pasar el nombre, la especie y la edad como parámetros cada vez que se llama a una función. Si se quisiera manejar varias mascotas, habría que crear muchas variables sueltas o estructuras adicionales, y el código se volvería difícil de mantener.

En la Programación Orientada a Objetos, los datos (atributos) y el comportamiento (métodos) se agrupan dentro de una misma clase. Cada objeto `Mascota` guarda su propia información y sabe mostrarla y hacer su sonido. Esto permite crear varias mascotas fácilmente, reutilizar el código y organizarlo en archivos separados (`mascota.py` y `main.py`). También se aplica la abstracción, porque la clase representa solo las características importantes de una mascota real.

En resumen, el enfoque tradicional es más simple y directo para problemas pequeños, pero la POO ofrece mejor organización, reutilización y facilidad de crecimiento cuando el programa se vuelve más grande.
