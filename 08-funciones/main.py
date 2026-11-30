# funcion sin parametros o retorno de valores
def dihola():
    print ("Hello")
#llama funcion
dihola()

#funcion con un parametro
def holacontunombre(name):
    print("Hello" + name + "!")
# llama duncion
holacontunombre(" ada")  


#funcion con multiples parametros con una sentencia de retorno
def multiplica(val1,val2):
    return val1 * val2
#muestra 15 en consola
multiplica(3,5)


# esta es una funcion basica de suma
def suma(a,b):
    return a + b

result = suma(1,2)
# result =3


def suma (a,b=3):
    return a + b

result = suma(1)
#result =4

result =suma(b=2, a=2)
#result =4

s=suma
result= s(1, 2)
#result = 3

#print(multiplica(3)) #typeerror
#print(multiplica('a', 5)) #muestra en consola 5 a
#print(multiplica('a', 'b')) #typeerror ýthon no puede multiplicar 2 string


def mifuncion():
    print('this will print')
    print('so will this')
x = 7
# la asigna de x no es parte de la funcion ya que no esta identada


print("##### Ejemplo 1 ######")
# definir funcion
def muestranombre():
    print("victor")
    print("pedro")
    print("juan")
    print("felipe")
    print("santiago")
    print("sandra")
#invocar funcion
muestranombre()


print("##### Ejemplo 2 ######")
def mostrartunombre(nombre): #parametro
    print(f"Tu nombre es :{nombre}")
mostrartunombre("carlos perez")    
mostrartunombre("sandra flores")
mostrartunombre("juan garcia")

print("-------------------------------")

def mostrartunombre(nombre):
    print(f"tu nombre es: {nombre}")
nombre = input("introduce tu nombre : ")    
mostrartunombre(nombre)


print("-------------------------------")

def mostrartunombre(nombre,edad): # parametros
    print(f"tu nombre es : {nombre}")
    if edad >= 18 :
        print(f"y eres mayor de edad")

nombre=input("introduce tu nombre")        
mostrartunombre(nombre,19)


# ejemplo 2 parametros

print(" ######### ejemplo 3 de parametros tablas de multiplicar #####")

def tabla(numero):
    print(f"tabla de multiplicar del numero : {numero}")

    for contador in range(5):
        operacion = numero * contador
        print(f"{numero} X {contador} = {operacion}")

    print("\n") #salto de linea
tabla(3)
tabla(14)   

# Ejemplo 4 parametros opcionales
print("##### Ejemplo 4 parametros opcionales #####")

def getempleado(nombre, dni = None):
    print("EMPLEADO")
    print(f"Nombre : {nombre}")
    if dni != None:
        print(f"DNI: {dni}")

getempleado("Juan Jose", 1029601997)        



# Ejemplo 5 - Parámetros Opcionales y return o devolver datos de una función
print("##### Ejemplo 5 PARAMETROS Opcionales y return o devolver datos de una función #####")

def calculadora(numero1, numero2, basicas = False):
    suma = numero1 + numero2
    resta = numero1 - numero2
    multiplicacion = numero1 * numero2
    division = numero1 / numero2

    cadena = ""
    cadena += "Suma: " + str(suma)
    cadena += "\n"
    cadena += "Resta: " + str(resta)
    cadena += "\n"
    cadena += "Multiplicación: " + str(multiplicacion)
    cadena += "\n"
    cadena += "División: " + str(division)
    cadena += "\n"

    return cadena

print(calculadora(5, 5))


print("----------------------------")

# Ejemplo 5 - Parámetros Opcionales y return o devolver datos de una función

print("##### Ejemplo 5 PARAMETROS Opcionales y return o devolver datos de una función #####")

def calculadora(numero1, numero2, basicas = False):
    suma = numero1 + numero2
    resta = numero1 - numero2
    multiplicacion = numero1 * numero2
    division = numero1 / numero2

    cadena = ""

    if basicas != False:
        cadena += "Suma: " + str(suma)
        cadena += "\n"
        cadena += "Resta: " + str(resta)
        cadena += "\n"

    else:
        cadena += "Multiplicación: " + str(multiplicacion)
        cadena += "\n"
        cadena += "División: " + str(division)
        cadena += "\n"

    return cadena

print(calculadora(10, 5, True))



# Ejemplo 6 - uso de funciones dentro de una funcion
print("##### Ejemplo 6 funciones dentro de una funcion #####")

def getnombre(nombre):
    texto = f" El nombre es : {nombre}"
    return texto

def getapellidos(apellidos):
    texto = f"El apellido es : {apellidos}"
    return texto

def devuelvetodo(nombre, apellidos):
    texto = getnombre(nombre) + "\n" + getapellidos(apellidos)
    return texto

print(devuelvetodo("jose", "perez"))

#ejemplo 7 - funcion lambda

print("##### Ejemplo 7 funcion lambda #####")
dime_el_year = lambda year : f"El año es {year}"
print(dime_el_year(2023))