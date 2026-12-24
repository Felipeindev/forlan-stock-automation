
import csv
from datetime import date, datetime


def carregar_produtos():
    with open("produtos.csv", "r", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)
        return list(leitor)


def classificar_validade(dias_restantes):
    if dias_restantes <= 3:
        return "CRÍTICO"
    elif dias_restantes <= 15:
        return "ATENÇÃO"
    else:
        return "SEGURO"


def gerar_relatorio(produtos):
    produtos_atencao = []

    for produto in produtos:
        validade = datetime.strptime(
            produto["validade"], "%Y-%m-%d"
        ).date()

        dias_restantes = (validade - date.today()).days
        status = classificar_validade(dias_restantes)

        if status != "SEGURO":
            produtos_atencao.append({
                "nome": produto["nome"],
                "quantidade": produto["quantidade"],
                "validade": validade,
                "dias_restantes": dias_restantes,
                "status": status
            })

    return produtos_atencao


def salvar_relatorio(relatorio):
    with open("relatorio.txt", "w", encoding="utf-8") as arquivo:
        arquivo.write("FORLAN STOCK AUTOMATION\n")
        arquivo.write("RELATÓRIO DE ATENÇÃO\n")
        arquivo.write("-----------------------\n")

        if not relatorio:
            arquivo.write("Nenhum produto precisa de atenção.\n")

        for produto in relatorio:
            arquivo.write(f"Produto: {produto['nome']}\n")
            arquivo.write(f"Quantidade: {produto['quantidade']}\n")
            arquivo.write(f"Validade: {produto['validade']}\n")
            arquivo.write(f"Dias restantes: {produto['dias_restantes']}\n")
            arquivo.write(f"Status: {produto['status']}\n")
            arquivo.write("-----------------------\n")

        arquivo.write(
            f"Total de produtos que precisam de atenção: {len(relatorio)}\n"
        )


def main():
    produtos = carregar_produtos()
    relatorio = gerar_relatorio(produtos)

    print("FORLAN STOCK AUTOMATION")
    print("RELATÓRIO DE ATENÇÃO")
    print("-----------------------")

    if not relatorio:
        print("Nenhum produto precisa de atenção.")

    for produto in relatorio:
        print("Produto:", produto["nome"])
        print("Quantidade:", produto["quantidade"])
        print("Validade:", produto["validade"])
        print("Dias restantes:", produto["dias_restantes"])
        print("Status:", produto["status"])
        print("-----------------------")

    print("Total de produtos que precisam de atenção:", len(relatorio))

    salvar_relatorio(relatorio)
    print("\nRelatório salvo em relatorio.txt")


if __name__ == "__main__":
    main()

