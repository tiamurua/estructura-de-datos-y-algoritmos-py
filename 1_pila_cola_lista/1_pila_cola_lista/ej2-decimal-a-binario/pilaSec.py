import numpy as np

class pilaSecuencial:
    __cantidad: int
    __tope: int
    __arreglo: np.ndarray
    
    def __init__(self, cant = 0):
        self.cantidad = cant
        self.tope = -1
        self.items = np.empty(self.cantidad, dtype=object)
        
    def vacia(self):
        return self.tope == -1
    
    def insertar(self, x): 
        if self.tope < self.cantidad - 1:
            self.tope += 1
            self.items[self.tope] = x
            return x
        else:
            print("Pila llena")
            return 0
        
    def suprimir(self):
        if self.vacia():
            print("Pila vacia")
        else:
            x = self.items[self.tope]
            self.tope -= 1
            return x
    
    def recorrer(self):
        if not self.vacia():
            for i in range(self.tope, -1, -1):
                print(self.items[i])
            
if __name__ == '__main__':
    numero = int(input("Ingrese un numero entero: "))
    
    if numero == 0:
        print(f"{numero} en binario: 0")
    else:
        pila = pilaSecuencial(64)

        while numero > 0:
            pila.insertar(numero % 2)
            numero = numero // 2 #division entera
            
        b = "" #se forma el numero binario en una cadena
        while not pila.vacia():
            b += str(pila.suprimir())
        
        print(f"En binario: {b}")
