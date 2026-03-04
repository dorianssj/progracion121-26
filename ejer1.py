import time
import random

# Clase Cronometro (con encapsulamiento y constructor)
class Cronometro:
    def __init__(self):  # Constructor sin argumentos
        self.__inicia = time.time() * 1000  # hora actual en ms
        self.__finaliza = 0.0

    def iniciar(self):  # reinicia el cronómetro
        self.__inicia = time.time() * 1000

    def detener(self):  # detiene el cronómetro
        self.__finaliza = time.time() * 1000

    def lapsoDeTiempo(self):  # retorna tiempo transcurrido
        return self.__finaliza - self.__inicia

    def getInicia(self):
        return self.__inicia

    def getFinaliza(self):
        return self.__finaliza


# Programa principal
if __name__ == "__main__":
    n = int(input("Ingrese la cantidad de números para ordenar: "))
    numeros = [random.randint(0, 100000) for _ in range(n)]

    c = Cronometro()
    c.iniciar()

    # Usamos el algoritmo eficiente de Python
    numeros.sort()

    c.detener()
    print("Tiempo de ejecución:", c.lapsoDeTiempo(), "ms")

