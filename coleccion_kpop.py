import os
import struct

ARCHIVO_TEXTO = "coleccion_kpop.txt"
ARCHIVO_BINARIO = "coleccion_kpop.bin"


def crear_archivos():
    try:
        if not os.path.exists(ARCHIVO_TEXTO):
            with open(ARCHIVO_TEXTO, "w", encoding="utf-8"):
                pass

        if not os.path.exists(ARCHIVO_BINARIO):
            with open(ARCHIVO_BINARIO, "wb"):
                pass

    except OSError:
        print("Error al crear los archivos.")


def agregar_elemento():
    try:
        nombre = input("Nombre del integrante: ").strip()
        grupo = input("Grupo de K-pop: ").strip()
        anio = int(input("Año de debut: "))
        cancion = input("Canción más popular: ").strip()
        popularidad = int(input("Popularidad (1-100): "))

        if nombre == "" or grupo == "" or cancion == "":
            raise ValueError("No puedes dejar campos vacíos.")

        if anio <= 0:
            raise ValueError("El año debe ser mayor que cero.")

        if popularidad < 1 or popularidad > 100:
            raise ValueError("La popularidad debe estar entre 1 y 100.")

        elementos = leer_elementos()
        identificador = len(elementos) + 1

        with open(ARCHIVO_TEXTO, "a", encoding="utf-8") as archivo:
            archivo.write(
                str(identificador) + "|" + nombre + "|" +
                grupo + "|" + str(anio) + "|" + cancion + "\n"
            )

        with open(ARCHIVO_BINARIO, "ab") as archivo:
            archivo.write(struct.pack("ii", identificador, popularidad))

        print("\nElemento agregado correctamente.")

    except ValueError as error:
        print("Error en los datos:", error)

    except OSError:
        print("Error al guardar la información.")

    finally:
        print("Proceso de registro finalizado.")


def leer_elementos():
    elementos = []

    try:
        with open(ARCHIVO_TEXTO, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                datos = linea.strip().split("|")

                if len(datos) == 5:
                    elementos.append(datos)

    except FileNotFoundError:
        print("El archivo de texto no existe.")

    except OSError:
        print("No se pudo leer el archivo.")

    return elementos


def mostrar_coleccion():
    elementos = leer_elementos()

    if len(elementos) == 0:
        print("\nLa colección está vacía.")
    else:
        print("\n--- COLECCIÓN K-POP ---")

        for elemento in elementos:
            print("\nID:", elemento[0])
            print("Nombre:", elemento[1])
            print("Grupo:", elemento[2])
            print("Año de debut:", elemento[3])
            print("Canción:", elemento[4])


def buscar_elemento():
    elementos = leer_elementos()

    if len(elementos) == 0:
        print("\nNo hay elementos registrados.")
        return

    nombre_buscar = input("Escribe el nombre del integrante: ").strip()
    encontrado = False

    if nombre_buscar == "":
        print("Debes escribir un nombre.")
        return

    for elemento in elementos:
        if elemento[1].lower() == nombre_buscar.lower():
            print("\n--- ELEMENTO ENCONTRADO ---")
            print("Nombre:", elemento[1])
            print("Grupo:", elemento[2])
            print("Año de debut:", elemento[3])
            print("Canción:", elemento[4])
            encontrado = True

    if encontrado == False:
        print("No se encontró ese integrante.")


def mostrar_datos_binarios():
    elementos = leer_elementos()

    if len(elementos) == 0:
        print("\nNo hay elementos registrados.")
        return

    try:
        print("\n--- DATOS BINARIOS ---")

        with open(ARCHIVO_BINARIO, "rb") as archivo:
            datos = archivo.read()

        registros = list(struct.iter_unpack("ii", datos))

        for elemento in elementos:
            identificador = int(elemento[0])
            encontrado = False

            for registro in registros:
                if registro[0] == identificador:
                    print("Nombre:", elemento[1])
                    print("Grupo:", elemento[2])
                    print("Popularidad:", registro[1])
                    print("----------------------")
                    encontrado = True
                    break

            if encontrado == False:
                print("No hay datos binarios para:", elemento[1])

    except FileNotFoundError:
        print("No se encontró el archivo binario.")

    except OSError:
        print("Error al abrir el archivo binario.")

    except struct.error:
        print("Los datos binarios tienen un formato incorrecto.")


crear_archivos()

opcion = ""

while opcion != "5":

    print("\n===== MI COLECCIÓN DIGITAL K-POP =====")
    print("1. Agregar elemento")
    print("2. Mostrar colección completa")
    print("3. Buscar elemento por nombre")
    print("4. Mostrar datos binarios")
    print("5. Salir")

    opcion = input("Selecciona una opción: ")

    if opcion == "1":
        agregar_elemento()

    elif opcion == "2":
        mostrar_coleccion()

    elif opcion == "3":
        buscar_elemento()

    elif opcion == "4":
        mostrar_datos_binarios()

    elif opcion == "5":
        print("¡Gracias por utilizar la colección K-pop!")

    else:
        print("Opción no válida.")
