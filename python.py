"""
1. Actualizar valores en diccionarios y listas
-Cambia el valor de 3 en matriz por 6. Una vez realizado el cambio tu matriz debería ser: [ [10, 15, 20], [6, 7, 14] ]
-Cambia el nombre del primer cantante de “Ricky Martin” a “Enrique Martin Morales”
-En ciudades, cambia “Cancún” por “Monterrey”
-En las coordenadas, cambia el valor de “latitud” por 9.9355431
"""
matriz = [ [10, 15, 20], [3, 7, 14] ]
matriz[1][0] = 6

cantantes = [

    {"nombre": "Ricky Martin", "pais": "Puerto Rico"},

    {"nombre": "Chayanne", "pais": "Puerto Rico"}

]
cantantes[0]["nombre"]="Enrique Martin Morales"

ciudades = {

    "México": ["Ciudad de México", "Guadalajara", "Cancún"],

    "Chile": ["Santiago", "Concepción", "Viña del Mar"]

}
ciudades["México"][2] = "Monterrey"

coordenadas = [

    {"latitud": 8.2588997, "longitud": -84.9399704}

]
coordenadas[0]["latitud"] =9.9355431

print(matriz)
print(cantantes)
print(ciudades)
print(coordenadas)

"""
2. Iterar a través de una lista de diccionarios
Crea la función iterarDiccionario(lista) que reciba una lista de diccionarios y recorra cada
diccionario de la lista e imprima cada llave y el valor correspondiente. 
"""

cantantes = [

    {"nombre": "Ricky Martin", "pais": "Puerto Rico"},

    {"nombre": "Chayanne", "pais": "Puerto Rico"},

    {"nombre": "José José", "pais": "México"},

    {"nombre": "Juan Luis Guerra", "pais": "República Dominicana"}

]

def iterarDiccionario(cantantes):
    for diccionario in cantantes:
        for llave, valor in diccionario.items():
            print(f"{llave} : {valor}")
        print("---")

iterarDiccionario(cantantes)

"""
3. Obtener valores de una lista de diccionarios
Crea la función iterarDiccionario2(llave, lista) que reciba una cadena con el nombre de una 
llave y una lista de diccionarios. La función debe imprimir el valor almacenado para esa clave
de cada diccionario que se encuentra en la lista.
"""

def iterarDiccionario2(llave, lista):
    for diccionario in cantantes:
        print(diccionario [llave])

iterarDiccionario2("nombre", cantantes)
iterarDiccionario2("pais", cantantes)

"""
4. Iterar a través de un diccionario con valores de lista
Crea una función imprimirInformacion(diccionario) que reciba un diccionario en donde los valores 
son listas. La función debe imprimir el nombre de cada clave junto con el tamaño de su lista y
seguido de esto los valores de la lista para esa clave. Por ejemplo:
"""

def imprimirInformacion(diccionario):
    for clave, listas in diccionario.items():
        tamano_lista = len(listas)
        print(f"\n{tamano_lista} {clave}")  
        for valor in listas:
            print(f"{valor}")

costa_rica = {

   "ciudades": ["San José", "Limón", "Cartago", "Puntarenas"],

   "comidas": ["gallo pinto", "casado", "tamales", "chifrijo", "olla de carne"]

}
imprimirInformacion(costa_rica)
