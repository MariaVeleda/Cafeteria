from clientecafeteria import ClienteCafeteria
from pedido import Pedido
from encomendas import Encomendas
from produtospersonalizados import PedidoPersonalizado
from kitevento import KitEvento
from produtopronto import PedidoPronto
from entrega import Entrega
opcao = 0

clientes = []
pedidos = []
encomendas=[]
while opcao !=6:
    print("1 - Cadastrar cliente")
    print("2 - Escolher pedido")
    print("3 - Criar uma encomenda")
    print("4 - Calcular frete")
    print("5 - Valor total + frete")
    print("6 - Sair")
    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:
        print("\n--- CADASTRAR CLIENTE ---")

        nome = input("Nome: ")
        cpf = int(input("CPF: "))
        telefone = input("Telefone: ")
        email = input ("email: ")

        novo_cliente = ClienteCafeteria(nome, cpf, telefone, email)
        novo_cliente.definir_dados()

        clientes.append(novo_cliente)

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

                    print("Produto adicionado")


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
                    preco_personalizado = float(input("Qual o preço do produto: "))
                    quantidade = int(input("Quantidade: "))
                    codigo_pedido = len(pedidos) + 1

                    novo_pedido = PedidoPersonalizado(codigo_pedido, cliente_escolhido,preco_personalizado, quantidade)

                    pedidos.append(novo_pedido)
                    novo_pedido.calcular_valor()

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
                    valor = novo_kit.calcular_valor()
                    print(f"Valor final: R$ {valor:.2f}")
                    print("Kit festa cadastrado com sucesso!")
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
        for i in range(len(clientes)):
            print(f"{i + 1} - {clientes[i].nome}")
        
        escolha = int(input("Escolha o cliente: "))
        
        cliente_escolhido = clientes[escolha - 1]
        distancia = float(input("Distância da entrega em km: "))

        entrega = Entrega(cliente_escolhido, distancia)

        print(f"O valor total do frete é: R$ {entrega.calcular_frete()}")

    elif opcao == 5:
        if len(clientes) == 0:
            print("Cadastre um cliente primeiro!")
        else:
            for i in range(len(clientes)):
                print(f"{i + 1} - {clientes[i].nome}")

            escolha = int(input("Escolha o cliente: "))
            cliente_escolhido = clientes[escolha - 1]

            valor_total_pedidos = 0

            for pedido in pedidos:
                if pedido.cliente == cliente_escolhido:
                    valor_total_pedidos += pedido.calcular_valor()

            entrega = Entrega(cliente_escolhido, distancia)
            frete = entrega.calcular_frete()

            total = valor_total_pedidos + frete

            print("\n--- VALOR TOTAL ---")
            print(f"Cliente: {cliente_escolhido.nome}")
            print(f"Pedidos: R$ {valor_total_pedidos:.2f}")
            print(f"Frete: R$ {frete:.2f}")
            print(f"Total com frete: R$ {total:.2f}")   

    elif opcao == 6:
        print("Obrigada, volte sempre! \u2665")

    else:
        print("Opção inválida")
