# 11. Escribir un programa que permita gestionar la base de datos de clientes de una empresa. Los clientes se guardarán en un diccionario en el que la clave de cada cliente será su NIF, y el valor será otro diccionario con los datos del cliente (nombre, dirección, teléfono, correo, preferente). El programa debe permitir añadir, eliminar, mostrar, listar todos los clientes, listar clientes preferentes y terminar.

clientes = {}

while True:
    print("\nBASE DE DATOS DE CLIENTES")
    print("1. Añadir cliente")
    print("2. Eliminar cliente")
    print("3. Mostrar cliente")
    print("4. Listar todos los clientes")
    print("5. Listar clientes preferentes")
    print("6. Terminar")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        nif = input("Ingrese el NIF del cliente: ")

        if nif in clientes:
            print("Ya existe un cliente con ese NIF.")
        else:
            nombre = input("Nombre: ")
            direccion = input("Dirección: ")
            telefono = input("Teléfono: ")
            correo = input("Correo electrónico: ")
            respuesta = input("¿Es cliente preferente? (s/n): ")

            if respuesta.lower() == "s":
                preferente = True
            else:
                preferente = False

            clientes[nif] = {
                "nombre": nombre,
                "direccion": direccion,
                "telefono": telefono,
                "correo": correo,
                "preferente": preferente
            }
            print("Cliente agregado correctamente.")

    elif opcion == "2":
        nif = input("Ingrese el NIF del cliente que desea eliminar: ")

        if nif in clientes:
            del clientes[nif]
            print("Cliente eliminado.")
        else:
            print("No se encontró ese cliente.")

    elif opcion == "3":
        nif = input("Ingrese el NIF del cliente que desea consultar: ")

        if nif in clientes:
            print("Datos del cliente:")
            print(clientes[nif])
        else:
            print("No se encontró ese cliente.")

    elif opcion == "4":
        print("LISTA DE CLIENTES")
        for nif, datos in clientes.items():
            print("NIF:", nif, "- Nombre:", datos["nombre"])

    elif opcion == "5":
        print("CLIENTES PREFERENTES")
        for nif, datos in clientes.items():
            if datos["preferente"] == True:
                print("NIF:", nif, "- Nombre:", datos["nombre"])

    elif opcion == "6":
        print("Programa terminado.")
        break

    else:
        print("Opción no válida.")
