import clases

Persona = clases.Persona()
Persona.setNombre("carlos")
Persona.setApellidos("perez")
Persona.setAltura("170 cm")
Persona.setEdad("40 Años")

print(f"la persona es: {Persona.getNombre()} {Persona.getApellidos()}")
print(Persona.hablar())
print("-----------------------------")

imformatico = clases.Imformatico()
imformatico.setNombre("Juan")
imformatico.setApellidos("olave")

print(f"el imformatico es: {imformatico.getNombre()} {imformatico.getApellidos()}")
print(imformatico.getLenguajes())
print(imformatico.caminar())
print(imformatico.experiencia)
print("-------------------------------")

tecnico = clases.Tecnicoredes()
tecnico.setNombre("raul")
print(tecnico.auditarRedes, tecnico.getNombre(), tecnico.getLenguajes())
print("-------------------------------")