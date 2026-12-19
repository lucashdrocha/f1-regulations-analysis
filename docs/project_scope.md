# Projeto F1 — O impacto das mudanças de regulamento na competitividade

**Autor:** Lucas Rocha
**Período analisado:** 2000–2026
**Estado:** planeamento (recomeço em dezembro de 2026)

## Problema

A Fórmula 1 muda os regulamentos técnicos para equilibrar a competição, melhorar as ultrapassagens e estimular a inovação. Este projeto quer saber se essas mudanças tornam de facto a F1 mais competitiva.

## Perguntas

1. **Principal:** as grandes mudanças de regulamento (2009, 2014, 2017, 2022, 2026) aumentam ou reduzem a competitividade?
2. Quantas épocas passam, depois de uma mudança, até surgir uma equipa dominante (mais de 60% das vitórias)?
3. As mudanças de motor (2014, 2026) geram mais domínio do que as aerodinâmicas (2009, 2017, 2022)?
4. A época de 2026 repetiu o padrão de 2014?

## Perguntas extra

**Extra A — Reorganização das equipas (versão 1, depois das 4 principais)**
A mudança de regulamento baralha a ordem das equipas ou mantém as mesmas na frente?
- Compara cada equipa no ano anterior à mudança com o ano da mudança: posição no campeonato de construtores, % dos pontos da época, vitórias.
- **Métrica-resumo:** correlação de Spearman entre a classificação do ano anterior e a do ano da mudança (perto de 1 = ordem mantida; perto de 0 = ordem baralhada).
- Destacar a maior subida e a maior queda de cada mudança.
- **Requisito:** `team_lineage.csv` para ligar equipas que mudaram de nome (ex.: Honda 2008 → Brawn 2009; Sauber → Audi 2026). Equipas novas (ex.: Cadillac 2026) ficam sem ano anterior.

**Extra B — Experiência vs juventude (versão 1.1)**
Num ano de mudança de regulamento, a vantagem do piloto mais experiente sobre o colega de equipa é maior ou menor do que nos anos normais?
- **Experiência** = GPs disputados antes da época (não anos).
- **Experiência semelhante:** diferença inferior a 40 GPs (cerca de 2 épocas). Esses pares ficam fora da comparação.
- **Resultado:** % de corridas em que o mais experiente termina à frente do colega (só corridas em que ambos terminam).
- **Grupo de controlo:** duplas dos anos sem mudança.
- Inclui o caso estreante vs veterano (substitui a ideia inicial dos estreantes).
- **Requisitos:** recolha extra de resultados desde ~1990 só para contar GPs anteriores; considerar apenas a dupla que fez a maioria das corridas.

**Limitação comum:** poucas mudanças (5) e cerca de 50 duplas em anos de mudança — resultados são padrões, não provas estatísticas.

## Métricas

| Métrica | Como se calcula |
|---|---|
| Vencedores diferentes | Número de pilotos diferentes que venceram corridas na época |
| Equipas vencedoras | Número de equipas diferentes que venceram corridas na época |
| Índice de domínio | Vitórias da equipa com mais vitórias ÷ total de corridas |
| Concentração de pontos | Pontos da equipa campeã ÷ total de pontos da época |
| Diferença campeão–vice | Pontos do campeão − pontos do vice-campeão |
| Entropia competitiva | Entropia de Shannon da distribuição de vitórias por equipa (maior = mais equilíbrio) |

## Eras de regulamento (a confirmar nos regulamentos da FIA)

| Ano | Mudança |
|---|---|
| 2009 | Grande mudança aerodinâmica |
| 2014 | Motores híbridos |
| 2017 | Novo pacote aerodinâmico |
| 2022 | Efeito solo |
| 2026 | Novo regulamento técnico (motor e chassis) |

## Dados

- **Principal:** API Jolpica (compatível com a antiga Ergast): corridas, resultados, pilotos, equipas, pontos. *Confirmar que continua ativa.*
- **Próprio:** `regulations.csv`, com a era de cada época, preenchido à mão a partir da FIA.
- **Fora da versão 1:** FastF1 e telemetria.

## Abordagem

- **Versão 1:** Python (recolha e métricas) → CSV → Power BI.
- **Versão 2:** Python → SQL Server → Power BI.
- **Publicação:** GitHub (README, notebooks, imagens, dashboard) e portfólio.

## Estrutura de pastas

```text
Projeto_F1/
├── docs/            # este documento, dicionário de dados, conclusões
├── data/
│   ├── raw/         # dados da API, sem alterações
│   └── processed/   # dados limpos e métricas
├── notebooks/       # 01_extracao, 02_metricas, 03_analise
├── sql/             # versão 2
├── dashboard/       # .pbix
├── images/          # gráficos para o README
└── README.md
```
