from datetime import datetime
from servicos import (
    cadastrar_transacao,
    listar_transacoes,
    excluir_transacao,
    obter_resumo
)

def moeda(valor):
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

def ler_valor():
    while True:
        try:
            valor = float(input("Valor: R$ ").replace(",", "."))
            if valor <= 0:
                print("O valor deve ser maior que zero.")
                continue
            return valor
        except ValueError:
            print("Digite um valor válido.")

def cadastrar():
    print("\n--- Nova transação ---")
    descricao = input("Descrição: ").strip()
    categoria = input("Categoria: ").strip()

    if not descricao or not categoria:
        print("Descrição e categoria são obrigatórias.")
        return

    print("1 - Entrada")
    print("2 - Saída")
    opcao = input("Tipo: ").strip()

    if opcao == "1":
        tipo = "entrada"
    elif opcao == "2":
        tipo = "saida"
    else:
        print("Opção inválida.")
        return

    valor = ler_valor()
    cadastrar_transacao(descricao, valor, tipo, categoria)
    print("Transação cadastrada com sucesso!")

def listar():
    print("\n--- Transações ---")
    transacoes = listar_transacoes()

    if not transacoes:
        print("Nenhuma transação cadastrada.")
        return

    print(f"{'ID':<5}{'Descrição':<25}{'Valor':<15}{'Tipo':<10}{'Categoria':<18}{'Data'}")
    print("-" * 85)

    for id_, descricao, valor, tipo, categoria, data in transacoes:
        print(
            f"{id_:<5}{descricao[:23]:<25}{moeda(valor):<15}"
            f"{tipo:<10}{categoria[:16]:<18}{data}"
        )

def resumo():
    entradas, saidas, saldo = obter_resumo()

    print("\n--- Resumo financeiro ---")
    print(f"Total de entradas: {moeda(entradas)}")
    print(f"Total de saídas:   {moeda(saidas)}")
    print(f"Saldo atual:       {moeda(saldo)}")

    if saldo > 0:
        print("Situação: saldo positivo")
    elif saldo < 0:
        print("Situação: saldo negativo")
    else:
        print("Situação: saldo zerado")

def excluir():
    listar()
    try:
        id_transacao = int(input("\nDigite o ID que deseja excluir: "))
    except ValueError:
        print("ID inválido.")
        return

    if excluir_transacao(id_transacao):
        print("Transação excluída com sucesso!")
    else:
        print("Transação não encontrada.")

def executar_menu():
    while True:
        print("\n" + "=" * 45)
        print("       CONTROLE FINANCEIRO")
        print("=" * 45)
        print("1 - Cadastrar transação")
        print("2 - Listar transações")
        print("3 - Ver resumo financeiro")
        print("4 - Excluir transação")
        print("0 - Sair")

        opcao = input("\nEscolha uma opção: ").strip()

        if opcao == "1":
            cadastrar()
        elif opcao == "2":
            listar()
        elif opcao == "3":
            resumo()
        elif opcao == "4":
            excluir()
        elif opcao == "0":
            print("Até logo!")
            break
        else:
            print("Opção inválida.")
