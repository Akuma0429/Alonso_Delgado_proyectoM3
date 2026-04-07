# Importamos las librerías necesarias
# Para generar decisiones aleatorias (izquierda/derecha)
import random
import matplotlib.pyplot as plt   # Para graficar el histograma


# -----------------------------------------------------------
# FUNCIÓN 1: Simulación de la máquina de Galton
# -----------------------------------------------------------
def simular_galton(num_canicas, niveles):
    """
    Esta función simula la caída de canicas en una máquina de Galton.

    Parámetros:
    num_canicas -> cantidad total de canicas (ej: 3000)
    niveles -> número de niveles de obstáculos (ej: 12)

    Retorna:
    Una lista con la cantidad de canicas en cada contenedor.
    """

    # Creamos una lista de contenedores
    # Hay (niveles + 1) contenedores posibles
    contenedores = [0] * (niveles + 1)

    # Simulamos cada canica
    for i in range(num_canicas):

        # Contador de cuántas veces la canica va a la derecha
        derecha = 0

        # Cada nivel representa una decisión (izquierda o derecha)
        for j in range(niveles):

            # Generamos un número aleatorio: 0 o 1
            # 0 = izquierda, 1 = derecha
            decision = random.randint(0, 1)

            # Si la canica va a la derecha, aumentamos el contador
            if decision == 1:
                derecha += 1

        # El contenedor final depende de cuántas veces fue a la derecha
        contenedores[derecha] += 1

    return contenedores


# -----------------------------------------------------------
# FUNCIÓN 2: Graficar el histograma
# -----------------------------------------------------------
def graficar_histograma(contenedores):
    """
    Esta función grafica el histograma de los resultados.

    Parámetro:
    contenedores -> lista con el número de canicas en cada contenedor
    """

    # Eje X: índices de los contenedores (0 hasta niveles)
    x = list(range(len(contenedores)))

    # Creamos la gráfica de barras
    plt.bar(x, contenedores, color='skyblue', edgecolor='black')

    # Etiquetas de los ejes
    plt.xlabel("Número de veces que la canica fue a la derecha")
    plt.ylabel("Cantidad de canicas")

    # Título del gráfico
    plt.title("Simulación de la Máquina de Galton (3000 canicas, 12 niveles)")

    # Mostramos la gráfica
    plt.show()


# -----------------------------------------------------------
# PROGRAMA PRINCIPAL
# -----------------------------------------------------------

# Definimos los parámetros del problema
NUM_CANICAS = 3000
NIVELES = 12

# Llamamos a la función de simulación
resultado = simular_galton(NUM_CANICAS, NIVELES)

# Mostramos el resultado en consola (opcional)
print("Distribución de canicas en contenedores:")
print(resultado)

# Graficamos el histograma
graficar_histograma(resultado)
