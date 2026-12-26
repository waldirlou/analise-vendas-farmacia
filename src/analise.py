"""Análise de vendas de farmácia (dados sintéticos).

Lê data/vendas_farmacia.csv, calcula KPIs, gera gráficos em reports/
e exporta um resumo em Excel (reports/resumo_vendas.xlsx).
Também carrega os dados em SQLite e executa as consultas de sql/consultas.sql.
"""

import sqlite3
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
CSV = RAIZ / "data" / "vendas_farmacia.csv"
REPORTS = RAIZ / "reports"
SQL = RAIZ / "sql" / "consultas.sql"

plt.rcParams.update({"figure.figsize": (9, 4.8), "axes.grid": True,
                     "grid.alpha": 0.3, "font.size": 10})
COR = "#0f766e"


def carregar() -> pd.DataFrame:
    df = pd.read_csv(CSV, parse_dates=["data"])
    df["mes"] = df["data"].dt.to_period("M").astype(str)
    df["dia_semana"] = df["data"].dt.day_name()
    return df


def kpis(df: pd.DataFrame) -> dict:
    return {
        "receita_liquida": df["valor_liquido"].sum(),
        "lucro_bruto": df["lucro_bruto"].sum(),
        "n_vendas": len(df),
        "ticket_medio": df["valor_liquido"].mean(),
        "desconto_medio_pct": df["desconto_pct"].mean() * 100,
        "margem_realizada_pct": df["lucro_bruto"].sum() / df["valor_liquido"].sum() * 100,
    }


def grafico_receita_mensal(df: pd.DataFrame) -> None:
    mensal = df.groupby("mes")["valor_liquido"].sum()
    fig, ax = plt.subplots()
    mensal.plot(kind="bar", ax=ax, color=COR)
    ax.set_title("Receita líquida por mês (2026)")
    ax.set_xlabel("Mês")
    ax.set_ylabel("Receita líquida (R$)")
    plt.setp(ax.get_xticklabels(), rotation=45, ha="right")
    fig.tight_layout()
    fig.savefig(REPORTS / "receita_mensal.png", dpi=150)
    plt.close(fig)


def grafico_categorias(df: pd.DataFrame) -> None:
    cat = (df.groupby("categoria")["valor_liquido"].sum()
           .sort_values(ascending=True))
    fig, ax = plt.subplots()
    cat.plot(kind="barh", ax=ax, color=COR)
    ax.set_title("Receita líquida por categoria")
    ax.set_xlabel("Receita líquida (R$)")
    ax.set_ylabel("")
    fig.tight_layout()
    fig.savefig(REPORTS / "receita_categorias.png", dpi=150)
    plt.close(fig)


def grafico_canais(df: pd.DataFrame) -> None:
    canal = df.groupby("canal").agg(
        receita=("valor_liquido", "sum"),
        ticket=("valor_liquido", "mean"),
    )
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.8))
    canal["receita"].plot(kind="bar", ax=axes[0], color=COR)
    axes[0].set_title("Receita por canal")
    axes[0].set_ylabel("Receita líquida (R$)")
    axes[0].set_xlabel("")
    canal["ticket"].plot(kind="bar", ax=axes[1], color="#f59e0b")
    axes[1].set_title("Ticket médio por canal")
    axes[1].set_ylabel("Ticket médio (R$)")
    axes[1].set_xlabel("")
    for ax in axes:
        plt.setp(ax.get_xticklabels(), rotation=20, ha="right")
    fig.tight_layout()
    fig.savefig(REPORTS / "canais.png", dpi=150)
    plt.close(fig)


def curva_abc(df: pd.DataFrame) -> pd.DataFrame:
    produtos = (df.groupby("produto")["valor_liquido"].sum()
                .sort_values(ascending=False).rename("receita").reset_index())
    produtos["participacao_pct"] = produtos["receita"] / produtos["receita"].sum() * 100
    produtos["acumulado_pct"] = produtos["participacao_pct"].cumsum()

    def classe(acumulado: float) -> str:
        if acumulado <= 80:
            return "A"
        if acumulado <= 95:
            return "B"
        return "C"

    produtos["classe_abc"] = produtos["acumulado_pct"].apply(classe)
    return produtos


def exportar_excel(df: pd.DataFrame, resumo: dict, abc: pd.DataFrame) -> None:
    mensal = (df.groupby("mes")
              .agg(receita=("valor_liquido", "sum"), vendas=("id_venda", "count"),
                   ticket_medio=("valor_liquido", "mean"))
              .round(2))
    categorias = (df.groupby("categoria")
                  .agg(receita=("valor_liquido", "sum"), lucro=("lucro_bruto", "sum"),
                       vendas=("id_venda", "count"))
                  .sort_values("receita", ascending=False).round(2))
    lojas = (df.groupby("loja")
             .agg(receita=("valor_liquido", "sum"), vendas=("id_venda", "count"),
                  ticket_medio=("valor_liquido", "mean"))
             .sort_values("receita", ascending=False).round(2))
    kpi_df = pd.DataFrame(
        {"indicador": list(resumo), "valor": [round(v, 2) for v in resumo.values()]}
    )
    with pd.ExcelWriter(REPORTS / "resumo_vendas.xlsx", engine="openpyxl") as writer:
        kpi_df.to_excel(writer, sheet_name="KPIs", index=False)
        mensal.to_excel(writer, sheet_name="Mensal")
        categorias.to_excel(writer, sheet_name="Categorias")
        lojas.to_excel(writer, sheet_name="Lojas")
        abc.round(2).to_excel(writer, sheet_name="Curva ABC", index=False)


def executar_sql(df: pd.DataFrame) -> None:
    """Executa as consultas de sql/consultas.sql sobre os dados em SQLite."""
    conexao = sqlite3.connect(":memory:")
    df.drop(columns=["mes", "dia_semana"]).to_sql("vendas", conexao, index=False)
    consultas = [c.strip() for c in SQL.read_text(encoding="utf-8").split(";")
                 if c.strip() and "SELECT" in c.upper()]
    for i, consulta in enumerate(consultas, start=1):
        titulo = consulta.splitlines()[0].replace("--", "").strip()
        resultado = pd.read_sql_query(consulta, conexao)
        print(f"\n[SQL {i}] {titulo}")
        print(resultado.to_string(index=False))
    conexao.close()


def main() -> None:
    REPORTS.mkdir(parents=True, exist_ok=True)
    df = carregar()
    resumo = kpis(df)

    print("=== KPIs ===")
    for nome, valor in resumo.items():
        print(f"{nome}: {valor:,.2f}")

    grafico_receita_mensal(df)
    grafico_categorias(df)
    grafico_canais(df)
    abc = curva_abc(df)
    exportar_excel(df, resumo, abc)
    executar_sql(df)
    print(f"\nGráficos e Excel gerados em {REPORTS}")


if __name__ == "__main__":
    main()
