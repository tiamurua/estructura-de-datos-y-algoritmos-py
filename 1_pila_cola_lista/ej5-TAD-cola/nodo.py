class Nodo:
    __item: int
    __sig: object
    
    def __init__(self, item):
        self.__item = item
        self.__sig = None
        
    def getItem(self):
        return self.__item
    
    def setItem(self, x):
        self.__item = x
        
    def getSig(self):
        return self.__sig
    
    def setSig(self, nodo):
        self.__sig = nodo
    