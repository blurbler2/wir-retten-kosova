#!/usr/bin/env python3
"""Erzeugt 03_Dashboard/data.json für das statische GitHub-Pages-Dashboard.

Grid: PV 0,048/0,40/0,75 GW, Wind 0,137/0,40/0,65 GW,
Import 0,6/1,2/1,5 GW, Batterie 0/170 MW, Kohle 0/0,56/0,665/0,945 GW,
Nachfrage 6,944/7,8 TWh; 8 Wetterjahre 2018–2025.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stundensimulation as sim  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "03_Dashboard" / "data.json"
YEARS = list(range(2018, 2026))
GRID = {
    "pv": [0.048, 0.40, 0.75, 1.20],
    "wind": [0.137, 0.40, 0.65, 1.00],
    "import": [0.6, 1.2, 1.5],
    "battery": [0.0, 170.0, 340.0],
    "coal": [0.0, 0.56, 0.665, 0.945],
    "demand": [6.944, 7.8, 8.2],
}


def main() -> None:
    piv = sim.load_weather()
    results = []
    total = 1
    for v in GRID.values():
        total *= len(v)
    i = 0
    for pv in GRID["pv"]:
        for wind in GRID["wind"]:
            for imp in GRID["import"]:
                for bat in GRID["battery"]:
                    for coal in GRID["coal"]:
                        for demand in GRID["demand"]:
                            i += 1
                            p = sim.Params(
                                pv_gw=pv, wind_gw=wind, import_gw=imp,
                                battery_mw=bat, coal_gw=coal,
                                coal_min_gw=0.0 if coal == 0 else 0.20,
                                reserve_gw=0.50 if coal == 0 else 0.0,
                                hydro_twh=0.26 if coal == 0 else 0.24,
                                demand_twh=demand,
                            )
                            m = sim.simulate(piv, YEARS, p)
                            results.append({
                                "pv": pv, "wind": wind, "import": imp,
                                "battery": bat, "coal": coal, "demand": demand,
                                "lole_mean": round(m["LOLE (h)"], 1),
                                "lole_max": m["lole_max"],
                                "eens_max": round(m["eens_max"], 1),
                                "years_ok": m["years_ok"],
                                "net_mean": round(m["Nettoimport (TWh)"], 2),
                                "res_mean": round(m["RES-Anteil (%)"], 1),
                                "co2_mean": round(m["CO2 (Mt)"], 2),
                                "years": [
                                    {"year": r["year"], "lole": r["LOLE (h)"],
                                     "eens": round(r["EENS (GWh)"], 1),
                                     "net": round(r["Nettoimport (TWh)"], 2)}
                                    for r in m["years"]
                                ],
                            })
                            if i % 36 == 0:
                                print(f"{i}/{total}")

    payload = {
        "meta": {
            "title": "Kosova 2035 — Adäquanz-Dashboard",
            "years": "2018–2025",
            "threshold_h": 3,
            "source": "Open-Meteo/ERA5; Modell v1.0; Datenstand Dezember 2026",
            "note": "Exakte Grid-Punkte, keine Interpolation. Kohle = effektiv verfügbare Leistung, nicht Nameplate.",
            "sources": [
                "https://www.ero-ks.org/zrre/sites/default/files/Publikimet/Raportet%20Vjetor/ERO_Annual%20Report%202025%20-_0.pdf",
                "https://kostt.com/Content/ViewFiles/Transparency/BasicMarketDataOnGeneration/Kapacitetet%20e%20instaluara%20te%20njesive%20gjeneruese.pdf",
                "https://me.rks-gov.net/wp-content/uploads/2026/06/JUST-TRANSITION-ROADMAP.pdf",
                "https://www.oecd.org/content/dam/oecd/en/publications/reports/2025/05/energy-prices-and-subsidies-in-the-western-balkans_41eed42b/082ea26a-en.pdf",
                "https://ember-energy.org/data/",
            ],
        },
        "grid": GRID,
        "results": results,
    }
    OUT.write_text(json.dumps(payload, separators=(",", ":")), encoding="utf-8")
    print("Geschrieben:", OUT, f"({OUT.stat().st_size / 1e6:.1f} MB)")


if __name__ == "__main__":
    main()
