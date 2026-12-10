#!/usr/bin/env python3
"""Jahres- und Kostengerüst für Kosova.

Aufruf: python 02_Modell/modell.py
Schreibt ergebnisse.md und ergebnisse.csv. Alle Annahmen stehen in
annahmen.yaml; die Stundenlogik liegt in stundensimulation.py.
"""
from __future__ import annotations

import csv
from pathlib import Path

import yaml

import stundensimulation as sim

ROOT = Path(__file__).resolve().parents[1]
HERE = Path(__file__).resolve().parent
YEARS = list(range(2018, 2026))


def crf(wacc: float, n: int) -> float:
    return wacc / (1.0 - (1.0 + wacc) ** -n)


def cost_estimate(m: dict, p: sim.Params, assumptions: dict) -> dict:
    k = assumptions["kosten"]
    ann = crf(k["wacc"], k["lebensdauer_jahre"])
    capex = (
        p.pv_gw * k["pv_mio_eur_pro_gw"]
        + p.wind_gw * k["wind_mio_eur_pro_gw"]
        + (p.battery_mw / 1000.0) * k["batterie_mio_eur_pro_gw"]
    )
    annual_capex = capex * ann
    fuel = m["Kohle (TWh)"] * 1_000_000.0 * k["kohle_var_eur_mwh"] / 1_000_000.0
    imports = m["Import (TWh)"] * 1_000_000.0 * k["import_eur_mwh"] / 1_000_000.0
    co2 = m["CO2 (Mt)"] * 1_000_000.0 * k["co2_schattenpreis_eur_t"] / 1_000_000.0
    total = annual_capex + fuel + imports + co2
    return {
        "CAPEX jährlich (Mio. €)": annual_capex,
        "Brennstoff (Mio. €)": fuel,
        "Importe (Mio. €)": imports,
        "CO2-Schattenpreis (Mio. €)": co2,
        "Systemkosten (Mio. €/a)": total,
    }


def main() -> None:
    assumptions = yaml.safe_load((HERE / "annahmen.yaml").read_text(encoding="utf-8"))
    piv = sim.load_weather()
    rows = []
    for key, cfg in assumptions["szenarien"].items():
        params = sim.Params(
            pv_gw=cfg["pv_gw"], wind_gw=cfg["wind_gw"],
            import_gw=cfg["import_gw"], battery_mw=cfg["battery_mw"],
            coal_gw=cfg["coal_gw"], coal_min_gw=cfg["coal_min_gw"],
            reserve_gw=cfg["reserve_gw"], hydro_twh=cfg["hydro_twh"],
            demand_twh=cfg["demand_twh"],
        )
        m = sim.simulate(piv, YEARS, params)
        c = cost_estimate(m, params, assumptions)
        row = {
            "szenario": key, "titel_de": cfg["titel_de"], "titel_sq": cfg["titel_sq"],
            **{k: round(v, 3) if isinstance(v, float) else v for k, v in m.items()
               if k != "years"},
            **{k: round(v, 1) for k, v in c.items()},
        }
        rows.append(row)
        print(f"{key:22s} LOLE max {m['lole_max']:>3.0f} h  "
              f"EENS max {m['eens_max']:>7.1f} GWh  "
              f"Nettoimport {m['Nettoimport (TWh)']:>5.2f} TWh  "
              f"RES {m['RES-Anteil (%)']:>4.1f} %")

    fields = list(rows[0])
    with (HERE / "ergebnisse.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)

    lines = [
        "# Ergebnisse",
        "",
        f"Stündliche Simulation, Wetterjahre {YEARS[0]}–{YEARS[-1]} "
        f"({len(YEARS)} Jahre, {len(YEARS) * 8760:,} Stunden). "
        "Modell v1.0, Datenstand Dezember 2026. Annahmen: `annahmen.yaml`.",
        "",
        "| Szenario | LOLE max (h) | Jahre ≤ 3 h | EENS max (GWh) | Nettoimport (TWh) | RES-Anteil (%) | CO₂ (Mt) | Systemkosten (Mio. €/a) |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for r in rows:
        lines.append(
            f"| {r['titel_de']} | {r['lole_max']:.0f} | {r['years_ok']}/{len(YEARS)} | "
            f"{r['eens_max']:.1f} | {r['Nettoimport (TWh)']:.2f} | "
            f"{r['RES-Anteil (%)']:.1f} | {r['CO2 (Mt)']:.2f} | "
            f"{r['Systemkosten (Mio. €/a)']:.0f} |"
        )
    lines += [
        "",
        "**Lesart:** LOLE ist die Zahl der Stunden mit ungedeckter Last im "
        "schlechtesten Wetterjahr; EENS ist die nicht gelieferte Energie. "
        "Der 3-h-Standard ist ein Planungsrichtwert, kein Naturgesetz. "
        "Die Systemkosten sind annualisierte CAPEX plus Brennstoff, Importe und "
        "CO₂-Schattenpreis; sie sind eine Größenordnung, keine Tarifprognose.",
        "",
    ]
    (HERE / "ergebnisse.md").write_text("\n".join(lines), encoding="utf-8")
    print("Geschrieben:", HERE / "ergebnisse.md", "und ergebnisse.csv")


if __name__ == "__main__":
    main()
