# 1

print ("###### EJEMPLO 1 ######")

color = input("Adivina cual es mi color favorito: ")

if color == "rojo":
    print("el color es rojo")
else:
    print("color incorrecto") 

#2

print ("###### EJEMPLO 2 ######")
 #variable que compare el año
year = int(input("En que año estamos: "))

if year >= 2020:
    print("estamos de 2021 en adelante")
else:
    print("es un año anterior al 2021")

#3

print ("###### EJEMPLO 3 ######")

nombre = "Juan Jose"
Ciudad = "popayan"
continente = "America"
edad = 18
mayoria_edad = 18

if edad >= mayoria_edad:
    print (f"{nombre} es mayor de edad")
    if continente != "America":
        print("El usuario no es Americano")
    else:
         print(f"Es americano y de la ciudad de {Ciudad}")
else:
    print(f"{nombre} No es mayor de edad")

#4

print ("###### EJEMPLO 4 ####")

dia = int(input("Introduce el numero del dia de la semana: "))
if dia == 1:
    print("Es lunes")
else:
    if dia == 2:
        print("Es martes")
    else:
        if dia == 3:
            print("Es miercoles")
        else:
            if dia == 4:
                print("Es jueves")
            else:
                if dia == 5:
                    print("Es viernes")
                else:
                    if dia == 6:
                        print("Es sabado")
                    else:
                        if dia == 7:
                            print("Es domingo")


print ("Dias de la semana con elif")

if dia == 1:
    print("Es lunes")
elif dia == 2:
    print("Es martes")
elif dia == 3:
    print("Es miercoles")
elif dia == 4:
    print("Es jueves")
elif dia == 5:
    print("Es viernes")
elif dia == 6:
    print("Es sabado")
elif dia == 7:
    print("Es domingo")


print("\n###### EJEMPLO 5 ######")

edad_minima = 18
edad_maxima = 65
edad_oficial = int(input("Tienes edad de trabajar? Digite su edad: "))

if edad_oficial >= 18 and edad_oficial <= 65:
    print("Esta en edad de trabajar")
else:
    print("No esta en edad de trabajar")    


print("\n###### EJEMPLO 6 ######")

pais = "alemania"

if pais == "mexico" or pais == "españa" or pais == "colombia":
    print(f"{pais} es un pais de habla hispana")
else:
    print(f"{pais} no es un pais de habla hispana")


print("\n###### EJEMPLO 7 ######")    

pais = "colombia"

if not(pais == "mexico" or pais == "españa" or pais == "colombia"):
    print(f"{pais} no es un pais de habla hispana")
else:
    print(f"{pais} es un pais de habla hispana")    


print("\n###### EJEMPLO 8 ######")  

pais = "España"

if pais != "mexico" and pais != "españa" and pais != "colombia":
    print(f"{pais} no es un pais de habla hispana")
else:
    print(f"{pais} es un pais de habla hispana")    