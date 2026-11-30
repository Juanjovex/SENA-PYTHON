# 8. Escribir un programa que cree un diccionario simulando una cesta de la compra. El programa debe preguntar el artículo y su precio y añadir el par al diccionario, hasta que el usuario decida terminar. Después se debe mostrar por pantalla la lista de la compra y el coste total.

cesta = {}

while True:
    articulo = input("Ingrese el artículo (o escriba x para terminar): ")

    if articulo.lower() == "x":
        break

    precio = float(input("Ingrese el precio del artículo: "))
    cesta[articulo] = precio

print("\nLista de la compra")
print("------------------------------")

total = 0

for articulo, precio in cesta.items():
    print(articulo, ":", precio)
    total = total + precio

print("------------------------------")
print("Total:", total)
