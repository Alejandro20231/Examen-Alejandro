import numpy

class Areas:
    def __init__(self):
        self.base = 0
        self.altura = 0

    def leerNumeros(self):
        self.baseR = float(input("Ingrese la base del rectangulo: "))
        self.alturaR = float(input("Ingrese la altura del rectangulo: "))
        self.baseT = float(input("Ingrese la base del triangulo: "))
        self.alturaT = float(input("Ingrese la altura del triangulo: "))
        self.radio = float(input("Ingrese el radio del circulo: "))

    def AreaRectangulo(self):
        return self.baseR*self.alturaR
    
    def AreaTriangulo(self):
        return (self.baseT*self.alturaT)/2
    
    def AreaCirculo(self):
        return numpy.pi*self.radio**2