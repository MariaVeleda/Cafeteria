from pedido import Pedido
from quantidadeinvalida import QuantidadeInvalida
class PedidoPronto(Pedido):
    def __init__(self, codigo_pedido, cliente, preco_pronto, quantidade):
        super().__init__(codigo_pedido, cliente)
        self.__preco_pronto = preco_pronto 
        self.__quantidade = quantidade
    @property
    def preco_pronto(self):
        return self.__preco_pronto
    @property
    def quantidade(self):
        return self.__quantidade
    @quantidade.setter
    def quantidade(self, nova_quant):
        if nova_quant <= 0:
            raise QuantidadeInvalida("A quantidade não pode ser menor ou igual a 0.") 
        self.__quantidade = nova_quant
    @property
    def desconto(self):
        if self.__preco_pronto > 150:
            desconto = 0.2 * 150        
            return self.__preco_pronto - desconto 
    def calcular_valor(self):
        return (f"O valor final é: {(self.__quantidade * self.__preco_pronto) - self.desconto()}")
    