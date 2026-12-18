def leerOpcion():
    opcion = 0

    while opcion < 1 or opcion > 6:
        try:
            opcion = int(input("Ingrese opción: "))

            if opcion < 1 or opcion > 6:
                print("Debe seleccionar una opción válida")
        except ValueError:
            print("Debe seleccionar una opción válida")

    return opcion

def unidadesCategoria(herramientas, bodega, categoria):
    totalUnidades = 0

    for codigo in herramientas:
        if herramientas[codigo][1].lower() == categoria.lower():
           totalUnidades += bodega[codigo][1]

    print("El total de unidades disponibles es:", totalUnidades)

def busquedaPrecio(herramientas, bodega, pMin, pMax):
    listaHerramientas = []

    for codigo in bodega:
        precio = bodega[codigo][0]
        unidades = bodega[codigo][1]

        if pMin <= precio <= pMax and unidades != 0:
            nombre = herramientas[codigo][0]
            listaHerramientas.append(nombre + "--" + codigo)

    listaHerramientas.sort()

    if len(listaHerramientas) > 0:
        print("Las herramientas encontradas son:", listaHerramientas)
    else:
        print("No hay herramientas en ese rango de precios.")

def buscarCodigo(diccionario, codigo):
    for clave in diccionario:
        if clave == codigo:
            return True

    return False

def actualizarPrecio(bodega, codigo, nuevoPrecio):
    if buscarCodigo(bodega, codigo):
        bodega[codigo][0] = nuevoPrecio
        return True

    return False

def validarCodigo(codigo):
    return codigo.strip() != ""

def validarNombre(nombre):
    return nombre.strip() != ""

def validarCategoria(categoria):
    return categoria.strip() != ""

def validarSubcategoria(subcategoria):
    return subcategoria.strip() != ""

def validarMarca(marca):
    return marca.strip() != ""


def validarPaisOrigen(paisOrigen):
    return paisOrigen.strip() != ""

def validarEsElectrica(esElectrica):
    return esElectrica.lower() == "s" or esElectrica.lower() == "n"

def validarPrecio(precio):
    return precio > 0

def validarUnidades(unidades):
    return unidades >= 0

def agregarHerramienta(herramientas, bodega, codigo, nombre,
                        categoria, subcategoria, marca, paisOrigen,
                        esElectrica, precio, unidades):

    if buscarCodigo(herramientas, codigo):
        return False

    herramientas[codigo] = [
        nombre,
        categoria,
        subcategoria,
        marca,
        paisOrigen,
        esElectrica
    ]

    bodega[codigo] = [precio, unidades]

    return True

def eliminarHerramienta(herramientas, bodega, codigo):
    if buscarCodigo(herramientas, codigo):
        del herramientas[codigo]
        del bodega[codigo]
        return True

    return False

