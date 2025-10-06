from clases.areas import Areas

if __name__ =="__main__":
    area = Areas()
    area.leerNumeros()
    rectangulo = area.AreaRectangulo()
    triangulo = area.AreaTriangulo()

    print("El area de el Rectangulo es: ", rectangulo)
    print("El area del Triangulo es: ", triangulo)


