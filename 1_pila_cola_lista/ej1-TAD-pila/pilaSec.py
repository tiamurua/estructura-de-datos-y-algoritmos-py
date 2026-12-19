import numpy as np

class pilaSecuencial:
    __cantidad: int
    __tope: int
    __arreglo: np.ndarray
    
    def __init__(self, cantidad = 0):
        self.__cantidad = cantidad
        self.__tope = -1
        self.__arreglo = np.empty(self.__cantidad, dtype=object)
        
    def vacia(self):
        return self.__tope == -1
    
    def insertar(self, x): 
        if self.__tope < self.__cantidad - 1:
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

