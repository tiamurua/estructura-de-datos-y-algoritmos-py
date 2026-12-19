from pila_sec import PilaSecuencial

'''
Cada llamada recursiva se representa como un estado en la pila
 Un estado debe tener:
  n -> cantidad de discos que estamos tratando de mover
  origen -> torre desde donde mover los discos
  destino -> torre a donde mover los discos
  auxiliar -> torre auxiliar, de apoyo.
  fase -> en que parte del proceso esta (porque la llamada
          recursiva se divide en 3 pasos: mover n-1, mover
          el disco grande, mover n-1)
'''
def hanoi(n, origen="A", destino="C", auxiliar="B"):
    pila = PilaSecuencial(1000)
    
    #estado = (n, origen, destino, auxiliar, fase)
    pila.insertar((n, origen, destino, auxiliar, 0))

    movimientos = []
    
    while not pila.vacia():
        n, o, d, a, fase = pila.suprimir()
        
        if n == 1:
            #caso base_ mover disco directamente
            movimientos.append(f"Mover disco de {o} -> {d}")
        else:
            if fase == 0:
                #fase 0: mover n-1 discos de origen a auxiliar
                pila.insertar((n, o, d, a, 1)) #retomar despues
                pila.insertar((n-1, o, a, d, 0)) #subproblema
            elif fase == 1:
                # fase 1: mover disco más grande
                movimientos.append(f"Mover disco de {o} → {d}")
                pila.insertar((n, o, d, a, 2)) # retomar después
                pila.insertar((n-1, a, d, o, 0)) # subproblema
            # fase 2 = nada, ya está terminado

    return movimientos

if __name__ == '__main__':
    n = int(input("Ingrese cantidad de discos: "))
    pasos = hanoi(n)

    print(f"\nResolviendo Torres de Hanoi con {n} discos:\n")
    for paso in pasos:
        print(paso)