cantantes = ['2pac', 'Drake', 'bad bunny', 'Julio Iglesias']
numeros = [1, 2, 5, 8, 3, 4]

# ordenar una lista
#print(numeros)
numeros.sort
#print(numeros)

# añadir elementos a la lista 

cantantes.append("Don Omar")
cantantes.insert(1, "Tito Nieves")
#print(cantantes)

# iliminar elementos de la lista

cantantes.pop(1)
cantantes.remove('Don Omar')
#print(cantantes)


#dar la vuelta a una lista

#print(numeros)
numeros.reverse()
#print(numeros)

#nuscar dentro de una lista

#print('Drake' in cantantes)

#contar elementos de la lista
#print(cantantes)
#print(len(cantantes))

# cuantas veses aparece un elemento
numeros.append(8)
#print(numeros.count(8))

#unir listas
cantantes.extend(numeros)
print(cantantes)