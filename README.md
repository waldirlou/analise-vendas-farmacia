# Análise de Vendas de Farmácia

Projeto de análise de dados com **Python (Pandas e Matplotlib)**, **SQL** e **Excel**,
simulando o varejo farmacêutico: 12.000 vendas ao longo de 2026 (jan–nov),
em 6 lojas de Minas Gerais, 3 canais de venda e 6 categorias de produtos.

> ⚠️ Os dados são **sintéticos**, gerados por script com semente fixa para fins de
> estudo e portfólio. Nenhum dado real de empresa ou cliente é utilizado.

## Perguntas que o projeto responde

- Como a receita evolui mês a mês? Existe sazonalidade?
- Quais categorias e produtos concentram a receita (curva ABC)?
- Qual canal vende mais — loja física, delivery ou e-commerce? E o ticket médio?
- Qual o impacto do desconto na margem realizada?
- Quais lojas e formas de pagamento se destacam?

## Principais resultados

| Indicador | Valor |
|---|---|
| Receita líquida (jan–nov/2026) | R$ 1.028.391,73 |
| Lucro bruto | R$ 380.143,35 |
| Vendas analisadas | 12.000 |
| Ticket médio | R$ 85,70 |
| Margem realizada | 36,96% |
| Desconto médio | 4,29% |

- **Sazonalidade:** os meses de inverno (jun–ago) concentram as maiores receitas,
  com pico em junho (R$ 111.435,38), padrão típico do varejo farmacêutico.
- **Categorias:** Medicamentos lidera a receita (R$ 251.188,74), mas
  Beleza/Dermocosméticos e Vitaminas/Suplementos vêm logo atrás, com ticket
  mais alto e margem maior.
- **Curva ABC:** 16 dos 27 produtos (classe A) respondem por cerca de 79% da receita.
- **Canais:** a loja física concentra 58,7% da receita; delivery e e-commerce
  somam 41,3%, com ticket médio muito próximo ao da loja física.
- **Desconto x margem:** vendas sem desconto têm margem de 39,80%; com 20% de
  desconto, a margem cai para 24,30% — desconto acima de 10% corrói o resultado
  rapidamente.
- **Pagamentos:** cartão de crédito (41,88%) e Pix (32,46%) somam quase 3/4 das vendas.

## Gráficos

![Receita líquida por mês](reports/receita_mensal.png)

![Receita líquida por categoria](reports/receita_categorias.png)

![Receita e ticket médio por canal](reports/canais.png)

## Estrutura do projeto

```
analise-vendas-farmacia/
├── data/
│   └── vendas_farmacia.csv      # base sintética (12.000 vendas)
├── src/
│   ├── gerar_dados.py           # gera a base com semente fixa
│   └── analise.py               # KPIs, gráficos, Excel e execução das consultas SQL
├── sql/
│   └── consultas.sql            # consultas SQL da análise
├── reports/
│   ├── receita_mensal.png
│   ├── receita_categorias.png
│   ├── canais.png
│   └── resumo_vendas.xlsx       # KPIs, mensal, categorias, lojas e curva ABC
└── requirements.txt
```

## Como executar

```bash
pip install -r requirements.txt
python src/gerar_dados.py   # opcional: regenera a base
python src/analise.py       # gera gráficos, Excel e roda as consultas SQL
```

## Tecnologias

- Python · Pandas · NumPy · Matplotlib
- SQL (SQLite)
- Excel (OpenPyXL)

## Autor

**Waldir Borges Souza Louzada** — Analista de Suporte N1 na Digifarma,
estudante de Sistemas de Informação (7º período).
[LinkedIn](https://www.linkedin.com/in/waldir-borges-93789629b) ·
[GitHub](https://github.com/waldirlou)
