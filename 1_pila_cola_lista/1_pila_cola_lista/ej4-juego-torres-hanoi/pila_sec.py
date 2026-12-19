import numpy as np

class PilaSecuencial:
    def __init__(self, cant: int):
        self.cant = cant
        self.items = np.empty(self.cant, dtype=object)
        self.tope = -1
        
    def vacia(self):
        return (self.tope == -1)
    
    def insertar(self, x):
        if (self.tope < self.cant-1):
            self.tope += 1
            self.items[self.tope] = x
            return x
        else:
            return 0
    
    def suprimir(self):
        if self.vacia():
            print("Pila vacia")
            return 0
        else:
            x = self.items[self.tope]
            self.tope -= 1
            return x
        
    def mostrar(self):
        if not self.vacia():
            for i in range(self.tope, -1, -1):
                print(self.items[i])
        else:
            print("Pila vacia")
            
def hanoi_iterativo(n, origen="A", destino="C", auxiliar="B"):
    pila = PilaSecuencial(1000)
    
    #estado = (n, origen, destino, auxiliar, fase)
    pila.insertar((n, origen, destino, auxiliar, 0))
    
    movimientos = []
    
    while not pila.vacia():
        n, o, d, a, fase = pila.suprimir()
        
        if n == 1:
            #caso base: mover disco directamente
            movimientos.append(f"Mover disco de {o} -> {d}")
        else:
            if fase == 0:
                #fase 0: mover n-1 discos del origen al auxiliar
                pila.insertar((n, o, d, a, 1)) #retornar despues
                pila.insertar((n-1, a, d, o, 0)) #subproblema
            elif fase == 1:
                #fase 1: mover disco mas grande
                movimientos.append(f"Mover disco de {o} -> {d}")
                pila.insertar((n, o, d, a, 2)) #Retomar despues
                pila.insertar((n-1, a, d, o, 0)) #subproblema
            #fase 2 = nada, ya esta terminado
            
    return movimientos
                
if __name__ == '__main__':
    n = int(input("Ingrese cantidad de discos: "))
    pasos = hanoi_iterativo(n)
    
    print(f"\nResolviendo Torres de Hanoi con {n} discos:\n")
    for paso in pasos:
        print(paso)