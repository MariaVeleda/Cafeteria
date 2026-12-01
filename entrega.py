from cliente import Cliente
from enderecoerror import EnderecoError
from kmerror import KmError
class Entrega(Cliente):
    def __init__(self, cliente, endereco, km):
        super().__init__(cliente)
        self.__km = None
        self.km = km
        self.__endereco = None
        self.endereco = endereco 
    @property
    def km(self):
        return self.__km
    @property
    def endereco(self):
        return self.__endereco
    @property
    def calcular_frete(self):
        return self.km*0.5 + 5
    @endereco.setter
    def endereco(self, novo_end):
        if len(novo_end) <= 0:
            raise EnderecoError("Endereço não adicionado")
        self.__endereco = novo_end
    @km.setter
    def km(self, novo_km):
        if novo_km<=0:
            raise KmError("A quilometragem não pode ser negativa")
        self.__km = novo_km
    def definir_dados(self):
        print(f"Endereço incluído no cadastro: {self.__endereco}.")