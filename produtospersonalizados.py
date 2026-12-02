from pedido import Pedido
from quantidadeinvalida import QuantidadeInvalida
class PedidoPersonalizado(Pedido):
    def __init__(self, codigo_pedido, cliente, preco_personalizado, quantidade):
        super().__init__(codigo_pedido, cliente)
        self.__preco_personalizado = preco_personalizado 
        self.__quantidade = None
        self.quantidade = quantidade
    @property
    def preco_personalizado(self):
        return self.__preco_personalizado
    @property
    def quantidade(self):
        return self.__quantidade
    @quantidade.setter
    def quantidade(self, nova_quant):
        if nova_quant <= 0:
            raise QuantidadeInvalida("A quantidade não pode ser menor ou igual a 0.") 
        self.__quantidade = nova_quant
    def desconto(self):
        if self.__preco_personalizado > 150:
            desconto = 0.2 * 150        
            return desconto
        else:
            return 0
    def calcular_valor(self):
         print(f"O valor final é: {(self.__quantidade * self.__preco_personalizado) - self.desconto()}")