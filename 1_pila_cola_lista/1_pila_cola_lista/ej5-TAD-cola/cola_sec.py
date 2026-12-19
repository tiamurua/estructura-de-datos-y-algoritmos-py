import numpy as np

class ColaSec:
    __max: int
    __items: np.ndarray
    __pr: int
    __ul: int
    __cant: int
    
    def __init__(self, capacidad: int):
        self.__max = capacidad
        self.__items = np.empty(self.__max, dtype=object)
        self.__pr = 0 #Puntero al primer elemento
        self.__ul = 0 #puntero al lugar donde insertar el proximo
        self.__cant = 0 #cantidad de elementos actuales
        
    def vacia(self):
        return self.__cant == 0
    
    def insertar(self, x):
        if self.__cant < self.__max:
            self.__items[self.__ul] = x
            self.__ul = (self.__ul + 1) % self.__max #avance circular
            self.__cant += 1
            return x
        else:
            print("Cola llena")
            return 0
        
    def suprimir(self):
        if self.vacia():
            print("Pila vacia")
            return 0
        else:
            x = self.__items[self.__pr]
            self.__pr = (self.__pr + 1) % self.__max #avance circular
            self.__cant -= 1
            return x
        
    def recorrer(self):
        '''Muestra todos los elementos en orden FIFO'''
        if not self.vacia():
            i = self.__pr
            for i in range(self.__cant):
                print(self.__items[i])
                i = (i + 1) % self.__max
        else:
            print("Cola vacia")
            