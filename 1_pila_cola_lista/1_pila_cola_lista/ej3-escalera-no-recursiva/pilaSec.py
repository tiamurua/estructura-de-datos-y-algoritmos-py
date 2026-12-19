import numpy as np

class pilaSecuencial:
    __cantidad: int
    __tope: int
    __arreglo: np.ndarray
    
    def __init__(self, cantidad = 0):
        self.__cantidad = cantidad
        self.__arreglo = np.empty(self.__cantidad, dtype = object)
        self.__tope = -1
        
    def vacia(self):
        return (self.__tope == -1)
    
    def insertar(self, x):
        if self.__tope < self.__cantidad-1:
            self.__tope += 1
            self.__arreglo[self.__tope] = x
            return x
        else:
            print("Pila llena")
            return 0
        
    def suprimir(self):
        if self.vacia():
            print("Pila vacia")
        else:
            x = self.__arreglo[self.__tope]
            self.__tope -= 1
            return x
        
    def mostrar(self):
        if not self.vacia():
            for i in range(self.__tope, -1, -1):
                print(self.__arreglo[i])

def formas(n):
    pila = pilaSecuencial(1000)
    pila.insertar((n, [])) #estado inicial: n peldaños por subir, camino vacio 
    soluciones = []
    
    while not pila.vacia():
        estado = pila.suprimir()
        peldanos_restantes, camino = estado
        
        if peldanos_restantes == 0:
            soluciones.append(camino)
        elif peldanos_restantes > 0:
            #simulamos la resurcion: probamos con un paso de 1 y uno de 2
            pila.insertar((peldanos_restantes -1, camino + [1]))
            pila.insertar((peldanos_restantes -2, camino + [2]))
    return soluciones

if __name__ == '__main__':
    n = 4
    print(f"Formas de subir {n} peldaños:")
    for forma in formas(n):
        print(forma)
    