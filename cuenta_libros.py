class Libro:
    """Clase que representa un libro del mundo real."""

    def __init__(self, titulo, autor, anio_publicacion):
        # Atributos
        self.titulo = titulo
        self.autor = autor
        self.anio_publicacion = anio_publicacion

    # Método 1
    def mostrar_info(self):
        print(f"📖 '{self.titulo}'")
        print(f"Autor: {self.autor}")
        print(f"Año de publicación: {self.anio_publicacion}")

    # Método 2
    def calcular_antiguedad(self, anio_actual):
        antiguedad = anio_actual - self.anio_publicacion
        print(f"El libro tiene {antiguedad} años de antigüedad.")

    # Método 3
    def es_clasico(self):
        if self.anio_publicacion < 2000:
            print("Este libro es considerado un clásico.")
        else:
            print("Este libro es una publicación moderna.")


# Programa principal
if __name__ == "__main__":

    # Objeto 1
    libro1 = Libro(
        "Cien años de soledad",
        "Gabriel García Márquez",
        1967
    )

    # Objeto 2
    libro2 = Libro(
        "1984",
        "George Orwell",
        1949
    )

    print("===== LIBRO 1 =====")
    libro1.mostrar_info()
    libro1.calcular_antiguedad(2026)
    libro1.es_clasico()

    print("\n=========================\n")

    print("===== LIBRO 2 =====")
    libro2.mostrar_info()
    libro2.calcular_antiguedad(2026)
    libro2.es_clasico()