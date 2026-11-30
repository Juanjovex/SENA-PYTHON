# 10. El siguiente programa deberia imprimir el numero 2 si se le ingresan como
# valores x=5, y=1 pero en su lugar imprime 5. Que hay que corregir?

# Respuesta: dentro de las funciones se esta usando x y y que son las variables
# del programa principal, en vez de usar los parametros a y b. Por eso siempre
# compara 5 y 1. Hay que cambiar x por a y y por b dentro de las funciones.

def maximo(a,b):
  if a>b:
    return a
  else:
    return b

def minimo(a,b):
  if a<b:
    return a
  else:
    return b

#programa principal
x=int(input("Un número: "))
y=int(input("Otro número: "))
print(maximo(x-3, minimo(x+2, y-5)))
