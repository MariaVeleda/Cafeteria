class Clientes:
    def __init__ (self,nome,telefone):
        self.nome= nome
        self.telefone = telefone

def cadastrar_cliente(self, cliente):
    if len(cliente) == 0:
        print("Nome inválido")
        raise ValueError (f"O nome {cliente} é inválido")
    else:
        self.nome = cliente
        print("Cliente cadastrado com sucesso!")

"""Herda de Pessoa e guarda os dados dos clientes."""