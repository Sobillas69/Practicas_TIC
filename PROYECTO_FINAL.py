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
    opcion =input("Elige una opción: ")
    # AGREGAR PRODUCTOS
    if opcion == "1":
        print("1. Consola  2. Juego  3. Accesorio")
        tipo=input("¿Qué deseas agregar? ")

        if tipo == "1" or tipo == "2" or tipo == "3":
            nombre = input("Nombre del producto: ")
            if tipo == "2":
                consola = input("¿Para qué consola es? ")
                nombre = nombre + " para " + consola

            if nombre in consolas or nombre in juegos or nombre in accesorios:
                print("Este producto ya ha sido agregado")
            else:
                precio = int(input("Precio: "))
                cantidad = int(input("Cantidad: "))
                datos = {"precio": precio, "cantidad": cantidad}

                if tipo == "1":
                    consolas[nombre] = datos
                elif tipo == "2":
                    juegos[nombre] = datos
                else:
                    accesorios[nombre] = datos
                print("Producto agregado correctamente")
        else:
            print("Error: opción no válida")
    # COMPRAR PRODUCTOS
    elif opcion == "2":
        print("1. Consola  2. Juego  3. Accesorio")
        tipo = input("¿Qué deseas comprar? ")

        if tipo == "1" or tipo == "2" or tipo == "3":
            if tipo == "1":
                categoria = consolas
            elif tipo == "2":
                categoria = juegos
            else:
                categoria = accesorios

            nombre = input("Nombre del producto: ")
            if tipo == "2":
                consola = input("¿Para qué consola es? ")
                nombre = nombre + " para " + consola

            if nombre not in categoria:
                print("El producto no existe")
            elif categoria[nombre]["cantidad"] == 0:
                print("Producto agotado")
            elif nombre in carrito:
                print("Este producto ya ha sido agregado al carrito")
            else:
                cantidad = int(input("¿Cuántas unidades quieres? "))
                if cantidad <= 0:
                    print("La cantidad debe ser mayor a 0")
                elif cantidad > categoria[nombre]["cantidad"]:
                    print("No hay suficientes unidades")
                else:
                    carrito[nombre] = cantidad
                    print("Producto agregado al carrito")
        else:
            print("Error: opción no válida")
    # VER PRODUCTOS
    elif opcion == "3":
        print("---Consolas---")
        for nombre in consolas:
            print(nombre, "- Precio: $", consolas[nombre]["precio"])

        print("---Juegos---")
        for nombre in juegos:
            print(nombre, "- Precio: $", juegos[nombre]["precio"])

        print("---Accesorios---")
        for nombre in accesorios:
            print(nombre, "- Precio: $", accesorios[nombre]["precio"])
    # PAGAR
    elif opcion == "4":
        if len(carrito) == 0:
            print("El carrito está vacío")
        else:
            total = 0
            for categoria in [consolas, juegos, accesorios]:
                for nombre in categoria:
                    if nombre in carrito:
                        subtotal = categoria[nombre]["precio"] * carrito[nombre]
                        print(nombre, "x", carrito[nombre], "= $", subtotal)
                        total = total + subtotal

            print("Total a pagar: $", total)
            pago = int(input("¿Con cuánto vas a pagar? "))

            if pago < total:
                print("Cantidad insuficiente")
            else:
                # Restar las unidades vendidas
                for categoria in [consolas, juegos, accesorios]:
                    for nombre in categoria:
                        if nombre in carrito:
                            categoria[nombre]["cantidad"] -= carrito[nombre]

                carrito.clear()
                print("Pago realizado. Tu cambio es: $", pago - total)
    # SALIR
    elif opcion == "5":
        print("Saliendo del programa...")
        break
    else:
        print("Error: opción no válida")
