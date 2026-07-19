"""
Fase 5 - Evaluación Final POA
Curso: Fundamentos de Programación (213022)
Problema 4: Videoteca digital - Conteo de títulos populares y recientes
Autor: Carlos Eduardo Carmona Henao
"""


def contar_populares_recientes(matriz, calificacion_min, anio_min):
    """
    Módulo que cuenta cuántos títulos cumplen simultáneamente:
      - Calificación >= calificacion_min
      - Año de lanzamiento >= anio_min

    Parámetros:
        matriz (list): lista de listas con [Titulo, Anio, Calificacion, Genero]
        calificacion_min (float): umbral mínimo de calificación
        anio_min (int): año límite inferior (inclusive)

    Retorna:
        int: cantidad de títulos que cumplen ambos criterios
    """
    contador = 0
    for pelicula in matriz:
        anio = pelicula[1]
        calificacion = pelicula[2]
        if calificacion >= calificacion_min and anio >= anio_min:
            contador += 1
    return contador


def mostrar_matriz(matriz):
    """Procedimiento que muestra el contenido completo de la videoteca."""
    print("\n--- Catálogo de la Videoteca ---")
    print(f"{'Título':<25}{'Año':<8}{'Calificación':<15}{'Género':<15}")
    print("-" * 63)
    for pelicula in matriz:
        titulo, anio, calificacion, genero = pelicula
        print(f"{titulo:<25}{anio:<8}{calificacion:<15}{genero:<15}")


def solicitar_entero(mensaje):
    """Solicita y valida un número entero ingresado por el usuario."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Error: ingrese un número entero válido.")


def solicitar_flotante(mensaje):
    """Solicita y valida un número decimal ingresado por el usuario."""
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("Error: ingrese un número válido.")


def main():
    # Matriz de la videoteca: [Titulo, Año, Calificacion, Genero]
    # Se definen 8 títulos (cumple el mínimo de 7 solicitado)
    videoteca = [
        ["El Origen del Tiempo", 2023, 8.5, "Ciencia Ficción"],
        ["Sombras del Pasado", 2019, 7.2, "Drama"],
        ["Risas Sin Fin", 2024, 6.8, "Comedia"],
        ["Furia Nocturna", 2022, 9.1, "Acción"],
        ["El Último Suspiro", 2018, 8.9, "Suspenso"],
        ["Mundo Paralelo", 2025, 9.4, "Ciencia Ficción"],
        ["Corazón de Hierro", 2020, 7.9, "Drama"],
        ["Voces del Silencio", 2021, 8.0, "Terror"],
    ]

    mostrar_matriz(videoteca)

    print("\n--- Búsqueda de títulos populares y recientes ---")
    calificacion_min = solicitar_flotante("Ingrese la calificación mínima (1-10): ")
    anio_min = solicitar_entero("Ingrese el año límite (posterior o igual a): ")

    total = contar_populares_recientes(videoteca, calificacion_min, anio_min)

    print(f"\nCantidad de títulos con calificación >= {calificacion_min} "
          f"y año >= {anio_min}: {total}")


if __name__ == "__main__":
    main()