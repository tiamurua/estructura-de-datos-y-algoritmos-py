from random import randint
from claseColaEnlazada import colaEnlazada as cola

""" Realice un programa  que simule el comportamiento de un hospital, donde los pacientes acuden a sacar turnos para los consultorios 
externos en mesa de entradas  donde se toma la siguiente información: nombre, documento y
especialidad (Ginecología, Clínica médica, Oftalmología, Pediatría) con un tiempo promedio de atención de 2 minutos. 
Dependiendo de la especialidad se le indica el numero de  consultorio en que será atendido. 
El tiempo promedio de atención del médico es de 20'. Considerando que la frecuencia de llegada de los pacientes al hospital 
es de 1 por minutos  aproximadamente; que en cada especialidad se atiende un máximo de 10 pacientes y
los turnos solamente se dan de 7 a 8 de la mañana.     
Se pide a) calcular el tiempo promedio de espera en la cola de turnos.
        b) tiempo promedio de espera de los pacientes en cada especialidad.
        c) cantidad de personas que no pudieron obtener turnos.
Nota: considere el tiempo de simulación de 4 horas
"""
class paciente(object):
        __tiempoLlegada=0
        __nombre=""
        __apellido=""

        def __init__(self,nombre,apellido,tiempo):
                self.__nombre=nombre
                self.__apellido=apellido
                self.__tiempoLlegada
        
        def setTiempoLlegada(self,tiempo):
                self.__tiempoLlegada=tiempo
        
        def getTiempoLlegada(self):
                return self.__tiempoLlegada
        def getNombre(self):
                return self.__apellido+", "+self.__nombre
        def __str__(self) -> str:
             return str(self.__tiempoLlegada)


MAX__TIMESIMULATION=240 #4*60m

if __name__ == "__main__":
    cons1=cola(5) #CONSULTORIOS
    cons2=cola(5)
    cons3=cola(5)
    cons4=cola(5)
    medic1=0    #MEDICOS
    medic2=0
    medic3=0
    medic4=0

    #CONTADORES
    pacientesSinTurnos=0

    tiempoEsperaTurnos=0
    pacientesConTurnos=0

    tiempoEsperaCons1=0
    pacientesCons1=0
    tiempoEsperaCons2=0
    pacientesCons2=0
    tiempoEsperaCons3=0
    pacientesCons3=0
    tiempoEsperaCons4=0
    pacientesCons4=0

    #MESA ENTRADA
    colaEspera=cola(20)
    secr=0

    reloj=0 

    while(reloj<MAX__TIMESIMULATION): #LOOP SIMULACION

        if reloj<=60 and randint(0,1):     #LLEGADA DE CLIENTES DE 7 a 8, CLINICA EMPIEZA A LAS 7:00  reloj<=60
            print("NUEVO PACIENTE: ")
            aux= paciente(input("Nombre: "), input("Apellido: "),reloj)
            if colaEspera.insertar(aux)==None:
                print("No se pudo atender al paciente")
                pacientesSinTurnos+=1

        #SECRETARIO
        if secr!=0: 
            if secr<2: 
                secr+=1 #El secretario continua su tiempo de atencion
            else: #El secretario termino su tiempo de atencion y deriva al paciente al consultorio correspondiente
                area=0 
                while area not in range(1,5):
                    area=int(input("{}, A que especialista viene? (Ginecología->1, Clínica médica->2, Oftalmología->3, Pediatría->4): ".format(auxCli.getNombre())))
                auxCons="cons"+str(area)
                auxCli.setTiempoLlegada(reloj);
                eval(auxCons).insertar(auxCli)
                pacientesConTurnos+=1
                secr=0
        else: #Si el secretario esta libre
            if not(colaEspera.vacio()): #Si quedan clientes esperando
                auxCli = colaEspera.suprimir()
                tiempoEsperaTurnos+=reloj-auxCli.getTiempoLlegada()
                secr=1
        #FIN SECRETARIO

        #MEDICOS
        for i in range(1,5): #Ciclo para recorrer y actualizar los consultorios medicos y sus variables
            #Utilizo el indice i para recorrer los diferentes nombres de variables y la funcion exec y eval para ejecutar cadenas con expresiones
            auxMedic=eval("medic"+str(i)) #tiempo de atencion del medico
            if auxMedic:
                if auxMedic<20: 
                    exec("medic"+str(i)+"+=1")
                else: 
                    exec("medic"+str(i)+"=0")
            else: 
                colaCons=eval("cons"+str(i)) #Recuperar cola de espera al consultorio del medico
                if not(colaCons.vacio()): #Si hay gente, atender y contar el tiempo de espera
                    auxPaciente=colaCons.suprimir()
                    exec("tiempoEsperaCons"+str(i)+"+=(reloj-auxPaciente.getTiempoLlegada())")
                    exec("pacientesCons"+str(i)+"+=1")
                    exec("medic"+str(i)+"+=1")
        #CLIENTE
        reloj+=1
        print("--------------------\nTiempo: {}  Secretario: {} Cola de espera: {}\n"
        "Cola medico 1: {}, {}           |Cola medico 2: {}, {}\nCola medico 3: {}, {},           |Cola medico 4: {}, {}, \
        \n--------------------"
        .format(reloj, secr,colaEspera.__len__(),cons1.__len__(),medic1,cons2.__len__(),medic2,cons3.__len__(),medic3,cons4.__len__(),medic4))
        #FIN SIMULACION
    #TIEMPOS PROMEDIOS
    print("Tiempo promedio de espera de turnos: {:.0f}min".format(tiempoEsperaTurnos/pacientesConTurnos))
    for i in range(1,5): #Iteracion para recorrer y actualizar los consultorios medicos y sus variables
            print("Tiempo de espera promedio en consultorio {}: {:.0f}min "
            .format(i,eval("tiempoEsperaCons"+str(i)+"/"+"pacientesCons"+str(i))))
    #FIN TIEMPOS PROMEDIOS
    print("Cantidad de pacientes que no pudieron obtener turnos: ",pacientesSinTurnos) 