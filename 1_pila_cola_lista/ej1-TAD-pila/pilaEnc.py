from nodoCelda import celda

class PilaEncadenada:
    __cantidad: int
    __tope: celda
    
    def __init__(self):
        self.__cantidad = 0
        self.__tope = None
        
    def vacia(self):
        return self.__cantidad == 0
    
    def insertar(self, xitem):
        nueva = celda(xitem)
        nueva.setSiguiente(self.__tope) #apunta al antiguo tope
        self.__tope = nueva #ahora el nuevo nodo es el tope
        self.__cantidad += 1
        return nueva.getItem()
        
    def suprimir(self):
        if self.vacia():
            print("Pila Vacia")
        else:
            x = self.__tope.getItem()
            self.__tope = self.__tope.getSiguiente()
            self.__cantidad -= 1
            return x
    
    def mostrar(self):
        aux = self.__tope
        while aux is not None:
            print(aux.getItem())
            aux = aux.getSiguiente()      

    def __iter__(self):
        """Permite recorrer la pila con for o list()"""
        aux = self.__tope
        while aux is not None:
            yield aux.getItem()
            aux = aux.getSiguiente()