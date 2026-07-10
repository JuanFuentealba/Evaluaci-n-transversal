#Definir diccionarios
peliculas = {
    'P101': ['Luz de otoño', 'drama', 110, 'B', 'Español', False],
    'P102': ['Noche Neón', 'acción', 125, 'C', 'Ingles', True],
    'P103': ['Planeta Agua', 'documental', 90, 'A', 'Español', False],
    'P104': ['Risa Total', 'comedia', 105, 'A', 'Español', True],
    'P105': ['Código Zero', 'thriller', 118, 'C', 'Ingles', True],
    'P106': ['Viaje Lunar', 'ciencia ficción', 132, 'B', 'Ingles', False],
}

cartelera = {
    'P101': [5990, 40],
    'P102': [7990, 0],
    'P103': [4990, 25],
    'P104': [6990, 12],
    'P105': [8990, 8],
    'P106': [7490, 3],
}

#Definir el menú principal
def menu ():
    print("=============================================")
    print("===================MENÚ======================")
    print("=============================================")
    print("1. Cupos por género")
    print("2. Búsqueda de peliculas por rango de precio")
    print("3. Actualizar precio de pelicula")
    print("4. Agregar película")
    print("5. Eliminar película")
    print("6. Salir")
    print("=============================================")

#Corroborar que la opción ingresada sea válida
def leer_opc():
    try:
        opc = int(input("Ingrese una opción: "))
        if(opc >= 1 and opc <= 6):
            return opc
        else:
            raise ValueError
    except ValueError:
        print("Debe ingresar una opción entre 1 y 6")
        return 0

#Definir los cupos por genero para para opción 1   
def cupos_genero(genero):
    total = 0
    for codigo in peliculas:
        if(peliculas[codigo][0].lower() == genero.lower()):
            if(codigo in cartelera):
                total += cartelera[codigo][1]
    print(f"El total de cupos disponibles es: {total}")

#Definir rangos de precios
def busqueda_precio(p_min, p_max):
    lista = []
    for codigo in cartelera:
        if(codigo in peliculas):
            precio = cartelera[codigo][0]
            cantidad = cartelera[codigo][1]
            if(precio >= p_min and precio <= p_max and cantidad > 0):
                lista.append(peliculas[codigo][0] + "-" + codigo)
    
    lista.sort()
    if(len(lista) == 0):
        print("No hay entradas en ese rango de precios")
    else:
        print(lista)

#Definir la función que recorre el diccionario
def buscar_codigo(codigo):
    diccionario = []
    for codigo in cartelera:
        if(codigo in peliculas):
            return True
        else: 
            return False

#Definir funcion que actualiza precios
def actualizar_precio(codigo, nuevo_precio):
    if(codigo in cartelera):
        peliculas[codigo][0] = nuevo_precio 
        return True
    else: 
        return False
    
#
def agregar_peliculas(codigo, titulo, genero, duracion, clasificacion, idioma, es_3d, precio, cupos):
    if(duracion > 0):
        return True
    else:
        return False
    
#Determino con white True cada resultado de las opciones asignadas
while True:
    menu()
    opc = leer_opc()
    if(opc == 1):
        genero = input("Ingrese el género a consultar: ")
        cupos_genero(genero)

    elif(opc == 2):
        try:
            p_min = int(input("Ingrese precio minimo: "))
            p_max = int(input("Ingrese precio maximo: "))
            busqueda_precio(p_min, p_max)
        except ValueError:
            print("Debe ingresar valores enteros")
    
    elif(opc == 3):
        while True:
            codigo = input("Ingrese el codigo de la pelicula: ")
            try:
                precio = int(input("Ingrese nuevo precio: "))
            except ValueError:
                print("Precio inválido")
                continue
            if(actualizar_precio(codigo, precio)):
                print("Precio actualizado")
            else:
                print("El codigo no existe")
            seguir = input("¿Desea actualizar otro precio? (s/n): ")
            if(seguir.lower() == "n"):
                break
    
    elif(opc == 4):
        while True:
            codigo = input("Ingrese código de pregunta: ")
            try:
                titulo = input("Ingrese título: ")
            except ValueError:
                print("Título inválido")
            genero = input("Ingrese género: ")
            duracion = int(input("Ingrese duracion(minutos): "))
            clasificacion = input("Ingrese clasificacion: ")
            idioma = input("Ingrese idioma: ")
            es_3d = input("¿Es 3D (s/n): ")
            precio = int(input("Ingrese precio: "))
            cupos = int(input("Ingrese cupos: "))
            break

    elif(opc == 5):
        while True:
            eliminar = input("¿Que película desea eliminar?: ")


    elif(opc == 6):
        print("Programa finalizado")
        break
    else:
        print("Opción inválida")

    



