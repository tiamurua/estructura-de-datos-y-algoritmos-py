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
        nueva.setSiguiente(self.__tope)
        self.__tope = nueva
        self.__cantidad += 1
        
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
            
if __name__ == '__main__':
    numero = int(input("Ingrese un numero entero: "))
    
    if numero == 0:
        print(f"{numero} en binario: 0")
    else:
        pila = PilaEncadenada()

        while numero > 0:
            pila.insertar(numero % 2)
            numero = numero // 2 #division entera
            
        b = "" #se forma el numero binario en una cadena
        while not pila.vacia():
            b += str(pila.suprimir())
        
        print(f"En binario: {b}")
