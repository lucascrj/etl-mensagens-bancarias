import csv
from pathlib import Path

PASTA_DADOS = Path(__file__).parent / "dados"
ARQUIVO_ENTRADA = PASTA_DADOS / "clientes.csv"
ARQUIVO_SAIDA = PASTA_DADOS / "clientes_com_mensagens.csv"


def extrair(caminho):
    with open(caminho, encoding="utf-8-sig", newline="") as arquivo:
        return list(csv.DictReader(arquivo, delimiter=";"))


def gerar_mensagem(nome, saldo):
    primeiro_nome = nome.split()[0]

    if saldo < 500:
        return f"{primeiro_nome}, que tal começar sua reserva? Pequenos valores já fazem diferença."
    if saldo < 5000:
        return f"{primeiro_nome}, você já deu o primeiro passo! Conheça opções para sua reserva."
    return f"{primeiro_nome}, que tal conhecer opções para diversificar seus investimentos?"


def transformar(clientes):
    resultado = []

    for cliente in clientes:
        nome = cliente["nome"].strip()
        saldo = float(cliente["saldo"])
        resultado.append({
            **cliente,
            "nome": nome,
            "saldo": f"{saldo:.2f}",
            "mensagem": gerar_mensagem(nome, saldo),
        })

    return resultado


def carregar(clientes, caminho):
    colunas = ["id", "nome", "conta", "cartao", "saldo", "mensagem"]

    with open(caminho, "w", encoding="utf-8-sig", newline="") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=colunas, delimiter=";")
        escritor.writeheader()
        escritor.writerows(clientes)


def main():
    clientes = extrair(ARQUIVO_ENTRADA)
    clientes_transformados = transformar(clientes)
    carregar(clientes_transformados, ARQUIVO_SAIDA)

    for cliente in clientes_transformados:
        print(cliente["mensagem"])
    print(f"{len(clientes_transformados)} clientes processados.")


if __name__ == "__main__":
    main()
