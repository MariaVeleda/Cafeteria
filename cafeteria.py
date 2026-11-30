"""Gerencia clientes, produtos e encomendas."""
from cliente import Cliente
while opcao !=9:
    print("1 - Cadastrar cliente")
    print("2 - Escolher pedido")
    print("3 - Criar uma encomenda")
    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:
        print("\n--- CADASTRAR CLIENTE ---")

        nome = input("Nome: ")
        telefone = input("Telefone: ")

        novo_cliente = Cliente(nome, cpf, telefone, email)

        Cliente.append(novo_cliente)

        print("Cliente cadastrado!")