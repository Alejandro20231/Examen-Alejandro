from clases.areas import Areas

if __name__ =="__main__":
    area = Areas()
    area.leerNumeros()
    rectangulo = area.AreaRectangulo()
    triangulo = area.AreaTriangulo()
    circulo = area.AreaCirculo()

    print("El area de el Rectangulo es: ", rectangulo)
    print("El area del Triangulo es: ", triangulo)
    print("El area del circulo es: ", circulo)


