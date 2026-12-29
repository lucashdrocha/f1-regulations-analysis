# Registo de decisões

| Data | Decisão | Motivo |
|---|---|---|
| 2026-12-17 | Fonte de dados: API Jolpica-F1 | Sucessora da Ergast, gratuita, cobre 2000–2026 |
| 2026-12-17 | Eras definidas por 2009, 2014, 2017, 2022 e 2026; 2000–2008 = era 0 (referência) | Âmbito do projeto. 2006 (V10→V8) fica como nota, não como era própria |
| 2026-12-17 | Pontos das corridas sprint (2021+) somados aos pontos de corrida | Sem eles, campeão e vice não batem com a classificação oficial |
| 2026-12-17 | Diferença campeão–vice em % dos pontos do campeão | Os sistemas de pontos mudaram (2003, 2010, 2019, 2025): valores absolutos não são comparáveis |
| 2026-12-17 | Equipa dominante = índice de domínio **> 0,6** (estritamente) | Critério do âmbito; 2017 (Mercedes 12/20 = 0,60) não conta como domínio |
| 2026-12-17 | Duas perguntas extra: A (reorganização das equipas) na versão 1, B (experiência vs juventude) na versão 1.1 | A usa dados já recolhidos; B precisa de recolha extra e grupo de controlo |
| 2026-12-18 | Dashboard em inglês; README bilingue (EN + PT); notebooks e docs internos em português | Alcance internacional (GitHub, LinkedIn, vagas em inglês) sem manter duas versões do dashboard |
| 2026-12-18 | Equipas agrupadas sempre por `constructor_id`; nome só no fim | Evita divergências se o nome mudar (patrocínios) |
| 2026-12-18 | Desempates: equipa dominante por pontos (ex.: 2012, Red Bull e McLaren com 7 vitórias); pilotos por nº de vitórias | Resultados determinísticos e fiéis ao critério da FIA |
| 2026-12-18 | Concentração de pontos = campeã oficial ÷ pontos conquistados em pista. Ajustes: McLaren 2007 excluída, Racing Point 2020 −15 | Campeã correta (Ferrari 2007) sem retirar do total os pontos disputados em pista |
| 2026-12-18 | Nova métrica `entropia_norm` = entropia ÷ log2(nº de equipas na grelha), escala 0–1 | Comparável entre épocas com grelhas diferentes; boa para cartões no Power BI |
| 2026-12-18 | Limiar de domínio mantém-se > 0,6, com análise de sensibilidade (≥ 0,55 e ≥ 0,65) | 2017 (0,600) e 2026 (0,565) são casos-limite; a resposta à P2 depende do limiar |
| 2026-12-18 | Antes vs depois calculado com 1 e com 2 épocas | Reduz a regressão à média (ex.: 2016 extremo inflaciona a melhoria de 2017) |
| 2026-12-22 | Mensagem principal: as mudanças trocam muitas vezes quem lidera, mas não equilibram de forma fiável (antes: "raramente") | Com janela de 2 épocas o equilíbrio subiu em 3 de 5 mudanças, embora pouco em 2009 e 2026 |
| 2026-12-22 | Comparar a troca de líder com os anos sem mudança: 3/5 (60%) contra 5/21 (24%) | O "3 em 5" precisava de uma base de comparação |
| 2026-12-26 | Extras em duas páginas novas do dashboard (4 e 5) | São histórias diferentes: equipas e pilotos |
| 2026-12-26 | Extra A: posição das equipas por pontos conquistados em pista, com linhagem (`team_lineage.csv`) | Uma troca de nome (Honda → Brawn) não é uma equipa nova. A página 2 usa vitórias, por isso em 2021 a equipa da frente difere (Mercedes em pontos, Red Bull em vitórias) |
| 2026-12-26 | Extra A: métrica principal = média de lugares ganhos ou perdidos por equipa; Spearman só como verificação | Lê-se sem explicação; as duas métricas contam a mesma história |
| 2026-12-26 | Extra B: dupla principal de cada equipa, 40+ GPs de diferença, só corridas em que ambos correram e terminaram | Ausências e substitutos não contam. Com duplas de 5+ corridas a conclusão é a mesma |
| 2026-12-26 | Extra B: comparar a partir de 2009; GPs anteriores a 2000 em `gps_antes_2000.csv` (5 pilotos) | Sem eles, Barrichello–Button (Brawn 2009) contava como experiência semelhante |
