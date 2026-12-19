from pilaSec import pilaSecuencial

def convertir_binario():
    numero = int(input("Ingrese un numero entero: "))
    if numero == 0:
        print(f"Decimal: {numero} - Binario: 0")
    else:
        pila = pilaSecuencial(100)
        
        while numero > 0:
            pila.insertar(numero % 2)
            numero = numero // 2
            
        binario = ""
        while not pila.vacia():
            binario += str(pila.suprimir())
            
        print(f"Decimal: {numero} - Binario: {binario}")
        
if __name__ == '__main__':
    convertir_binario()