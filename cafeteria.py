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
                    preco_pronto = float(input("Qual o preço do produto: "))
                    quantidade = int(input("Quantidade: "))
                    codigo_pedido = len(pedidos) + 1
                    novo_produto_padrao = PedidoPronto(codigo_pedido, cliente_escolhido, preco_pronto, quantidade)
                    novo_produto_padrao.calcular_valor()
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

                    novo_pedido = PedidoPersonalizado(codigo_pedido, cliente_escolhido, preco_personalizado, quantidade)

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

                    novo_kit = KitEvento(codigo_pedido, cliente_escolhido, preco_kit, quantidade)

                    pedidos.append(novo_kit)
                    print(f"O valor total é: {novo_kit.calcular_valor()}")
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
        entregas.append(entrega)
        print(f"O valor total do frete é: R$ {entrega.calcular_frete()}")

    elif opcao == 5:
        if len(clientes) == 0:
            print("Cadastre um cliente primeiro!")

        elif len(pedidos) == 0:
            print("Cadastre um pedido primeiro!")

        else:
            print("Clientes cadastrados:")

            for i, cliente in enumerate(clientes):
                print(f"{i + 1} - {cliente.nome}")

            escolha_cliente = int(input("Escolha o cliente: "))

            cliente_escolhido = clientes[escolha_cliente - 1]

            print("Pedidos cadastrados:")

            for i, pedido in enumerate(pedidos):
               print(f"{i + 1} - {pedido.cliente.nome}")

            escolha_pedido = int(input("Escolha o pedido: "))
            pedido_escolhido = pedidos[escolha_pedido - 1]
            for entrega in entregas:
                if entrega.pedido == pedido_escolhido:
                    preco_total = pedido_escolhido.calcular_valor()
                    frete = entrega.calcular_frete()

            km = float(input("Digite a distância em km: "))

            entrega = Entrega(pedido_escolhido, km)

            preco_total = pedido_escolhido.calcular_valor()
            frete = entrega.calcular_frete()

            print(f"Valor do pedido: R$ {preco_total}")
            print(f"Valor do frete: R$ {frete}")
            print(f"Valor final: R$ {preco_total + frete}")
            print("Kit festa cadastrado com sucesso!")
    elif opcao == 6:
        print("Obrigada, volte sempre! \u2665")

    else:
        print("Opção inválida")
