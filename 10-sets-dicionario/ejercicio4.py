# 4. Escribir un programa que guarde en un diccionario los precios de las frutas de la tabla, pregunte al usuario por una fruta, un número de kilos y muestre por pantalla el precio de ese número de kilos de fruta. Si la fruta no está en el diccionario debe mostrar un mensaje informando de ello.

precios = {
    "Plátano": 2000,
    "Manzana": 1200,
    "Pera": 1000,
    "Naranja": 500
}

fruta = input("Ingrese el nombre de la fruta: ").capitalize()

if fruta in precios:
    kilos = float(input("Ingrese la cantidad de kilos: "))
    total = precios[fruta] * kilos
    print("El precio de", kilos, "kilos de", fruta, "es:", total)
else:
    print("La fruta no se encuentra en el diccionario.")
