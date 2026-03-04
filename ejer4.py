import math

class Estadistica:
    def __init__(self, datos):  # Constructor
        self.__datos = datos

    def promedio(self):
        return sum(self.__datos) / len(self.__datos)

    def desviacion(self):
        prom = self.promedio()
        suma = sum((x - prom) ** 2 for x in self.__datos)
        return math.sqrt(suma / (len(self.__datos) - 1))


# Programa de prueba
if __name__ == "__main__":
    print("Ingrese 10 números separados por espacio:")
    valores = input().split()
    datos = list(map(float, valores))

    estad = Estadistica(datos)

    print("El promedio es", round(estad.promedio(), 2))
    print("La desviación estándar es", round(estad.desviacion(), 5))
