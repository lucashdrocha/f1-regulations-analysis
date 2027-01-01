# F1 Regulation Changes & Competitiveness (2000–2026)

**Do major regulation changes make Formula 1 more competitive?**
Short answer: **not consistently. Rule changes often reshuffle who leads, but they don't reliably make the championship more balanced.** The team with the most wins changed in 3 of 5 regulation-change seasons (60%), against 5 of 21 other seasons (24%).

🇵🇹 [Versão em português](#-versão-em-português)

![Overview page: dominance by season and competitive balance by era](images/01_overview.png)

📄 [Full dashboard as PDF](dashboard/f1_regulations_dashboard.pdf)

## Key findings

1. **No consistent effect on balance.** Comparing the 2 seasons before and after each change, competitive balance fell clearly in 2014 (−1.11 entropy) and 2022 (−0.68), rose in 2017 (+0.87, partly regression to the mean after 2015–16) and barely moved in 2009 and 2026.
2. **Dominance can be immediate.** Only 2014 (Mercedes) and 2022 (Red Bull) produced a dominant team (>60% of wins) in the very first season under every threshold tested (≥55%, >60%, ≥65%).
3. **Engine changes look more dominance-prone, but the evidence is thin.** Average dominance in the first 2 seasons: 0.75 (engine) vs 0.63 (aero) — driven mostly by 2014–15.
4. **2026 did not repeat 2014.** 6 different winners and a 57% top-team win share, versus 3 winners and 84% in 2014.
5. **Only 2009 really shuffled the grid.** Teams moved 1.8 places on average in rule-change seasons, against 1.3 in the others. Without 2009, the 1.8 drops to 1.5. 2026 came second, with 2.0.
6. **Experience was not worth more with new rules.** The more experienced teammate finished ahead in 52% of races, against 53% in other seasons.

## Dashboard

**The regulation changes:** who led before and after, how balance shifted, and how long until a team dominated.

![Regulation changes page](images/02_regulation_changes.png)

**Engine vs aero:** which type of change came with more dominance, and whether 2026 repeated 2014.

![Engine vs aero page](images/03_engine_vs_aero.png)

**Teams:** how much each season moved the grid, and who climbed or dropped after each change.

![Team reshuffle page](images/04_team_reshuffle.png)

**Experience:** whether the more experienced teammate gains an edge when the rules are new.

![Experience vs youth page](images/05_experience_vs_youth.png)

## Data & method

- **Source:** [Jolpica-F1 API](https://github.com/jolpica/jolpica-f1) (successor to Ergast) — race results, sprints, 526 races, 2000–2026.
- **Regulation eras:** 2009, 2014, 2017, 2022, 2026 (`data/raw/regulations.csv`).
- **Metrics per season:** dominance index (top team's share of wins), Shannon entropy of wins by team (raw and normalised 0–1), points concentration, champion–runner-up gap (% of champion's points).
- **Teams:** position by points won on track, compared with the season before. Renamed teams count as the same team (`data/raw/team_lineage.csv`).
- **Drivers:** each team's main pairing from 2009 on, at least 40 GPs apart in experience, only races both finished.
- **Robustness:** deterministic tie-breaks, official adjustments (McLaren 2007 excluded, Racing Point 2020 −15), sensitivity analysis on the dominance threshold, 1- and 2-season windows.
- All decisions are logged in [`docs/decisoes.md`](docs/decisoes.md).

**Limitations:** only 5 regulation changes (patterns, not statistical proof); 2026 has a single season; dominance uses wins only.

## Project structure

```
data/raw/          API data as CSV + regulations.csv
data/processed/    metrics for Power BI
src/               extract_jolpica.py (data collection)
notebooks/         02_metricas (metrics), 03_analise (analysis),
                   04_equipas (teams), 05_pilotos (drivers)
dashboard/         Power BI report, PDF export and backgrounds
images/            dashboard screenshots
docs/              scope, decision log, backlog
```

## Reproduce

```bash
python -m venv .venv
.venv\Scripts\activate            # Windows
pip install -r requirements.txt
python src/extract_jolpica.py     # optional: raw CSVs are already in data/raw
```
Then run the notebooks in order, from `02_metricas.ipynb` to `05_pilotos.ipynb`, and open `dashboard/f1_regulations_dashboard.pbix`.

**Tools:** Python (requests, pandas) · Jupyter · Power BI

---

## 🇵🇹 Versão em português

**As grandes mudanças de regulamento tornam a F1 mais competitiva?**
Resposta curta: **não de forma consistente. As mudanças trocam muitas vezes quem lidera, mas não tornam o campeonato mais equilibrado de forma fiável.** A equipa com mais vitórias mudou em 3 das 5 épocas com novo regulamento (60%), contra 5 das 21 restantes (24%).

- Dados de 2000 a 2026 (526 corridas) recolhidos da API Jolpica-F1.
- Métricas por época: índice de domínio, entropia de Shannon, concentração de pontos e diferença campeão–vice.
- 2014 e 2022 são os únicos casos com uma equipa dominante logo no 1.º ano, qualquer que seja o limiar usado.
- 2026 não repetiu 2014: 6 vencedores diferentes, contra 3.
- Só 2009 baralhou a grelha a sério: com regras novas, cada equipa mudou em média 1,8 lugares, contra 1,3 nas outras épocas, mas sem 2009 a média desce para 1,5.
- A experiência não valeu mais com regras novas: o piloto mais experiente terminou à frente do colega em 52% das corridas, contra 53% nas outras épocas.
- Notebooks e documentação interna estão em português; o dashboard está em inglês.

**Autor:** Lucas Rocha
