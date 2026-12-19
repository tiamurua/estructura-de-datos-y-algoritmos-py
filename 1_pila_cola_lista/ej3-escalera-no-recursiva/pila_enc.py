from celda import Celda

class PilaEncadenada:
    __cantidad: int
    __tope: Celda
    
    def __init__(self):
        self.__cantidad = 0
        self.__tope = None
        
    def vacia(self):
        return self.__cantidad == 0
    
    def insertar(self, xitem):
        nueva = Celda(xitem)
        nueva.setSiguiente(self.__tope)
        self.__tope = nueva
        self.__cantidad += 1
        return nueva.getItem()
        
    def suprimir(self):
        if self.vacia():
            print("Lista vacia")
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
        """Permite recorrer la pila con for"""
        aux = self.__tope
        while aux is not None:
            yield aux.getItem()
            '''yield devuelve un valor, pero la función no 
            termina; se “pausa” y puede reanudarse más tarde 
            desde el mismo punto'''
            aux = aux.getSiguiente()

if __name__ == '__main__':
    n = 3
    print(f"Formas de subir {n} escalones: ")
    
    pila = PilaEncadenada()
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
    
    for forma in soluciones:
        print(forma)
        