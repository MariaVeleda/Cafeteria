from cliente import Cliente
from pedido import Pedido
from encomendas import Encomendas
from produtospersonalizados import PedidoPersonalizado
from kitevento import KitEvento
from produtopronto import PedidoPronto
opcao = 0

clientes = []
pedidos = []
encomendas=[]
while opcao !=4:
    print("1 - Cadastrar cliente")
    print("2 - Escolher pedido")
    print("3 - Criar uma encomenda")
    print("4 - Sair")
    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:
        print("\n--- CADASTRAR CLIENTE ---")

        nome = input("Nome: ")
        cpf = int(input("CPF: "))
        telefone = int(input("Telefone: "))
        email = input ("email: ")

        novo_cliente = Cliente(nome, cpf, telefone, email)
        novo_cliente.definir_dados()

        Cliente.append(novo_cliente)

        print("Cliente cadastrado!") 

    elif opcao == 2:
        print("\n--- ESCOLHER PEDIDO ---")

        tipo_pedido = 0

        while tipo_pedido != 4:
            print("\n1 - Produto padrão")
            print("2 - Produto personalizado")
            print("3 - Kit festa")
            print("4 - Sair")

            tipo_pedido = int(input("Escolha uma opção: "))

            if tipo_pedido == 1:
                print("\n--- PRODUTO PADRÃO ---")

                if len(clientes) == 0:
                    print("Cadastre um cliente primeiro!")
                else:
                    print("Clientes cadastrados:")

                    for i, cliente in enumerate(clientes):
                        print(f"{i + 1} - {cliente.nome}")

                    escolha_cliente = int(input("Escolha o cliente: "))
                    cliente_escolhido = clientes[escolha_cliente - 1]

                    codigo_pedido = len(pedidos) + 1


            elif tipo_pedido == 2:
                
                print("\n--- PRODUTO PERSONALIZADO ---")

                if len(clientes) == 0:
                    print("Cadastre um cliente primeiro!")

                else:
                    print("Clientes cadastrados:")

                    for i, cliente in enumerate(clientes):
                        print(f"{i + 1} - {cliente.nome}")

                    escolha_cliente = int(input("Escolha o cliente: "))
                    cliente_escolhido = clientes[escolha_cliente - 1]

                    codigo_pedido = len(pedidos) + 1

                    novo_pedido = ProdutosPersonalizados(codigo_pedido, cliente_escolhido)

                    pedidos.append(novo_pedido)

                    print("Produto personalizado cadastrado!")
            elif tipo_pedido == 3:
                print("\n--- KIT FESTA ---")
                

                if len(clientes) == 0:
                    print("Cadastre um cliente primeiro!")

                else:
                    print("Clientes cadastrados:")

                    for i, cliente in enumerate(clientes):
                        print(f"{i + 1} - {cliente.nome}")

                    escolha_cliente = int(input("Escolha o cliente: "))
                    cliente_escolhido = clientes[escolha_cliente - 1]

                    preco_kit = float(input("Preço do kit: "))
                    quantidade = int(input("Quantidade de kits: "))

                    codigo_pedido = len(pedidos) + 1

                    novo_kit = KitEvento(codigo_pedido, cliente_escolhido, preco_kit,quantidade)

                    pedidos.append(novo_kit)

                    print("Kit festa cadastrado com sucesso!")
                    print(novo_kit.calcular_valor())
            elif tipo_pedido == 4:
                print("Voltando ao menu principal...")

            else:
                print("Opção inválida!")

    elif opcao == 3:
        print("\n--- CRIAR ENCOMENDA ---")

        if len(clientes) == 0:
            print("Cadastre um cliente primeiro!")

        else:
            for i in range(len(clientes)):
                print(f"{i + 1} - {clientes[i].nome}")

            escolha = int(input("Escolha o cliente: "))

            cliente_escolhido = clientes[escolha - 1]

            data = input("Data da encomenda: ")

            codigo = len(encomendas) + 1

            nova_encomenda = Encomendas(codigo, cliente_escolhido, data)

            encomendas.append(nova_encomenda)

            print("Encomenda criada com sucesso!")

    elif opcao == 4:
        print(" Saindo...")

    else:
        print("Opção inválida")
