
import csv
from datetime import date, datetime


def carregar_produtos():
    with open("produtos.csv", "r", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)
        produtos = list(leitor)

    return produtos


def classificar_validade(dias_restantes):
    if dias_restantes <= 3:
        return "CRÍTICO"
    elif dias_restantes <= 15:
        return "ATENÇÃO"
    else:
        return "SEGURO"


def main():
    produtos = carregar_produtos()

    print("FORLAN STOCK AUTOMATION")
    print("-----------------------")

    for produto in produtos:
        validade = datetime.strptime(
            produto["validade"], "%Y-%m-%d"
        ).date()

        dias_restantes = (validade - date.today()).days
        status = classificar_validade(dias_restantes)

        print("Produto:", produto["nome"])
        print("Quantidade:", produto["quantidade"])
        print("Validade:", validade)
        print("Dias restantes:", dias_restantes)
        print("Status:", status)
        print("-----------------------")


if __name__ == "__main__":
    main()
