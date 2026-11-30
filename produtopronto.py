from pedido import Pedido
class PedidoPronto(Pedido):
    def __init__(self, codigo_pedido, cliente, preco_pronto):
        super().__init__(codigo_pedido, cliente)
        self.__preco_pronto = preco_pronto 
    @property
    def preco_pronto(self):
        return self.__preco_pronto
    @property
    def desconto(self):
        if self.__preco_pronto > 150:
            desconto = 0.2 * 150        
            return self.__preco_pronto - desconto 