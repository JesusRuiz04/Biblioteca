from models.libro_digital import LibroDigital
from models.video_curso import VideoCurso
from models.podcast import Podcast
from models.biblioteca_digital import BibliotecaDigital
from persistencia import guardar_biblioteca_json, cargar_biblioteca_json


def pedir_entero(mensaje):
    while True:
        try:
            return int(input(mensaje).strip())
        except ValueError:
            print("Valor inválido. Debe ser un número entero.")


def crear_recurso():
    print("\nTipo de recurso a añadir:")
    print("1. Libro")
    print("2. Video")
    print("3. Podcast")

    opcion = input("Seleccione una opción: ").strip()
    titulo = input("Título: ").strip()
    autor = input("Autor: ").strip()
    anio = pedir_entero("Año: ")

    if opcion == "1":
        num_paginas = pedir_entero("Número de páginas: ")
        formato = input("Formato (PDF, EPUB, etc.): ").strip()
        return LibroDigital(titulo, autor, anio, num_paginas, formato)

    if opcion == "2":
        duracion_minutos = pedir_entero("Duración en minutos: ")
        nivel = input("Nivel (Básico, Intermedio, Avanzado): ").strip()
        return VideoCurso(titulo, autor, anio, duracion_minutos, nivel)

    if opcion == "3":
        num_episodios = pedir_entero("Cantidad de episodios: ")
        tema = input("Tema: ").strip()
        return Podcast(titulo, autor, anio, num_episodios, tema)

    print("Tipo de recurso inválido.")
    return None

def main():
    biblioteca = BibliotecaDigital()

    while True:
        print("\n=== MENÚ BIBLIOTECA DIGITAL ===")
        print("1. Listar recursos")
        print("2. Añadir recurso")
        print("3. Guardar en JSON")
        print("4. Cargar desde JSON")
        print("5. Salir")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            print("\n=== LISTADO DE RECURSOS ===")
            biblioteca.listar_recursos()

        elif opcion == "2":
            recurso = crear_recurso()
            if recurso is not None:
                biblioteca.añadir_recurso(recurso)
                print("Recurso añadido correctamente.")

        elif opcion == "3":
            ruta = input("Ruta del archivo JSON (ej: biblioteca.json): ").strip()
            try:
                guardar_biblioteca_json(biblioteca, ruta)
                print("Biblioteca guardada correctamente.")
            except Exception as error:
                print(f"No se pudo guardar: {error}")

        elif opcion == "4":
            ruta = input("Ruta del archivo JSON a cargar: ").strip()
            try:
                biblioteca = cargar_biblioteca_json(ruta)
                print("Biblioteca cargada correctamente.")
            except Exception as error:
                print(f"No se pudo cargar: {error}")

        elif opcion == "5":
            print("Saliendo del programa...")
            break

        else:
            print("Opción inválida. Intente nuevamente.")

if __name__ == "__main__":
    main()
