# 10. Escribir un programa que gestione las facturas pendientes de cobro de una empresa. Las facturas se almacenarán en un diccionario donde la clave de cada factura será el número de factura y el valor el coste de la factura. El programa debe preguntar al usuario si quiere añadir una nueva factura, pagar una existente o terminar. Después de cada operación el programa debe mostrar por pantalla la cantidad cobrada hasta el momento y la cantidad pendiente de cobro.

facturas = {}
cobrado = 0

while True:
    print("\nGESTIÓN DE FACTURAS")
    print("1. Añadir factura")
    print("2. Pagar factura")
    print("3. Terminar")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        numero = input("Ingrese el número de factura: ")
        if numero in facturas:
            print("Esa factura ya existe.")
        else:
            coste = float(input("Ingrese el coste de la factura: "))
            facturas[numero] = coste
            print("Factura agregada.")

    elif opcion == "2":
        numero = input("Ingrese el número de factura que desea pagar: ")
        if numero in facturas:
            cobrado = cobrado + facturas[numero]
            del facturas[numero]
            print("Factura pagada.")
        else:
            print("No se encontró esa factura.")

    elif opcion == "3":
        break

    else:
        print("Opción no válida.")

    pendiente = sum(facturas.values())
    print("Cantidad cobrada hasta el momento:", cobrado)
    print("Cantidad pendiente de cobro:", pendiente)

print("Programa terminado.")
print("Total cobrado:", cobrado)
print("Total pendiente:", sum(facturas.values()))
