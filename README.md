# ETL de Mensagens Bancárias

Pipeline ETL em Python que lê clientes de um CSV, gera mensagens
personalizadas de acordo com o saldo e grava o resultado em outro CSV.

Projeto inspirado no desafio de ETL da DIO (Santander Dev Week).
Esta versão usa arquivos CSV no lugar da API e regras em Python
no lugar da IA. Todos os dados são fictícios.

## Fluxo

1. **Extract:** lê `dados/clientes.csv`.
2. **Transform:** converte o saldo e gera uma mensagem por cliente.
3. **Load:** grava `dados/clientes_com_mensagens.csv`.

## Regras das mensagens

| Saldo | Tema |
|---|---|
| Menor que 500 | Começar uma reserva |
| De 500 até menos de 5000 | Opções para a reserva |
| A partir de 5000 | Diversificação |

As mensagens são ilustrativas e não são recomendações financeiras.

## Como executar

Requer Python 3, sem bibliotecas externas.

```bash
python etl.py
```

## Próximas melhorias

- Gerar as mensagens com IA.
- Tratar linhas com dados inválidos.
- Adicionar testes automatizados.