def main():

    herramientas = {
        'H001': ['Taladro Percutor', 'electrica', 'taladro', 'Bosch', 'Alemania', True],
        'H002': ['Martillo Carpintero', 'manual', 'martillo', 'Stanley', 'USA', False],
        'H003': ['Sierra Circular', 'electrica', 'sierra', 'DeWalt', 'USA', True],
        'H004': ['Nivel Laser', 'medicion', 'nivel', 'Leica', 'Suiza', True],
        'H005': ['Juego Llaves', 'manual', 'llave', 'Tramontina', 'Brasil', False],
        'H006': ['Lijadora Orbital', 'electrica', 'lijadora', 'Makita', 'Japon', True]
    }

    bodega = {
        'H001': [89990, 8],
        'H002': [12990, 15],
        'H003': [149990, 3],
        'H004': [199990, 0],
        'H005': [34990, 6],
        'H006': [79990, 4]
    }

    opcion = 0

    while opcion != 6:

        print("========== MENÚ PRINCIPAL ==========")
        print("1. Unidades por categoría")
        print("2. Búsqueda de herramientas por rango de precio")
        print("3. Actualizar precio de herramienta")
        print("4. Agregar herramienta")
        print("5. Eliminar herramienta")
        print("6. Salir")
        print("====================================")

        opcion = leerOpcion()

        if opcion == 1:
            categoria = input("Ingrese categoría a consultar: ").strip()

            unidadesCategoria(herramientas, bodega, categoria) 

        elif opcion == 2:
            preciosValidos = False

            while not preciosValidos:

                try:
                    pMin = int(input("Ingrece precio mínimo: "))
                    pMax = int(input("Ingrece precio máximo: "))

                    if pMin >= 0 and pMax  >= 0 and pMin <= pMax:
                        preciosValidos = True
                    else:
                        print("El precio mínimo debe ser mayor o igual a cero y menor o igual al precio máximo")

                except ValueError:
                    print("Debe ingresar valores enteros")

            busquedaPrecio(herramientas, bodega, pMin, pMax)

        elif opcion == 3:
            continuar = "s"

            while continuar == "s":

                codigo = input("Ingrese código de la herramienta: ").strip().upper()

                precioValido = False

                while not precioValido:

                    try:
                        nuevoPrecio = int(input("Ingrese nuevo precio: "))

                        if validarPrecio(nuevoPrecio):
                            precioValido = True
                        else:
                            print("El precio debe ser mayor que cero")
                    except ValueError:
                        print("Debe ingresar un valor entero")

                resultado = actualizarPrecio(bodega, codigo, nuevoPrecio)

                if resultado:
                    print("Precio actualizado")
                else:
                    print("El código no existe")

                continuar = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()

                while continuar != "s" and continuar != "n":
                    continuar = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()

        elif opcion == 4:

            codigo = input("Ingrese código: ").strip().upper()
            nombre = input("Ingrese nombre: ")
            categoria = input("Ingrese categoría: ")
            subcategoria = input("Ingrese subcategoría: ")
            marca = input("Ingrese marca: ")
            paisOrigen = input("Ingrese país de origen: ")
            esElectrica = input("¿Es electrica? (s/n): ").strip().lower()

            try:
                precio = int(input("Ingrese precio: "))
                unidades = int(input("Ingrese unidades: "))

                datosValidos = True

            except ValueError:
                print("Debe ingresar valores enteros")
                datosValidos = False

            if datosValidos:
                codigoValido = validarCodigo(codigo)
                nombreValido = validarNombre(nombre)
                categoriaValida = validarCategoria(categoria)
                subcategoriaValida = validarSubcategoria(subcategoria)
                marcaValida = validarMarca(marca)
                paisValido = validarPaisOrigen(paisOrigen)
                electricaValida = validarEsElectrica(esElectrica)
                precioValido = validarPrecio(precio)
                unidadesValidas = validarUnidades(unidades)

                if not codigoValido:
                    print("El código no puede estar vacío")

                if not nombreValido:
                    print("El nombre no puede estar vacío")
                
                if not categoriaValida:
                    print("La categoría no puede estar vacía")

                if not subcategoriaValida:
                    print("La subcategoría no puede estar vacía")

                if not marcaValida:
                    print("La marca no puede estar vacía")

                if not paisValido:
                    print("El país de origen no puede estar vacío")

                if not electricaValida:
                    print("Debe ingresar 's' o 'n'")

                if not precioValido:
                    print("El precio debe ser mayor que cero")

                if not unidadesValidas:
                    print("Las unidades deben ser mayores o iguales a cero")

                if (codigoValido and nombreValido and categoriaValida and subcategoriaValida
                    and marcaValida and paisValido and electricaValida and precioValido and unidadesValidas):

                    if esElectrica == "s":
                        esElectrica = True
                    else:
                        esElectrica = False

                    resultado = agregarHerramienta(herramientas, bodega, codigo, nombre,
                                                   categoria, subcategoria, marca, paisOrigen,
                                                   esElectrica, precio, unidades)

                    if resultado:
                        print("Herramienta agregada")
                    else:
                        print("El código ya existe")

        elif opcion == 5:
            codigo = input("Ingrese código de la herramienta: ").strip().upper()
            resultado = eliminarHerramienta(herramientas, bodega, codigo)

            if resultado:
                print("Herramienta eliminada")
            else:
                print("El código no existe")

    print("Programa finalizado.")

main()