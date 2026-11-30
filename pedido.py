from abc import ABC, abstractmethod
class Pedido(ABC):
    def __init__(self, codigo_pedido, cliente):
        self.__cliente = cliente
        self.__codigo_pedido = codigo_pedido
    @property
    def cliente(self):
        return self.__cliente
    @property
    def codigo_pedido(self):
        return self.__codigo_pedido 
    @abstractmethod
    def cadastrar_pedido(self):
        pass

"""Define os atributos e o cálculo de preço dos produtos."""
