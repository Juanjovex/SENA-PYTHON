# 5. Escribir un programa que almacene el abecedario en una lista, elimine de
# la lista las letras que ocupen posiciones multiplos de 3, y muestre por
# pantalla la lista resultante.

abecedario = list("abcdefghijklmnñopqrstuvwxyz")
print(abecedario)

# se recorre de atras hacia adelante para que al borrar no se corran las posiciones
for i in range(len(abecedario), 0, -1):
    if i % 3 == 0:
        del abecedario[i - 1]

print(abecedario)
