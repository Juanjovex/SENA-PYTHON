# 5. Escribir un programa que pregunte una fecha en formato dd/mm/aaaa y muestre por pantalla la misma fecha en formato dd de <mes> de aaaa donde <mes> es el nombre del mes.

meses = {
    "01": "enero",
    "02": "febrero",
    "03": "marzo",
    "04": "abril",
    "05": "mayo",
    "06": "junio",
    "07": "julio",
    "08": "agosto",
    "09": "septiembre",
    "10": "octubre",
    "11": "noviembre",
    "12": "diciembre"
}

fecha = input("Ingrese una fecha en formato dd/mm/aaaa: ")
partes = fecha.split("/")

if len(partes) == 3 and partes[1] in meses:
    dia = partes[0]
    mes = meses[partes[1]]
    anio = partes[2]
    print(dia, "de", mes, "de", anio)
else:
    print("La fecha no tiene el formato correcto. Use dd/mm/aaaa.")
