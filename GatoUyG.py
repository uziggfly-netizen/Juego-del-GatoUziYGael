import random

def victoria(lista, matriz):
    
    listaGanadora = [
        [0,1,2],
        [3,4,5],
        [6,7,8],
        [0,4,8],
        [2,4,6],
        [0,3,6],
        [1,4,7],
        [2,5,8]
    ]

    # Ordenar las jugadas
    lista_ordenada = intercambio_directo(lista)

    if len(lista_ordenada) < 3:
        return False, False

    # Revisar TODAS las combinaciones posibles de 3 jugadas del jugador pero las pone con parentesis
    from itertools import combinations
    posibles = list(combinations(lista_ordenada, 3))
    print (posibles)
    
    posibles = [list(x) for x in posibles] #Lo convierte en listas 
    print(posibles)

    # Ver si alguna de esas combinaciones es ganadora
    for jugada in posibles:
        if jugada in listaGanadora:
            return True, False

    # Detectar si el tablero está lleno
    lleno = sum(1 for fila in matriz for x in fila if x != " ")
    if lleno == 9:
        return False, True

    return False, False

#Algoritmo burbuja
def intercambio_directo(lista):
    n= len(lista)
    for i in range (n-1):
        for j in range (n-i-1):
            if lista[j] > lista [j+1]:
                lista[j],lista[j+1] = lista [j+1],lista[j]                
    return lista

def imprimir_tablero(gato):
    for fila in gato: # Hace un reccorrido de la matriz para imprimir el tablero 
        print("|".join(fila))
        print("-" * 5)

def juego_gato(gato):
    #Condiciones del juego
    accionj= []
    acciong= []
    Victoria = False
    Lleno = False
    s = True
    
    
    while not(Victoria) and not(Lleno) and s == True:
        print("Tu turno:")
        columna = int(input("Coordenada vertical (0-2): "))
        fila = int(input("Coordenada horizontal (0-2): "))

        if gato[fila][columna] != " ":
            print("Ese espacio está ocupado, intenta otra vez.")
            continue #Si pasa esto se devuelve al comienzo del mientras y no pas lo demas

        gato[fila][columna] = "O"
        
        valor= columna + (fila * 3) #Se guarda la accion como un numero 
        
        accionj.append(valor)
        
        #llamada de la funcion imprime el tablero modificado
        imprimir_tablero(gato)
        
        #Llamada de la funcion Verifica si para el juego
        Victoria, Lleno = victoria(accionj, gato)
        
        if Victoria:
            print("El jugador ganó.")
            break
        if Lleno:
            print("Empate, tablero lleno.")
            break
        
        continuar = input("Siguiente (s/n): ")# Condicion de turno 
        if continuar == "n":
            s = False 
            
        print("Turno del gato")

        #Uso del la importacion random
        while True:
            fila_m = random.randint(0, 2)
            columna_m = random.randint(0, 2)
            if gato[fila_m][columna_m] == " ": # Verifica que si puso en casilla vacia
                gato[fila_m][columna_m] = "X"
                break
            
        valor= columna_m + (fila_m * 3) #Cordenadas a un solo valor
        
        acciong.append(valor) #Accion del gato guardada

        #Tablero
        imprimir_tablero(gato)

        #Se vuleve a verificar el estado del juego
        Victoria, Lleno = victoria(acciong, gato)
        
        if Victoria:
            print("El gato ganó.")
            break
        if Lleno:
            print("Empate, tablero lleno.")
            break

        
Gato = [
    [" ", " ", " "],
    [" ", " ", " "],
    [" ", " ", " "]
]

juego_gato(Gato)   
