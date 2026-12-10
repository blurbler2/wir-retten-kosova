import numpy as np

import stundensimulation as sim


def test_demand_2025_kalibriert():
    piv = sim.load_weather()
    load = sim.demand_profile(piv, 2025)
    assert abs(load.sum() / 1000 - 6944) < 0.5
    assert abs(load.max() - 1624) < 1.0
    assert load.min() > 200


def test_energiebilanz():
    piv = sim.load_weather()
    p = sim.Params(battery_mw=170, reserve_gw=0.3)
    cf_s, cf_w = sim.capacity_factors(piv, 2025)
    load = sim.demand_profile(piv, 2025, p.demand_twh, p.peak_mw)
    solar = cf_s * p.pv_gw * 1000
    wind = cf_w * p.wind_gw * 1000
    hydro = sim.hydro_profile(piv, 2025, p.hydro_twh)
    d = sim.dispatch(load, solar, wind, hydro, p)
    lhs = d["res_used"].sum() + d["coal"].sum() + d["import"].sum() + d["discharge"].sum()
    rhs = d["load"].sum() + d["export"].sum() + d["charge"].sum() + d["unserved"].sum()
    assert abs(lhs - rhs) < 1.0


def test_ohne_kohle_und_ohne_import_hat_luecke():
    piv = sim.load_weather()
    p = sim.Params(coal_gw=0.0, coal_min_gw=0.0, import_gw=0.001,
                   battery_mw=0.0, reserve_gw=0.0)
    m = sim.simulate_year(piv, 2025, p)
    assert m["LOLE (h)"] > 100
    assert m["EENS (GWh)"] > 0


def test_plan_2031_haelt_standard():
    piv = sim.load_weather()
    p = sim.Params(pv_gw=0.75, wind_gw=0.65, import_gw=1.2,
                   battery_mw=170, coal_gw=0.58, coal_min_gw=0.20,
                   reserve_gw=0.30, demand_twh=7.8)
    m = sim.simulate(piv, list(range(2018, 2026)), p)
    assert m["lole_max"] <= 3
    assert m["years_ok"] == 8


def test_kapazitaetsfaktoren_plausibel():
    piv = sim.load_weather()
    cf_s, cf_w = sim.capacity_factors(piv, 2025)
    assert 0.10 < cf_s.mean() < 0.25
    assert 0.15 < cf_w.mean() < 0.35
    assert np.all((cf_s >= 0) & (cf_s <= 1))
    assert np.all((cf_w >= 0) & (cf_w <= 1))
