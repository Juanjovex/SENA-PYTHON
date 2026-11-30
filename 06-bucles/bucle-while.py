
contador = 1
while contador <= 100:
    print(f"Estoy en el numero : {contador}")
    contador += 1


print("-----------------------------------------")

contador = 1
muestrame = str(0)
while contador <= 100:
    muestrame = muestrame + ","+ str (contador)
    contador += 1
    print(muestrame)


print("##### Tabla de multiplicar con while #####")  

numero_usuario = int(input("de que numero quieres la tabla: "))  #variable que la llena el usu
if numero_usuario < 1 :            # comprobar si numero de usuario es menor a 1 
    numero_usuario = 1                # le damos un valor de usuario que sera 1
print(f"### tabla del {numero_usuario} ###")  #se muestra la tabla de multiplicar
contador = 1     # se define el contador
while contador <= 10:   # mientrs que el contador sea menor o igual al 10 sigue entrando al bucle
     print(f"{numero_usuario} * {contador} = {numero_usuario * contador}")   # muestra la multiplicacion
     contador += 1           # actualizamos el contador para uno de factores
else:
    print("tabla terminada")     