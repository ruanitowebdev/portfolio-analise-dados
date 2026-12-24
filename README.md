# portfolio-analise-dados
Portfólio de análise de dados: dashboards em Power BI e relatórios automatizados em Excel (VBA e Power Query) com KPIs, metas, produtividade e financeiro. Dados fictícios ou públicos.

# 📊 Portfólio de Dados

Sou analista de dados com 1 ano de experiência em operações de telemarketing, criando relatórios financeiros, de produtividade e de KPIs em ambientes de alto volume de dados e metas diárias.

Neste repositório reúno projetos com **dados fictícios e públicos** que mostram como transformo planilhas soltas em relatórios claros e automatizados.

📩 **Contato:** [meu perfil no 99Freelas](https://www.99freelas.com.br/user/ruanito-amaral-mota) · [LinkedIn](https://www.linkedin.com/in/ruanito-amaral-mota-b74714221/)

---

## 🗂️ Projetos

| # | Projeto | Ferramentas | O que responde |
|---|---------|-------------|----------------|
| 1 | [Operação de Telemarketing](./01-operacao-telemarketing) | SQLite, SQL, Excel (VBA e Power Query), Power BI | volumetria de tentativas % conversão sobre contatos , canais de contato , faixa etária de contatos com resultado positivo e  cargos com maior fechamento de contratos? Como evolui a produtividade por equipe e por período? |
| 2 | [Comercial e Vendas](./02-comercial-vendas) | Power BI | Como as vendas evoluem filtros para maior analise e cruzamento eficiênte dos dados? |
| 3 | [Financeiro](./03-financeiro) | Excel (VBA e Power Query) | Qual a conversão por esforço / ligações? |

> 🖼️ *Adicione aqui um print de cada dashboard assim que estiverem prontos.*

<!-- ![Operação](./01-operacao-telemarketing/prints/dashboard.png) -->

---

## 🛠️ Ferramentas

- **Power BI:** modelagem de dados, medidas em DAX e dashboards
- **Excel:** automação com VBA e Power Query
- **SQL (SQLite):** modelagem, views de KPIs e consultas analíticas
- **Python:** geração da base fictícia de operação

---

## 🧱 Estrutura do repositório

```
portfolio-dados/
├── README.md
├── 01-operacao-telemarketing/
│   ├── README.md
│   ├── dados/        (gerar_base.py e banco SQLite)
│   ├── sql/          (schema, views e consultas)
│   ├── excel/        (planilha automatizada)
│   └── powerbi/      (dashboard e prints)
├── 02-comercial-vendas/
└── 03-financeiro/
```

---

## ▶️ Como reproduzir o projeto 1

1. Clone o repositório:
   ```bash
   git clone COLE-AQUI-A-URL-DO-REPOSITORIO
   cd portfolio-dados/01-operacao-telemarketing/dados
   ```
2. Gere a base fictícia (requer Python 3):
   ```bash
   python gerar_base.py
   ```
3. Abra o dashboard em `powerbi/` ou a planilha em `excel/`.

**Conexão com o banco:** o Power BI e o Excel acessam o SQLite via **driver ODBC**. Se preferir não instalar nada, o script também exporta as views em **CSV**, que podem ser importados diretamente.

---

## 📚 Fontes dos dados

- **Projeto 1:** base 100% fictícia, gerada por script, com cenários como operador abaixo da meta, queda no fim do mês e dia de pico.
- **Projeto 2:** `[nome da base, link e licença]`
- **Projeto 3:** `[nome da base, link e licença]`

Nenhum dado de empresa real ou de empregador é utilizado neste repositório.

---

## 💡 Excel ou Power BI?

- **Excel** é ideal para quem quer continuar na planilha, com relatórios automatizados e fechamento em poucos cliques.
- **Power BI** é ideal para quem quer um painel interativo, visual e compartilhável.

No projeto 1, a mesma necessidade foi entregue nas duas versões.

---

## 🤝 Vamos conversar?

Me conte o que você precisa acompanhar e eu te mostro, sem complicação, o melhor caminho.

📩 [Fale comigo no 99Freelas](https://www.99freelas.com.br/user/ruanito-amaral-mota)
