# 📞 Análise de Campanhas de Telemarketing Bancário

Projeto de portfólio que leva uma base de **45.211 registros** do Excel até um banco SQLite com **Python** e entrega a análise em duas versões: **Excel** e **Power BI**.

## 🎯 Objetivo

Demonstrar, em um fluxo completo, conhecimentos em **Python, SQL, Excel e Power BI**, respondendo perguntas como:

- Qual é a taxa de conversão da campanha?
- Quais canais de contato, profissões e faixas etárias geram mais contratos?
- Como o perfil do cliente (estado civil, escolaridade, empréstimo) se relaciona com o resultado?

## 🔄 Fluxo do projeto

```mermaid
flowchart LR
    A[Excel<br>base original] -->|Python + pandas| B[(SQLite)]
    B -->|ODBC + Power Query| C[Relatório em Excel]
    B -->|ODBC| D[Dashboard em Power BI]
```

## 🛠️ O que foi aplicado

| Ferramenta | Aplicação |
|---|---|
| **Python** | Leitura e carga dos dados com pandas, classe própria para o banco, caminhos com `pathlib` e logs |
| **SQL (SQLite)** | Criação da tabela com tipos definidos e armazenamento da base analítica |
| **Excel** | Power Query, tabelas dinâmicas, gráficos e macro VBA para atualizar o relatório |
| **Power BI** | Conexão ODBC, medidas em DAX, coluna calculada, segmentações, indicadores e navegação por botões (formato `.pbip`) |

## 📈 Principais resultados

A campanha fechou **5.289 contratos**, uma conversão de **11,7%**.

| Recorte | Destaque |
|---|---|
| Canal de contato | Celular: 14,9% de conversão e o maior volume de contratos (4.369) |
| Profissão | `management` lidera em contratos (1.301); `retired` se destaca em conversão (22,8%) |
| Faixa etária | 35+ tem mais contratos (3.309); 18 a 24 anos converte melhor (25,6%) |

> Os resultados são descritivos e não indicam, por si só, relação de causa e efeito.

## 🔎 Consulta SQL de exemplo

```sql
SELECT contact                                  AS canal,
       COUNT(*)                                 AS registros,
       SUM(y = 'yes')                           AS contratos,
       ROUND(100.0 * AVG(y = 'yes'), 1)         AS conversao_pct
FROM Bankin_call_data
GROUP BY contact
ORDER BY contratos DESC;
```

## 🧱 Estrutura do repositório

```
portfolio-analise-dados/
├── main.py                  # carrega a base no SQLite
├── BaseAnalitica.db         # banco já carregado
├── pyproject.toml / uv.lock # dependências
├── Callcenter/
│   ├── dataset/             # base original e dicionário de dados
│   ├── dbsql/               # classe do banco, carga e notebook de testes
│   ├── report Excel/        # relatório .xlsx e versão .xlsm com macro
│   └── report BI/           # projeto Power BI (.pbip)
├── layouts/                 # fundos e capa dos relatórios
└── src/analise_de_dados/    # pacote inicial do projeto
```

## ▶️ Como reproduzir

**Pré-requisitos:** Python 3.14+, [uv](https://docs.astral.sh/uv/), Excel e Power BI Desktop (Windows) e um driver ODBC para SQLite.

1. Clone o repositório:
   ```bash
   git clone https://github.com/ruanitowebdev/portfolio-analise-dados.git
   cd portfolio-analise-dados
   uv sync
   ```
2. O banco `BaseAnalitica.db` já vem pronto. Para recriá-lo, **apague o arquivo antes** (a carga acrescenta linhas e duplicaria os dados) e execute, na raiz do projeto:
   ```bash
   uv run main.py
   ```
3. No Windows, crie uma fonte de dados ODBC (DSN) chamada `banking call data`, apontando para `BaseAnalitica.db`.
4. Abra o relatório desejado:
   - **Excel:** [`Callcenter/report Excel/`](./Callcenter/report%20Excel). Na versão `.xlsm`, habilite as macros e use `Atualizar_relatorio`.
   - **Power BI:** [`Callcenter/report BI/Baking_call_Reports.pbip`](./Callcenter/report%20BI/Baking_call_Reports.pbip), e clique em **Atualizar**.

## 📚 Fonte dos dados

[Bank Marketing, UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/222/bank+marketing): campanhas telefônicas de um banco português (2008 a 2010), dados públicos sob licença **CC BY 4.0**.

Moro, S., Rita, P., & Cortez, P. (2014). *Bank Marketing* [Dataset]. https://doi.org/10.24432/C5K306

O dicionário das colunas está em [`Callcenter/dataset/README.md`](./Callcenter/dataset/README.md).

## 👤 Autor

**Ruanito Amaral Mota**, analista de dados com 1 ano de experiência em operações de telemarketing, com relatórios financeiros, de produtividade e de KPIs.

📩 [LinkedIn](https://www.linkedin.com/in/ruanito-amaral-mota-b74714221/) · [99Freelas](https://www.99freelas.com.br/user/ruanito-amaral-mota)
