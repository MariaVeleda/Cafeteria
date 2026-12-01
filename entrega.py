
from kmerror import KmError
class Entrega:
    def __init__(self,cliente,km):
        self.cliente = cliente
        self.km = km
    @property
    def km(self):
        return self.__km
    
    @km.setter
    def km(self, novo_km):
        if novo_km<=0:
            raise KmError("A quilometragem não pode ser negativa")
        self.__km = novo_km

        
    def calcular_frete(self):
        return self.km*0.5 + 5

