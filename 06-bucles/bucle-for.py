contador = 0
resultado = 0

for contador in range(0,10):
    print("Voy por el " + str(contador))
    resultado = resultado + contador 

print(f"El resultado es: {resultado}")    



# Ejemplo tablas de multiplicar
print("\n###### EJEMPLO 1 ######")

numero_usuario = int(input("de que numero quieres la tablas: "))

if numero_usuario <= 1:
    numero_usuario = 1
    print(f"### tabla de multiplicar del numero {numero_usuario} ###")

for numero_tabla in range(0,10):
    print(f"{numero_usuario} x {numero_tabla} = {numero_usuario * numero_tabla}")
else:
    print(f"tabla {numero_usuario}finalizada")  



# Ejemplo tablas de multiplicar
print("\n###### EJEMPLO 2######")  

numero_usuario = int(input("de que numero quieres la tablas: "))

if numero_usuario <= 1:
    numero_usuario = 1

print(f"### tabla de multiplicar del numero {numero_usuario} ###") 

for numero_tabla in range(0,10):
    if numero_usuario >= 10 :
        print("solo se admiten numero del 1 al 9")
        break
    print(f"{numero_usuario} * {numero_tabla} = {numero_usuario*numero_tabla}")
else:
    print(f"tabla {numero_usuario} finalizada")    