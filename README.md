# F1 Regulation Changes & Competitiveness (2000–2026)

**Do major regulation changes make Formula 1 more competitive?**
Short answer: **not consistently. Rule changes reshuffle who dominates — the front-running team changed in 3 of the 5 changes — but they rarely make the championship more balanced.**

🇵🇹 [Versão em português](#-versão-em-português)

## Key findings

1. **No consistent effect on balance.** Comparing the 2 seasons before and after each change, competitive balance fell clearly in 2014 (−1.11 entropy) and 2022 (−0.68), rose in 2017 (+0.87, partly regression to the mean after 2015–16) and barely moved in 2009 and 2026.
2. **Dominance can be immediate.** Only 2014 (Mercedes) and 2022 (Red Bull) produced a dominant team (>60% of wins) in the very first season under every threshold tested (≥55%, >60%, ≥65%).
3. **Engine changes look more dominance-prone, but the evidence is thin.** Average dominance in the first 2 seasons: 0.75 (engine) vs 0.63 (aero) — driven mostly by 2014–15.
4. **2026 did not repeat 2014.** 6 different winners and a 57% top-team win share, versus 3 winners and 84% in 2014.

## Data & method

- **Source:** [Jolpica-F1 API](https://github.com/jolpica/jolpica-f1) (successor to Ergast) — race results, sprints, 526 races, 2000–2026.
- **Regulation eras:** 2009, 2014, 2017, 2022, 2026 (`data/raw/regulations.csv`).
- **Metrics per season:** dominance index (top team's share of wins), Shannon entropy of wins by team (raw and normalised 0–1), points concentration, champion–runner-up gap (% of champion's points).
- **Robustness:** deterministic tie-breaks, official adjustments (McLaren 2007 excluded, Racing Point 2020 −15), sensitivity analysis on the dominance threshold, 1- and 2-season windows.
- All decisions are logged in [`docs/decisoes.md`](docs/decisoes.md).

**Limitations:** only 5 regulation changes (patterns, not statistical proof); 2026 has a single season; dominance uses wins only.

## Project structure

```
data/raw/          API data as CSV + regulations.csv
data/processed/    metrics for Power BI
src/               extract_jolpica.py (data collection)
notebooks/         02_metricas (metrics), 03_analise (analysis)
dashboard/         Power BI report + backgrounds
docs/              scope, decision log, backlog
```

## Reproduce

```bash
python -m venv .venv
.venv\Scripts\activate            # Windows
pip install -r requirements.txt
python src/extract_jolpica.py     # optional: raw CSVs are already in data/raw
```
Then run `notebooks/02_metricas.ipynb` and `notebooks/03_analise.ipynb`, and open `dashboard/f1_regulations_dashboard.pbix`.

**Tools:** Python (requests, pandas) · Jupyter · Power BI

---

## 🇵🇹 Versão em português

**As grandes mudanças de regulamento tornam a F1 mais competitiva?**
Resposta curta: **não de forma consistente. As mudanças trocam quem domina — a equipa da frente mudou em 3 das 5 mudanças — mas raramente tornam o campeonato mais equilibrado.**

- Dados de 2000 a 2026 (526 corridas) recolhidos da API Jolpica-F1.
- Métricas por época: índice de domínio, entropia de Shannon, concentração de pontos e diferença campeão–vice.
- 2014 e 2022 são os únicos casos com uma equipa dominante logo no 1.º ano, qualquer que seja o limiar usado.
- 2026 não repetiu 2014: 6 vencedores diferentes, contra 3.
- Notebooks e documentação interna estão em português; o dashboard está em inglês.

**Autor:** Lucas Rocha
