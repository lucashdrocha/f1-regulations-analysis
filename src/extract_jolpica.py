"""
Recolha de corridas e resultados da F1 (2000–2026) a partir da API Jolpica-F1.

Saídas:
- data/raw/json/results_<época>_<offset>.json  -> respostas da API, sem alterações (cache)
- data/raw/races.csv                            -> uma linha por corrida
- data/raw/results.csv                          -> uma linha por piloto por corrida
- data/raw/sprints.csv                          -> pontos das corridas sprint (2021+)

Limites da API (sem autenticação): 4 pedidos/segundo e 500 pedidos/hora.
Os JSON já descarregados não são pedidos outra vez.
"""
import json
import time
from pathlib import Path

import pandas as pd
import requests

BASE_URL = "https://api.jolpi.ca/ergast/f1"
HEADERS = {"User-Agent": "ProjetoF1-LucasRocha/0.1"}
SEASONS = range(2000, 2027)
LIMIT = 100          # máximo permitido pela API
PAUSE = 0.5          # segundos entre pedidos (fica abaixo de 4/s)

ROOT = Path(__file__).resolve().parents[1]
RAW_JSON = ROOT / "data" / "raw" / "json"
RAW = ROOT / "data" / "raw"


def get_page(season: int, offset: int, endpoint: str = "results") -> dict:
    """Devolve uma página da API; usa o JSON guardado se já existir."""
    cache = RAW_JSON / f"{endpoint}_{season}_{offset:04d}.json"
    if cache.exists():
        return json.loads(cache.read_text(encoding="utf-8"))

    url = f"{BASE_URL}/{season}/{endpoint}.json"
    for attempt in range(5):
        r = requests.get(url, params={"limit": LIMIT, "offset": offset},
                         headers=HEADERS, timeout=30)
        if r.status_code == 429:                 # demasiados pedidos
            wait = 10 * (attempt + 1)
            print(f"  429 recebido, a esperar {wait}s...")
            time.sleep(wait)
            continue
        r.raise_for_status()
        data = r.json()
        cache.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
        time.sleep(PAUSE)
        return data
    raise RuntimeError(f"Falhou: {season} offset {offset}")


def flatten(races: list) -> tuple[list, list]:
    """Transforma o JSON aninhado em linhas de corridas e de resultados."""
    race_rows, result_rows = [], []
    for race in races:
        circuit = race["Circuit"]
        race_rows.append({
            "season": int(race["season"]),
            "round": int(race["round"]),
            "race_name": race["raceName"],
            "date": race["date"],
            "circuit_id": circuit["circuitId"],
            "circuit_name": circuit["circuitName"],
            "country": circuit["Location"]["country"],
        })
        for res in race["Results"]:
            driver, team = res["Driver"], res["Constructor"]
            result_rows.append({
                "season": int(race["season"]),
                "round": int(race["round"]),
                "driver_id": driver["driverId"],
                "driver_name": f'{driver["givenName"]} {driver["familyName"]}',
                "driver_nationality": driver.get("nationality"),
                "constructor_id": team["constructorId"],
                "constructor_name": team["name"],
                "grid": int(res["grid"]),
                "position": int(res["position"]),
                "position_text": res["positionText"],   # "R" = abandono, "D" = desclassificado...
                "points": float(res["points"]),
                "laps": int(res["laps"]),
                "status": res["status"],
                "time_millis": res.get("Time", {}).get("millis"),
            })
    return race_rows, result_rows


def main() -> None:
    RAW_JSON.mkdir(parents=True, exist_ok=True)
    all_races, all_results = [], []

    for season in SEASONS:
        offset, total = 0, None
        while total is None or offset < total:
            data = get_page(season, offset)["MRData"]
            total = int(data["total"])
            races, results = flatten(data["RaceTable"]["Races"])
            all_races += races
            all_results += results
            offset += LIMIT
        print(f"{season}: {total} resultados")

    # Uma corrida pode aparecer em duas páginas -> remover duplicados
    races_df = (pd.DataFrame(all_races)
                .drop_duplicates(["season", "round"])
                .sort_values(["season", "round"]))
    results_df = (pd.DataFrame(all_results)
                  .drop_duplicates(["season", "round", "driver_id"])
                  .sort_values(["season", "round", "position"]))

    # Corridas sprint (existem desde 2021)
    sprint_rows = []
    for season in [y for y in SEASONS if y >= 2021]:
        offset, total = 0, None
        while total is None or offset < total:
            data = get_page(season, offset, "sprint")["MRData"]
            total = int(data["total"])
            for race in data["RaceTable"]["Races"]:
                for res in race["SprintResults"]:
                    sprint_rows.append({
                        "season": int(race["season"]),
                        "round": int(race["round"]),
                        "driver_id": res["Driver"]["driverId"],
                        "constructor_id": res["Constructor"]["constructorId"],
                        "position": int(res["position"]),
                        "points": float(res["points"]),
                    })
            offset += LIMIT
        print(f"{season}: {total} resultados sprint")
    sprints_df = pd.DataFrame(sprint_rows).drop_duplicates(["season", "round", "driver_id"])
    sprints_df.to_csv(RAW / "sprints.csv", index=False, encoding="utf-8")

    races_df.to_csv(RAW / "races.csv", index=False, encoding="utf-8")
    results_df.to_csv(RAW / "results.csv", index=False, encoding="utf-8")

    print(f"\nCorridas: {len(races_df)}")
    print(f"Resultados: {len(results_df)}")
    print(f"Resultados sprint: {len(sprints_df)}")
    print(f"Épocas: {races_df.season.min()}–{races_df.season.max()}")


if __name__ == "__main__":
    main()
