from produtos import Produtos
class Encomendas(Produtos):
    def __init__(self, nome, data):
        super().__init__(nome)

"""Armazena cliente, produtos, retirada, valor e situação."""