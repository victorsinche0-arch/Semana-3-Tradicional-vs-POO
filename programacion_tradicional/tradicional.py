# Taller Práctico - Semana 3
# Enfoque: Programación Tradicional
# Estudiante: Víctor Zahit Sinche Tapia


def registrar_mascota():
    """Solicita los datos básicos de una mascota por teclado y los retorna."""
    print("=== Registro de Mascota (Programación Tradicional) ===")
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie (ej. Perro, Gato): ")
    edad = int(input("Ingrese la edad en años: "))
    return nombre, especie, edad


def mostrar_informacion(nombre, especie, edad):
    """Muestra en pantalla la información registrada de la mascota."""
    print("\n--- Información de la Mascota ---")
    print(f"Nombre:  {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad:    {edad} años")
    print("---------------------------------")


def main():
    """Función principal que coordina el flujo del programa."""
    nombre, especie, edad = registrar_mascota()
    mostrar_informacion(nombre, especie, edad)


if __name__ == "__main__":
    main()
    