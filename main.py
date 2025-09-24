produtos = {}
historico = []

LIMITE_CRITICO = 3

print("=== CONTROLE DE ESTOQUE ===")

while True:
    print("\nLogin:")
    print("1 - Gerente")
    print("2 - Colaborador")
    tipo = input("Escolha: ")
    if tipo in ['1', '2']:
        break
    else:
        print("Opção inválida! Escolha novamente.")

if tipo == '1':
    perfil = "Gerente"
else:
    perfil = "Colaborador"

print(f"\nBem-vindo, {perfil}!")

while True:
    print("\n--- MENU ---")
    if perfil == "Gerente":
        print("1 - Ver produtos")
        print("2 - Adicionar produto (somar no estoque)")
        print("3 - Remover produto")
        print("4 - Atualizar estoque (valor exato)")
        print("5 - Relatório")
        print("6 - Histórico de ações")
        print("0 - Sair")
    else:
        print("1 - Ver produtos")
        print("2 - Adicionar produto (somar no estoque)")
        print("4 - Atualizar estoque (valor exato)")
        print("0 - Sair")
    
    opcao = input("Escolha: ")

    if opcao == '1':
        if not produtos:
            print("Nenhum produto cadastrado!")
        else:
            print("\n--- PRODUTOS CADASTRADOS ---")
            for nome, qtd in produtos.items():
                if qtd == 0:
                    status = "ZERADO"
                elif qtd <= LIMITE_CRITICO:
                    status = "CRÍTICO"
                else:
                    status = "OK"
                print(f"{nome} -> {qtd} unidades [{status}]")

    elif opcao == '2':
        nome = input("Nome do produto: ")
        qtd = int(input("Quantidade para adicionar: "))
        if nome in produtos:
            produtos[nome] += qtd
            print(f"{nome} atualizado! Estoque: {produtos[nome]}")
            historico.append(f"Somou {qtd} em {nome}, novo estoque: {produtos[nome]}")
        else:
            produtos[nome] = qtd
            print(f"{nome} adicionado! Estoque: {produtos[nome]}")
            historico.append(f"Adicionado {nome} com {qtd} unidades")

    elif opcao == '4':
        if not produtos:
            print("Nenhum produto cadastrado!")
        else:
            nome = input("Nome do produto: ")
            if nome in produtos:
                nova_qtd = int(input("Nova quantidade: "))
                produtos[nome] = nova_qtd
                print(f"Estoque de {nome} atualizado para {nova_qtd}")
                historico.append(f"Estoque de {nome} alterado para {nova_qtd}")
            else:
                print("Produto não encontrado!")

    elif perfil == "Gerente" and opcao == '3':
        if not produtos:
            print("Nenhum produto para remover!")
        else:
            nome = input("Nome do produto: ")
            if nome in produtos:
                del produtos[nome]
                print(f"{nome} removido!")
                historico.append(f"Removeu {nome} do estoque")
            else:
                print("Produto não encontrado!")

    elif perfil == "Gerente" and opcao == '5':
        print("\n=== RELATÓRIO DE ESTOQUE ===")
        if not produtos:
            print("Sem dados para relatório.")
        else:
            total_itens = len(produtos)
            total_unidades = sum(produtos.values())
            
            print("\n--- LISTA COMPLETA ---")
            for nome, qtd in produtos.items():
                status = "OK"
                if qtd == 0:
                    status = "ZERADO"
                elif qtd <= LIMITE_CRITICO:
                    status = "CRÍTICO"
                print(f"{nome}: {qtd} unidades [{status}]")
            
            print("\nResumo:")
            print(f"Total de itens diferentes: {total_itens}")
            print(f"Total de unidades: {total_unidades}")

    elif perfil == "Gerente" and opcao == '6':
        print("\n=== HISTÓRICO DE AÇÕES ===")
        if not historico:
            print("Nenhuma ação registrada.")
        else:
            for h in historico:
                print("-", h)

    elif opcao == '0':
        print("Saindo...")
        break

    elif perfil == "Colaborador" and opcao not in ['1', '2', '4', '0']:
        print("Acesso negado! Essa função é exclusiva do Gerente.")
    
    elif perfil == "Gerente" and opcao not in ['0','1','2','3','4','5','6']:
        print("Opção inválida!")