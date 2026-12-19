from cola_sec import ColaSec

def formas(n):
    cola = ColaSec(1000) #capacidad arbitraria suficiente
    cola.insertar((n, [])) #estado inicial: n peldaños por subir, camino vacio 
    soluciones = []
    
    while not cola.vacia():
        estado = cola.suprimir()
        peldanos_restantes, camino = estado
        
        if peldanos_restantes == 0:
            soluciones.append(camino)
        elif peldanos_restantes > 0:
            #simulamos la resurcion: probamos con un paso de 1 y uno de 2
            cola.insertar((peldanos_restantes -1, camino + [1]))
            cola.insertar((peldanos_restantes -2, camino + [2]))
    return soluciones

if __name__ == '__main__':
    n = 4
    print(f"Formas de subir {n} peldaños:")
    for forma in formas(n):
        print(forma)