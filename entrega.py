
from kmerror import KmError
class Entrega:
    def __init__(self, pedido, km):
        self.__pedido = pedido
        self.km = km
    @property
    def km(self):
        return self.__km
    @property
    def pedido(self):
        return self.__pedido
    @km.setter
    def km(self, novo_km):
        if novo_km<=0:
            raise KmError("A quilometragem não pode ser negativa")
        self.__km = novo_km
    def calcular_valor(self):
        pass
    def calcular_frete(self):
        return self.km * 0.5 + 5

