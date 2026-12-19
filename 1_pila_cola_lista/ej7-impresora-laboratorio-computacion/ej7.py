from random import randint

from classColaEnlazada import colaEnlazada as cola


"""Ejercicio Nº 7:
Una entidad bancaria que realiza el cobro de servicios, habilita una caja que atiende a una cola de clientes. 
Cada cliente avanza para realizar su pago cuando la caja está desocupada. 
Considerar que el tiempo de atención del cajero es de 5 minutos y la frecuencia de llegada de los clientes es de 2 minutos. 
Realizar un programa que simule esta realidad.
Obtener el tiempo máximo de espera de los clientes en la cola.
Nota: Ingresar el tiempo de atención de cajero y la frecuencia de llegada de los clientes a la cola.
"""

if __name__ == "__main__":
    tMax= 20#int(input("Ingrese el tiempo maximo de simulacion: "))
    fCli= 2#int(input("Ingrese el tiempo de llegada de clientes: "))
    colaEspera=cola(5)
    maxTEspera = 0 #Maximo tiempo de espera
    tEspera=0 #Tiempo de espera
    reloj=0
    cajeroOcupado=0
    while(reloj<tMax):
        #LLEGADA DE CLIENTES
        if reloj%fCli==0: colaEspera.insertar(reloj) #and randint(0,1)
        #FIN LLEGADA DE CLIENTES
        #CAJERO
        if cajeroOcupado: 
            if cajeroOcupado<5: cajeroOcupado+=1 #El cajero no llega a su tiempo de atencion
            else: cajeroOcupado=0#El cajero termino su tiempo de atencion
        else: #Si el cajero esta libre
            if not(colaEspera.vacio()): #Si quedan clientes esperando
                auxCli = colaEspera.suprimir()
                tEspera=reloj-auxCli
                if tEspera>maxTEspera: maxTEspera=tEspera
                cajeroOcupado=1
        #FIN CAJERO
        #CLIENTE
        reloj+=1
        print("-----------------------\nTiempo: {}  Cajero: {} \nCola: {}\n----------------------------\n".format(reloj, cajeroOcupado,colaEspera.recorrer()))
print("Tiempo de espera maximo: ", tEspera)
