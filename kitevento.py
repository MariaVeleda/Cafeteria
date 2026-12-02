from pedido import Pedido
from quantidadeinvalida import QuantidadeInvalida
class KitEvento(Pedido):
    def __init__(self, codigo_pedido, cliente, preco_kit, quantidade):
        super().__init__(codigo_pedido, cliente)
        self.__preco_kit = preco_kit 
        self.__quantidade = None
        self.quantidade = quantidade
    @property
    def preco_kit(self):
        return self.__preco_kit
    @property
    def quantidade(self):
        return self.__quantidade
    @quantidade.setter
    def quantidade(self, nova_quant):
        if nova_quant <= 0:
            raise QuantidadeInvalida("A quantidade não pode ser menor ou igual a 0.") 
        self.__quantidade = nova_quant
    def desconto(self):
        if self.__preco_kit > 2000:
            desconto = 0.05 * 2000        
            return desconto
        else:
            return 0
    def calcular_valor(self):
        return self.__quantidade * self.__preco_kit - self.desconto()    