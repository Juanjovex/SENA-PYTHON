# 9. Sin ejecutar el siguiente programa, determinar cual es la salida en
# pantalla si se ingresan los valores x=6, y=7

def coordenadaZ(x,y):
  x=x+10
  y=y+15
  return x+y

#programa principal
x=int(input("Coordenada eje x: "))
y=int(input("Coordenada eje y: "))
for i in range(3):
  z=coordenadaZ(x,y)
  x=x+1
  y=y+1
print(x," . ",y)

# Respuesta: imprime 9 . 10
# el for da 3 vueltas y en cada una x y y aumentan en 1:
# vuelta 1: x=7 y=8
# vuelta 2: x=8 y=9
# vuelta 3: x=9 y=10
# lo que se suma dentro de la funcion no cambia x y y del programa principal
# porque dentro de la funcion son variables locales
