from pedido import Pedido
class Encomendas(Pedido):
    def __init__(self, codigo_pedido, cliente, data):
        super().__init__(codigo_pedido, cliente)
        self.__data = data
    @property
    def data(self):
        return self.__data    
    def definir_dados(self):
        print(f"Endereço incluído no cadastro: {self.__data}.")

    def calcular_valor(self):
        pass