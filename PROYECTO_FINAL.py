#TIENDA DE JUEGOS
consolas = {}
juegos = {}
accesorios = {}
carrito = {}

while True:
    print(" ")
    print("-----TIENDA DE JUEGOS------")
    print("---Menú principal---")
    print("1. Agregar productos")
    print("2. Comprar productos")
    print("3. Ver productos")
    print("4. Pagar")
    print("5. Salir")
    opcion = input("Elige una opción: ")
    # AGREGAR PRODUCTOS
    if opcion == "1":
        print("1. Consola  2. Juego  3. Accesorio")
        tipoProducto = input("¿Qué deseas agregar? ")
        if tipoProducto == "1" or tipoProducto == "2" or tipoProducto == "3":
            nombreProducto = input("Nombre del producto: ")
            if tipoProducto == "2":
                consolaJuego = input("¿Para qué consola es? ")
                nombreProducto = f"{nombreProducto} para {consolaJuego}"
            if nombreProducto in consolas or nombreProducto in juegos or nombreProducto in accesorios:
                print("Este producto ya ha sido agregado")
            else:
                precioProducto = int(input("Precio: "))
                cantidadProducto = int(input("Cantidad: "))
                informacionProducto = {
                    "precio": precioProducto,
                    "cantidad": cantidadProducto
                }
                if tipoProducto == "1":
                    consolas[nombreProducto] = informacionProducto
                elif tipoProducto == "2":
                    juegos[nombreProducto] = informacionProducto
                else:
                    accesorios[nombreProducto] = informacionProducto
                print(f"El producto {nombreProducto} fue agregado correctamente")
        else:
            print("Error: opción no válida")
    # COMPRAR PRODUCTOS
    elif opcion == "2":
        print("1. Consola  2. Juego  3. Accesorio")
        tipoProducto = input("¿Qué deseas comprar? ")
        if tipoProducto == "1" or tipoProducto == "2" or tipoProducto == "3":
            if tipoProducto == "1":
                listaProductos = consolas
            elif tipoProducto == "2":
                listaProductos = juegos
            else:
                listaProductos = accesorios
            nombreProducto = input("Nombre del producto: ")
            if tipoProducto == "2":
                consolaJuego = input("¿Para qué consola es? ")
                nombreProducto = f"{nombreProducto} para {consolaJuego}"
            if nombreProducto not in listaProductos:
                print("El producto no existe")
            elif listaProductos[nombreProducto]["cantidad"] == 0:
                print("Producto agotado")
            elif nombreProducto in carrito:
                print("Este producto ya ha sido agregado al carrito")
            else:
                cantidadComprar = int(input("¿Cuántas unidades quieres? "))
                if cantidadComprar <= 0:
                    print("La cantidad debe ser mayor a 0")
                elif cantidadComprar > listaProductos[nombreProducto]["cantidad"]:
                    print("No hay suficientes unidades")
                else:
                    carrito[nombreProducto] = cantidadComprar
                    print(f"El producto {nombreProducto} fue agregado al carrito")
        else:
            print("Error: opción no válida")
    # VER PRODUCTOS
    elif opcion == "3":
        print("---Consolas---")
        for nombreProducto in consolas:
            print(f"{nombreProducto} - Precio: ${consolas[nombreProducto]['precio']}")
        print("---Juegos---")
        for nombreProducto in juegos:
            print(f"{nombreProducto} - Precio: ${juegos[nombreProducto]['precio']}")
        print("---Accesorios---")
        for nombreProducto in accesorios:
            print(f"{nombreProducto} - Precio: ${accesorios[nombreProducto]['precio']}")
    # PAGAR
    elif opcion == "4":
        if len(carrito) == 0:
            print("El carrito está vacío")
        else:
            totalPagar = 0
            for listaProductos in [consolas, juegos, accesorios]:
                for nombreProducto in listaProductos:
                    if nombreProducto in carrito:
                        subtotal = listaProductos[nombreProducto]["precio"] * carrito[nombreProducto]
                        print(f"{nombreProducto} x {carrito[nombreProducto]} = ${subtotal}")
                        totalPagar = totalPagar + subtotal
            print(f"Total a pagar: ${totalPagar}")
            dineroPago = int(input("¿Con cuánto vas a pagar? "))
            if dineroPago < totalPagar:
                print("Cantidad insuficiente")
            else:
                for listaProductos in [consolas, juegos, accesorios]:
                    for nombreProducto in listaProductos:
                        if nombreProducto in carrito:
                            listaProductos[nombreProducto]["cantidad"] -= carrito[nombreProducto]
                carrito.clear()
                print(f"Pago realizado. Tu cambio es: ${dineroPago - totalPagar}")
    # SALIR
    elif opcion == "5":
        print("Saliendo del programa...")
        break
    else:
        print("Error: opción no válida")
