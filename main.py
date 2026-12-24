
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


if __name__ == "__main__":
    main()

