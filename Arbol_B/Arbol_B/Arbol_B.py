
import csv
from tkinter import Tk, filedialog
from btree import BTree


def seleccionar_archivo_csv():
    """Abre una ventana emergente para seleccionar un archivo CSV."""
    ventana = Tk()
    ventana.withdraw()
    ventana.attributes('-topmost', True)

    ruta_archivo = filedialog.askopenfilename(
        title="Seleccionar archivo CSV",
        filetypes=[("Archivos CSV", "*.csv"), ("Todos los archivos", "*.*")]
    )

    ventana.destroy()
    return ruta_archivo


def cargar_csv(arbol, ruta_archivo):
    try:
        with open(ruta_archivo, newline = '', encoding='utf-8') as archivo:
            lector = csv.reader(archivo)
            next(lector, None)

            contador = 0

            for fila in lector:
                if fila:
                    arbol.insert(int(fila[0]))
                    contador += 1

            print(f"Se cargaron {contador} registros desde {ruta_archivo}")

    except FileNotFoundError:
        print("No se encontro el archivo CSV.")
    except ValueError:
        print("El archivo CSV debe tener claves numericas en la primera columna.")

def menu():
    grado = int(input("Ingrese el grado minimo del Arbol B: "))
    arbol = BTree(grado)

    while True:
        print("\n===== MENU ARBOL B =====")
        print("1. Insertar clave")
        print("2. Buscar clave")
        print("3. Eliminar clave")
        print("4. Cargar datos desde CSV")
        print("5. Mostrar recorrido ordenado")
        print("6. Generar grafica con Graphviz")
        print("7. Salir")

        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            clave = int(input("Ingrese la clave a insertar: "))
            arbol.insert(clave)
            print("Clave insertada correctamente.")

        elif opcion == "2":
            clave = int(input("Ingrese la clave a buscar: "))
            if arbol.search(clave):
                print("La clave existe en el arbol.")
            else:
                print("La clave no existe en el arbol.")

        elif opcion == "3":
            clave = int(input("Ingrese la clave a eliminar: "))
            arbol.delete(clave)
            print("Operacion de eliminacion finalizada.")

        elif opcion == "4":
            print("Se abrira una ventana para seleccionar el archivo CSV.")
            ruta = seleccionar_archivo_csv()

            if ruta:
                cargar_csv(arbol, ruta)
            else:
                print("No se selecciono ningun archivo CSV.")

        elif opcion == "5":
            print("Recorrido ordenado:")
            print(arbol.traverse())

        elif opcion == "6":
            nombre = input("Nombre del archivo de salida, sin extension: ") or "arbol_b"
            arbol.export_graphviz(nombre)

        elif opcion == "7":
            print("Programa finalizado.")
            break

        else:
            print("Opcion no valida.")


if __name__ == "__main__":
    menu()
