# Proyecto Árbol B en Python

Este proyecto implementa un Árbol B configurable por grado mínimo del nodo. Permite insertar, buscar, eliminar claves, cargar datos desde archivos CSV y generar una representación gráfica usando Graphviz.

## Integrantes

| Nombre | Carnet | Participación |
| RANDALL STEVE LOARCA DAVILA | 9490 - 21 - 14193 | 50% |
| CHRISTIAN DANIEL CRUZ XICAY | 9490 - 21 - 18893 | 50% |


## Requisitos

- Python 3.10 o superior
- Graphviz instalado en el sistema operativo
- Librería de Python `graphviz`

## Instalación

1. Clonar o descargar el repositorio.
2. Entrar a la carpeta del proyecto.
3. Instalar dependencias:

```bash
pip install -r requirements.txt
```

4. Instalar Graphviz en el sistema:

### Windows
Descargar desde el sitio oficial de Graphviz e instalar. Luego agregar Graphviz al PATH del sistema.

### Linux / Ubuntu
```bash
sudo apt install graphviz
```

### macOS
```bash
brew install graphviz
```

## Ejecución del programa

```bash
python main.py
```

Al iniciar, el programa pedirá ingresar el grado mínimo del Árbol B. Ejemplo:

```text
Ingrese el grado minimo del Arbol B: 3
```

## Opciones disponibles

1. Insertar clave
2. Buscar clave
3. Eliminar clave
4. Cargar datos desde CSV
5. Mostrar recorrido ordenado
6. Generar gráfica con Graphviz
7. Salir

## Carga de archivos CSV incluidos mediante ventana emergente

El proyecto incluye tres archivos CSV de prueba en la raíz del proyecto:

- `datos_prueba_1.csv`
- `datos_prueba_2.csv`
- `datos_prueba_3.csv`

Cada archivo contiene 120 registros de ejemplo.

Para cargar un archivo:

1. Ejecutar el programa:

```bash
python main.py
```

2. Ingresar el grado del árbol, por ejemplo:

```text
3
```

3. Seleccionar la opción:

```text
4. Cargar datos desde CSV
```

4. Se abrirá una ventana emergente del sistema.

5. Buscar y seleccionar cualquiera de los archivos CSV incluidos en la carpeta del proyecto, por ejemplo:

```text
datos_prueba_1.csv
```

6. Presionar `Abrir`. El programa cargará automáticamente las claves del archivo seleccionado.

7. Repetir el proceso para los otros archivos si se desea probar la carga masiva.

## Generación gráfica con Graphviz

Después de insertar datos o cargar un CSV:

1. Seleccionar la opción:

```text
6. Generar grafica con Graphviz
```

2. Ingresar el nombre del archivo de salida, por ejemplo:

```text
arbol_resultado
```

3. El programa generará el archivo:

```text
arbol_resultado.png
```

## Ejemplo de prueba rápida

```text
Ingrese el grado minimo del Arbol B: 3
Seleccione una opcion: 4
Se abre una ventana emergente para seleccionar datos_prueba_1.csv
Seleccione una opcion: 5
Seleccione una opcion: 6
Nombre del archivo de salida: arbol_resultado
```
