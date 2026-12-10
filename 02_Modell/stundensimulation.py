#!/usr/bin/env python3
"""Stündliches Adäquanzmodell für Kosova.

Das Modell ist kein Marktmodell und keine Netzlastflussrechnung. Es prüft,
ob Erzeugung, Speicher und Importe die Last in jeder Stunde decken.

Wetter: Open-Meteo/ERA5, 2018–2025, Standorte Prishtina (Sonne/Temperatur),
Kitka (Wind) und Peja (Niederschlag). Die Windkapazitätsfaktoren sind so
kalibriert, dass das Jahr 2025 die offizielle Windeerzeugung von 370 GWh
erreicht; die Solarprofile bleiben physikalisch (GHI, Temperaturderating).
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Optional

import numpy as np
import pandas as pd

DATA = Path(__file__).resolve().parent / "data" / "wetter_2018_2025.csv.gz"

# Monatsanteile der Landesnachfrage 2025 (Ember), auf die ERO-Jahressumme
# von 6.944 GWh skaliert. Die Form ist belegt, die Stundenverteilung ist Modell.
MONTHLY_2025_GWH = {
    1: 880, 2: 780, 3: 670, 4: 570, 5: 490, 6: 440,
    7: 510, 8: 500, 9: 450, 10: 620, 11: 630, 12: 930,
}
ANNUAL_2025_GWH = 6944.0
PEAK_2025_MW = 1624.0

# Jahreserzeugung 2025, ERO-Bericht 2025 / Ember.
WIND_2025_GWH = 370.0
WIND_INSTALLED_2025_MW = 137.0
SOLAR_INSTALLED_2025_MW = 48.0
HYDRO_2025_GWH = 240.0

# Monatsprofile (Anteile). Laufwasser folgt der Wasserführung, nicht der Last.
HYDRO_MONTH = np.array(
    [0.050, 0.060, 0.080, 0.110, 0.140, 0.120,
     0.080, 0.060, 0.070, 0.090, 0.100, 0.090]
)
HYDRO_MONTH = HYDRO_MONTH / HYDRO_MONTH.sum()

# Tagesgang der Nachfrage: Morgen- und Abendspitze, Wochenende etwas flacher.
HOUR_SHAPE = (
    0.70
    + 0.12 * np.exp(-((np.arange(24) - 8) / 2.5) ** 2)
    + 0.22 * np.exp(-((np.arange(24) - 19) / 3.0) ** 2)
)


@dataclass(frozen=True)
class Params:
    """Szenarioparameter. Leistungen in GW, Energie in TWh."""

    pv_gw: float = 0.048
    wind_gw: float = 0.137
    import_gw: float = 1.2
    export_gw: float = 0.6
    battery_mw: float = 0.0
    battery_h: float = 2.0
    coal_gw: float = 0.56
    coal_min_gw: float = 0.25
    reserve_gw: float = 0.0
    reserve_h: float = 4.0
    hydro_twh: float = 0.24
    demand_twh: float = 6.944
    peak_mw: Optional[float] = None
    lignite_co2_t_per_mwh: float = 1.05
    reserve_co2_t_per_mwh: float = 0.40


def load_weather(path: Path = DATA) -> pd.DataFrame:
    """Lädt die Wetterdaten und pivotiert sie nach Standort/Variable."""
    df = pd.read_csv(path, parse_dates=["time"])
    piv = df.pivot_table(
        index="time", columns="site",
        values=["temp", "solar", "wind100", "precip"], aggfunc="first",
    ).sort_index()
    return piv


def _wind_raw(v_ms: np.ndarray) -> np.ndarray:
    """Leistungsbeiwert einer 3-MW-Anlage, 100 m Nabenhöhe."""
    v = np.clip(v_ms, 0, 30)
    raw = np.where(v < 3.0, 0.0,
                   np.where(v >= 13.0, 1.0,
                            (v ** 3 - 27.0) / (2197.0 - 27.0)))
    return raw * 0.94


def wind_scalar(piv: pd.DataFrame) -> float:
    """Skaliert das ERA5-Windprofil auf die belegte Erzeugung 2025."""
    idx = piv.index.year == 2025
    v = piv["wind100"]["kitka"][idx].to_numpy() / 3.6
    raw = _wind_raw(v)
    return WIND_2025_GWH / (WIND_INSTALLED_2025_MW * 8.76 * raw.mean())


def capacity_factors(piv: pd.DataFrame, year: int) -> tuple[np.ndarray, np.ndarray]:
    """Stündliche Kapazitätsfaktoren für Solar und Wind."""
    idx = piv.index.year == year
    temp = piv["temp"]["prishtina"][idx].to_numpy()
    ghi = piv["solar"]["prishtina"][idx].to_numpy()
    v = piv["wind100"]["kitka"][idx].to_numpy() / 3.6
    cf_solar = np.clip(ghi / 1000.0 * 0.86 * (1.0 - 0.0035 * (temp - 25.0)), 0.0, 1.0)
    cf_wind = np.clip(_wind_raw(v) * wind_scalar(piv), 0.0, 0.95)
    return cf_solar, cf_wind


def demand_profile(piv: pd.DataFrame, year: int, twh: float = 6.944,
                   peak_mw: Optional[float] = None) -> np.ndarray:
    """Stündliche Last in MW, kalibriert auf Jahressumme und Spitzenlast."""
    idx = piv.index.year == year
    ts = piv.index[idx]
    temp = piv["temp"]["prishtina"][idx].to_numpy()
    hour = ts.hour.to_numpy()
    month = ts.month.to_numpy()
    dow = ts.day_of_week.to_numpy()

    shape = HOUR_SHAPE[hour] * np.where(dow >= 5, 0.95, 1.0)
    heat = np.maximum(0.0, 13.0 - temp) * 0.010
    cool = np.maximum(0.0, temp - 24.0) * 0.008
    raw = shape * (1.0 + heat + cool)

    monthly = {m: v * twh * 1000.0 / sum(MONTHLY_2025_GWH.values())
               for m, v in MONTHLY_2025_GWH.items()}
    for m in range(1, 13):
        mask = month == m
        raw[mask] *= monthly[m] / raw[mask].sum()

    load = raw / raw.sum() * twh * 1_000_000.0  # MWh/h = MW
    if peak_mw is None:
        peak_mw = PEAK_2025_MW * twh / (ANNUAL_2025_GWH / 1000.0)
    mean = load.mean()
    a = (peak_mw - mean) / (load.max() - mean)
    return mean + a * (load - mean)


def hydro_profile(piv: pd.DataFrame, year: int, twh: float) -> np.ndarray:
    """Gleichmäßig innerhalb des Monats verteilte Laufwassererzeugung."""
    idx = piv.index.year == year
    month = piv.index[idx].month.to_numpy()
    out = np.zeros(len(month))
    for m in range(1, 13):
        mask = month == m
        out[mask] = HYDRO_MONTH[m - 1] * twh * 1_000_000.0 / mask.sum()
    return out


def dispatch(load: np.ndarray, solar: np.ndarray, wind: np.ndarray,
             hydro: np.ndarray, p: Params) -> dict:
    """Dispatch in jeder Stunde. Reihenfolge: RES, Kohle, Batterie, Import, Reserve."""
    n = len(load)
    coal_max = max(0.0, p.coal_gw * 1000.0)
    coal_min = min(coal_max, max(0.0, p.coal_min_gw * 1000.0))
    residual = load - solar - wind - hydro
    coal = np.clip(residual, coal_min, coal_max)
    net = residual - coal

    charge = np.zeros(n)
    discharge = np.zeros(n)
    if p.battery_mw > 0:
        cap = p.battery_mw * p.battery_h
        soc = 0.0
        eta = 0.94  # einseitig; 0,88 Rundwirkungsgrad
        bm = p.battery_mw
        for t in range(n):
            if net[t] > 0:
                d = min(net[t], bm, soc * eta)
                discharge[t] = d
                soc -= d / eta
                net[t] -= d
            elif net[t] < 0:
                c = min(-net[t], bm, (cap - soc) / eta)
                charge[t] = c
                soc += c * eta
                net[t] += c

    imported = np.clip(net, 0.0, p.import_gw * 1000.0)
    exported = np.clip(-net, 0.0, p.export_gw * 1000.0)
    remaining = net - imported + exported

    reserve = np.zeros(n)
    if p.reserve_gw > 0:
        budget = p.reserve_gw * p.reserve_h * 1000.0
        for t in range(n):
            if remaining[t] > 0 and budget > 0:
                r = min(remaining[t], p.reserve_gw * 1000.0, budget)
                reserve[t] = r
                budget -= r
                remaining[t] -= r

    unserved = np.maximum(remaining, 0.0)
    curtailed = np.maximum(-remaining, 0.0)
    res_used = solar + wind + hydro - curtailed

    return {
        "load": load, "solar": solar, "wind": wind, "hydro": hydro,
        "coal": coal, "charge": charge, "discharge": discharge,
        "import": imported, "export": exported, "reserve": reserve,
        "unserved": unserved, "curtailed": curtailed, "res_used": res_used,
    }


def metrics(d: dict, p: Params) -> dict:
    load = d["load"].sum()
    coal = d["coal"].sum()
    co2 = (coal * p.lignite_co2_t_per_mwh
           + d["reserve"].sum() * p.reserve_co2_t_per_mwh) / 1_000_000.0
    return {
        "Jahreslast (TWh)": load / 1_000_000.0,
        "Spitzenlast (MW)": float(d["load"].max()),
        "LOLE (h)": int((d["unserved"] > 0.01).sum()),
        "EENS (GWh)": float(d["unserved"].sum() / 1000.0),
        "Kohle (TWh)": coal / 1_000_000.0,
        "Import (TWh)": float(d["import"].sum() / 1_000_000.0),
        "Export (TWh)": float(d["export"].sum() / 1_000_000.0),
        "Nettoimport (TWh)": float((d["import"].sum() - d["export"].sum()) / 1_000_000.0),
        "RES-Anteil (%)": float(d["res_used"].sum() / load * 100.0),
        "Abregelung (GWh)": float(d["curtailed"].sum() / 1000.0),
        "CO2 (Mt)": float(co2),
    }


def simulate_year(piv: pd.DataFrame, year: int, p: Params) -> dict:
    cf_s, cf_w = capacity_factors(piv, year)
    load = demand_profile(piv, year, p.demand_twh, p.peak_mw)
    solar = cf_s * p.pv_gw * 1000.0
    wind = cf_w * p.wind_gw * 1000.0
    hydro = hydro_profile(piv, year, p.hydro_twh)
    d = dispatch(load, solar, wind, hydro, p)
    m = metrics(d, p)
    m["year"] = year
    return m


def simulate(piv: pd.DataFrame, years: list[int], p: Params) -> dict:
    per_year = [simulate_year(piv, y, p) for y in years]
    keys = [k for k in per_year[0] if k != "year"]
    agg = {k: float(np.mean([r[k] for r in per_year])) for k in keys}
    agg["lole_max"] = max(r["LOLE (h)"] for r in per_year)
    agg["eens_max"] = max(r["EENS (GWh)"] for r in per_year)
    agg["years_ok"] = sum(1 for r in per_year if r["LOLE (h)"] <= 3)
    agg["years"] = per_year
    return agg


if __name__ == "__main__":
    piv = load_weather()
    m = simulate(piv, list(range(2018, 2026)), Params())
    print({k: round(v, 2) for k, v in m.items() if k != "years"})
