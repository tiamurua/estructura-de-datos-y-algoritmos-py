class Celda:
    __item: object
    __sig: object
    
    def __init__(self, item):
        self.__item = item
        self.__sig = None
        
    def getItem(self):
        return self.__item
    
    def getSiguiente(self):
        return self.__sig
    
    def setItem(self, xitem):
        self.__item = xitem
        
    def setSiguiente(self, xtope):
        self.__sig = xtope
