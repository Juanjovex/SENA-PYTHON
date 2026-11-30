from vehiculo import Vehiculo

carro = Vehiculo("Amarillo", "Renault", "Clio", 150, 200, 4)
carro1 = Vehiculo("verde", "seat", "panda", 200, 220, 4)
carro2 = Vehiculo("azul", "citroen", "xara", 300, 240, 4)
carro3 = Vehiculo("rojo", "mercedes", "clase A", 400, 280, 4)

print(carro.getInfo())
print(carro1.getInfo())
print(carro2.getInfo())
print(carro3.getInfo())

# detectar tipado
carro3 = "aleatorio"
if type(carro3) == Vehiculo:
    print("es un objeto correcto!")
else:
    print("no es un objeto correcto!")    

# visibilidad
print(carro.soy_publico)
#print(carro.__soy_privado)
print(carro.getPrivado())