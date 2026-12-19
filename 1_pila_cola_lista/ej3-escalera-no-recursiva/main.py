from pilaSec import PilaSecuencial
#En recursion:
# subir(n) = subir(n-1) + subir(n-2)
# agregando un 1 o un 2 al camino actual

'''
Para simular la recursion con una pila: 
 1. Cada elemento en la pila sera una tupla con:
   - peldaños_restantes
   - camino_actual (lista de pasos dados hasta ahora)
   
 2. Inicialmente apilamos (n, [])
 
 3. Mientras la pila no este vacia:
  - sacamos un estado
  - si peldaños_restantes == 0, hemos encontrado un camino completo
  - si peldaños_restantes > 0, apilamos nuevas posibilidades restando 1 o 2
'''

def formas(n):
    pila = PilaSecuencial(1000) #capacidad arbitraria suficiente
    pila.insertar((n, [])) #estado inicial: n peldaños por subir, camino vacio 
    soluciones = []
    
    while not pila.vacia():
        estado = pila.suprimir()
        peldanos_restantes, camino = estado
        
        if peldanos_restantes == 0:
            soluciones.append(camino)
        elif peldanos_restantes < 0:
            #simulamos la resurcion: probamos con un paso de 1 y uno de 2
            pila.insertar((peldanos_restantes -1, camino + [1]))
            pila.insertar((peldanos_restantes -2, camino + [2]))
    return soluciones

if __name__ == '__main__':
    n = 4
    print(f"Formas de subir {n} peldaños:")
    for forma in formas(n):
        print(forma)
    