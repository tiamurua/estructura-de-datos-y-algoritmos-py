from claseNodo import nodo
    
class colaEnlazada(object):
    __tamano=0
    __max=0
    __cabeza=None
    __cola=None
    def __init__(self,max):
        self.__tamano=0
        self.__cabeza=None
        self.__cola=None
        self.__max=max
        
    def insertar(self, dato):
        nuevo=nodo(dato)
        if self.__tamano==0:
            self.__cabeza=nuevo
            self.__cola=nuevo
            self.__tamano+=1
            print("Elemento agregado con exito")
            return 1
        elif self.__tamano<self.__max:
            self.__cola.setSiguiente(nuevo)
            self.__cola=nuevo
            self.__tamano+=1
            print("Elemento agregado con exito")
            return 1
        else:
            print("No se puede agregar, maximo alcanzado")
            return 0

    def suprimir(self):
        if self.__tamano==0:
            print("Cola vacia")
            return None
        else:
            aux=self.__cabeza
            self.__cabeza=self.__cabeza.getSiguiente()
            self.__tamano-=1
            print("Elemento recuperado")
            return aux.getDato()

    def recorrer(self):
        aux=self.__cabeza
        cadena=""
        while aux!=None:
            cadena=cadena+str(aux.getDato())+" "
            #print(aux.getDato()," ",end="")
            aux=aux.getSiguiente()
        #print("->")
        return "|"+cadena+"->"

    def vacio(self):
        return self.__tamano==0
    
    def __len__(self):
        return self.__tamano

if __name__=="__main__":
    cola1=colaEnlazada(3)
    print(cola1.vacio())
    cola1.insertar(1)
    cola1.insertar(2)
    cola1.insertar(3)
    cola1.insertar(4)
    print(cola1.suprimir())
    print(cola1.recorrer())
    print(cola1.vacio())