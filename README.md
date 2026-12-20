# Taller Práctico - Semana 3: Programación Tradicional vs. POO en Python

**Estudiante:** Víctor Zahit Sinche Tapia  
**Asignatura:** Programación Orientada a Objetos  

## Descripción de los programas

Este repositorio contiene dos soluciones en Python para un sistema básico de gestión de mascotas (nombre, especie y edad), desarrolladas bajo dos paradigmas distintos:

1. **Programación Tradicional (`programacion_tradicional/tradicional.py`):**  
   Resuelve el problema utilizando variables y funciones (`registrar_mascota`, `mostrar_informacion` y `main`). Solicita los datos de la mascota por teclado y los imprime de manera organizada, sin emplear clases ni objetos.

2. **Programación Orientada a Objetos (`programacion_poo/`):**  
   Separa el programa en dos módulos:
   - `mascota.py`: define la clase `Mascota` con los atributos `nombre`, `especie` y `edad`, además de los métodos `mostrar_informacion()` y `hacer_sonido()`.
   - `main.py`: importa la clase `Mascota`, crea dos objetos diferentes (`mascota_1` y `mascota_2`) y ejecuta sus métodos.

## Reflexión: diferencias entre Programación Tradicional y POO

Al desarrollar ambos programas para el mismo problema, se observa que la **Programación Tradicional** resulta directa y sencilla para tareas pequeñas, ya que organiza el código en una secuencia de funciones que reciben y devuelven variables sueltas. Sin embargo, si el sistema creciera (por ejemplo, manejando decenas de mascotas o más acciones), pasar variables de una función a otra se volvería más difícil de mantener.

En cambio, la **Programación Orientada a Objetos (POO)** agrupa los datos y el comportamiento dentro de una misma estructura (la clase `Mascota`). Esto permite aplicar la abstracción, reutilizar el código fácilmente para crear múltiples objetos independientes (`Max` y `Luna`) y mantener el proyecto mucho más ordenado al separar la lógica de la clase (`mascota.py`) del archivo principal (`main.py`).
