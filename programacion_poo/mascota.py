# Taller Práctico - Semana 3
# Enfoque: Programación Orientada a Objetos (Definición de la clase)
# Estudiante: Víctor Zahit Sinche Tapia


class Mascota:
    """Representa una mascota con sus atributos y comportamientos básicos."""

    def __init__(self, nombre, especie, edad):
        # Atributos de la instancia
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Muestra de forma organizada los datos de la mascota."""
        print("---------------------------------")
        print(f"Nombre:  {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad:    {self.edad} años")
        print("---------------------------------")

    def hacer_sonido(self):
        """Emite un sonido representativo según la especie de la mascota."""
        especie_lower = self.especie.lower()
        if especie_lower == "perro":
            print(f"{self.nombre} dice: ¡Guau, guau!")
        elif especie_lower == "gato":
            print(f"{self.nombre} dice: ¡Miau, miau!")
        else:
            print(f"{self.nombre} hace un sonido característico de {self.especie}.")
            