class Produtos:
    def __init__(self, nome ):
        self.nome= nome
        self.preco= 0
        self.quantidade= 0

    def cadastrar_produto(self, nome, preco, quant_total):
        if len(nome) >0 and preco >0 and quant_total >0:
            self.nome = nome
            self.preco = preco
            self.quantidade = quant_total
            print("Produto cadastrado com sucesso!")
        else: 
            raise ValueError (f"Algumas das informações está incorreta")

    def valor_total(self):
        return self.preco*self.quantidade

produto1 = Produtos("Café")

produto1.cadastrar_produto("Bolo", 20.00, 3)

print(produto1.nome)
print(produto1.valor_total())

"""Define os atributos e o cálculo de preço dos produtos."""
