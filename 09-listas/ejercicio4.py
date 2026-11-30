# 4. Escribir un programa que almacene en una lista los numeros del 1 al 10 y
# los muestre por pantalla en orden inverso separados por comas.

numeros = []
for i in range(1, 11):
    numeros.append(i)

numeros.reverse()

texto = ""
for n in numeros:
    texto = texto + str(n) + ", "
print(texto[0:-2])
