# Taller Práctico - Semana 3
# Enfoque: Programación Orientada a Objetos (Programa principal)
# Estudiante: Víctor Zahit Sinche Tapia

from mascota import Mascota


def main():
    """Crea objetos de la clase Mascota y ejecuta sus métodos."""
    print("=== Sistema de Gestión de Mascotas (POO) ===\n")

    # Creación de al menos dos objetos a partir de la clase Mascota
    mascota_1 = Mascota("Max", "Perro", 3)
    mascota_2 = Mascota("Luna", "Gato", 2)

    # Uso de métodos en el primer objeto
    mascota_1.mostrar_informacion()
    mascota_1.hacer_sonido()

    print()

    # Uso de métodos en el segundo objeto
    mascota_2.mostrar_informacion()
    mascota_2.hacer_sonido()


if __name__ == "__main__":
    main()
    