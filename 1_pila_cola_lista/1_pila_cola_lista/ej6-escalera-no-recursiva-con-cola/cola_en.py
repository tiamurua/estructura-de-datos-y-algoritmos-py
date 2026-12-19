from nodo import Nodo

class ColaEnlazada:
    def __init__(self):
        self.__pr = None #primer nodo
        self.__ul = None #ultimo nodo
        self.__cant = 0 #cantidad de elementos
        
    def vacia(self):
        return self.__cant == 0
    
    def insertar(self, x):
        nuevo = Nodo(x)
        nuevo.setSig(None)
        
        if self.__ul is None: #cola vacia
            self.__pr = nuevo
        else:
            self.__ul.setSig(nuevo)
            
        self.__ul = nuevo
        self.__cant += 1
        return nuevo.getItem()
    
    def suprimir(self):
        if self.vacia():
            print("Cola Vacia")
            return 0
        else:
            aux = self.__pr
            x = aux.getItem()
            self.__pr = aux.getSig()
            self.__cant -= 1
            if self.__pr is None:
                self.__ul = None
            return x
    
    def recorrer(self):
        aux = self.__pr
        while aux is not None:
            print(aux.getItem())
            aux = aux.getSig()
