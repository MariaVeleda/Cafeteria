from pessoa import Pessoa
class Clientes(Pessoa):
    def __init__(self, nome, cpf, telefone, email, historico_encomenda, data_cadastro):
        super.__init__(nome, cpf, telefone, email)
        self.historico_encomenda = historico_encomenda
        self.data_cadastro = data_cadastro


    
"""Herda de Pessoa e guarda os dados dos clientes."""