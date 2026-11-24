#TIENDA DE JUEGOS
consolas=[]
juegos=[]
accesorios=[]
carrito=[]
while True:
    print("-----TIENDA DE JUEGOS------")
    print("---Menú principal--- ")
    print(" ")
    print("1. Agregar")
    print("2. Comprar")
    print("3. Ver catalogo")
    print("4. Pagar")
    print("5. Salir")
    print(" ")
    opMenú=int(input("Ingresa la opción que quieras hacer según el número que le corresponde: "))
    if opMenú ==1:
       i=0
       print("-----Agregar-----")
       print("1. Consola")
       print("2. Juego")
       print("3. Accesorio")
       print(" ")
       agregar=int(input("¿Qué deseas agregar? "))
       (" ")
       if agregar==1:
          cons=input("¿Qué consola deseas agregar? ")
          uniCons=int(input("¿Cuántas unidades vas a agregar? "))
          precioCons=int(input("Ingrese el precio del producto: "))
          consolas.append(cons)
          consolas.append(uniCons)
          consolas.append(precioCons)
          print("Consola agregada correctamente!")
       elif agregar==2:
          jueg=input("¿Qué juego deseas agregar? ")
          juegos.append(jueg)
          jue=input("¿Para que consola es? ")
          Jue=int(input("¿Cuántas piezas vas a agregar? "))
          print("Juego agregado correctamente! ")
       elif agregar==3:
          acces=input("¿Qué accesorio deseas agregar? ")
          accesorios.append(acces)
          accs=int(input("¿Cuántas piezas vas a agregar? "))
          print("Accesorio agregado correctamente!")
    elif opMenú==2:
       print("-----Comprar----")
       print("1. Consola")
       print("2. Juego")
       print("3. Accesorio")
       comprar=int(input("¿Qué deseas comprar? "))
       if comprar==1:
          comprarC=input("¿Qué consola deseas comprar?")
          carrito.append(comprarC)
          print("El producto ha sido agregado al carrito")
       else:
          print("Lo sentimos, este producto no esta disponible")
    elif opMenú==3:
       print("-----Catalogo-----")
       print("---Consolas---")
       print(consolas)
       print("---Juegos---")
       print(juegos)
       print("---Accesorios---")
       print(accesorios)
       print(" ")
    elif opMenú==4:
       print(" ")
    elif opMenú==5:
       print("Saliendo del programa...")
       break
    else:
       print("Opción no valida")