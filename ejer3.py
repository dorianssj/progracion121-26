import math

class EcuacionCuadratica:
    def __init__(self, a, b, c):  # Constructor
        self.__a = a
        self.__b = b
        self.__c = c

    def getDiscriminante(self):
        return self.__b**2 - 4*self.__a*self.__c

    def getRaiz1(self):
        disc = self.getDiscriminante()
        if disc < 0:
            return 0
        return (-self.__b + math.sqrt(disc)) / (2*self.__a)

    def getRaiz2(self):
        disc = self.getDiscriminante()
        if disc < 0:
            return 0
        return (-self.__b - math.sqrt(disc)) / (2*self.__a)


# Programa de prueba
if __name__ == "__main__":
    print("Ingrese a, b, c separados por espacio:")
    valores = input().split()
    a, b, c = map(float, valores)

    eq = EcuacionCuadratica(a, b, c)
    disc = eq.getDiscriminante()

    if disc > 0:
        print("La ecuación tiene dos raíces", eq.getRaiz1(), "y", eq.getRaiz2())
    elif disc == 0:
        print("La ecuación tiene una raíz", eq.getRaiz1())
    else:
        print("La ecuación no tiene raíces reales")
