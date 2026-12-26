"""Gera uma base sintética de vendas de farmácia para fins de estudo.

Os dados são fictícios, gerados com semente fixa para reprodutibilidade.
Nenhum dado real de empresa ou cliente é utilizado.
"""

from pathlib import Path

import numpy as np
import pandas as pd

SEED = 42
N_VENDAS = 12_000
SAIDA = Path(__file__).resolve().parents[1] / "data" / "vendas_farmacia.csv"

CATEGORIAS = {
    "Medicamentos": (["Dipirona 500mg", "Paracetamol 750mg", "Ibuprofeno 400mg",
                      "Omeprazol 20mg", "Losartana 50mg"], 18, 65, 0.34),
    "Vitaminas e Suplementos": (["Vitamina C", "Vitamina D3", "Ômega 3",
                                 "Multivitamínico", "Colágeno"], 35, 140, 0.42),
    "Higiene Pessoal": (["Shampoo", "Sabonete líquido", "Creme dental",
                         "Desodorante", "Protetor solar FPS 50"], 12, 85, 0.38),
    "Beleza e Dermocosméticos": (["Hidratante facial", "Sérum vitamina C",
                                  "Protetor labial", "Água micelar"], 40, 180, 0.48),
    "Infantil": (["Fralda descartável", "Lenço umedecido", "Pomada para assaduras",
                  "Shampoo infantil"], 15, 95, 0.30),
    "Conveniência": (["Água mineral", "Barra de cereal", "Chocolate",
                      "Balas de hortelã"], 3, 18, 0.45),
}

LOJAS = ["Ipatinga - Centro", "Ipatinga - Canaã", "Timóteo", "Coronel Fabriciano",
         "Belo Horizonte - Savassi", "Belo Horizonte - Pampulha"]
PESOS_LOJAS = [0.24, 0.16, 0.13, 0.12, 0.21, 0.14]
CANAIS = ["Loja física", "Delivery", "E-commerce"]
PESOS_CANAIS = [0.58, 0.27, 0.15]
PAGAMENTOS = ["Cartão de crédito", "Pix", "Cartão de débito", "Dinheiro"]
PESOS_PAGAMENTOS = [0.42, 0.33, 0.17, 0.08]


def gerar() -> pd.DataFrame:
    rng = np.random.default_rng(SEED)

    # Datas ao longo de 2026 (jan-nov), com sazonalidade simples:
    # mais vendas no inverno (jun-ago) e no fim do ano (nov).
    dias = pd.date_range("2026-01-01", "2026-11-30", freq="D")
    pesos_dia = np.array([
        1.25 if d.month in (6, 7, 8) else 1.15 if d.month == 11 else 1.0
        for d in dias
    ])
    pesos_dia = pesos_dia / pesos_dia.sum()
    datas = rng.choice(dias, size=N_VENDAS, p=pesos_dia)

    nomes_categorias = list(CATEGORIAS)
    pesos_categorias = np.array([0.34, 0.16, 0.20, 0.12, 0.10, 0.08])
    categorias = rng.choice(nomes_categorias, size=N_VENDAS, p=pesos_categorias)

    produtos, precos, margens = [], [], []
    for categoria in categorias:
        lista, preco_min, preco_max, margem = CATEGORIAS[categoria]
        produtos.append(rng.choice(lista))
        precos.append(round(float(rng.uniform(preco_min, preco_max)), 2))
        margens.append(margem)

    quantidades = rng.choice([1, 2, 3, 4], size=N_VENDAS, p=[0.62, 0.24, 0.09, 0.05])
    descontos = rng.choice([0, 0.05, 0.10, 0.15, 0.20], size=N_VENDAS,
                           p=[0.55, 0.20, 0.14, 0.07, 0.04])

    df = pd.DataFrame({
        "id_venda": range(1, N_VENDAS + 1),
        "data": pd.to_datetime(datas).strftime("%Y-%m-%d"),
        "loja": rng.choice(LOJAS, size=N_VENDAS, p=PESOS_LOJAS),
        "canal": rng.choice(CANAIS, size=N_VENDAS, p=PESOS_CANAIS),
        "categoria": categorias,
        "produto": produtos,
        "quantidade": quantidades,
        "preco_unitario": precos,
        "desconto_pct": descontos,
        "forma_pagamento": rng.choice(PAGAMENTOS, size=N_VENDAS, p=PESOS_PAGAMENTOS),
        "margem_pct": margens,
    })

    df["valor_bruto"] = (df["quantidade"] * df["preco_unitario"]).round(2)
    df["valor_liquido"] = (df["valor_bruto"] * (1 - df["desconto_pct"])).round(2)
    custo = df["valor_bruto"] * (1 - df["margem_pct"])
    df["lucro_bruto"] = (df["valor_liquido"] - custo).round(2)

    return df.sort_values("data").reset_index(drop=True)


if __name__ == "__main__":
    dados = gerar()
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    dados.to_csv(SAIDA, index=False)
    print(f"{len(dados)} vendas geradas em {SAIDA}")
