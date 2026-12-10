# 07 — Szenarien und Maßnahmen: Was den Winter hält

**Kernaussage:** Das Modell zeigt drei Dinge. Erstens: Der Status quo ist im
Jahresmittel knapp, aber im Winter kritisch. Zweitens: Ein 2031-Paket aus 750 MW PV,
650 MW Wind, 170 MW Batterie, 560 MW Kohle und 1,2 GW Import hält den 3-h-Standard in
allen acht Wetterjahren. Drittens: Ein Ausstieg aus der Kohle ohne mehr gesicherte
Leistung, Speicher oder Import führt zu hunderten Stunden Lastabwurf — auch bei viel PV
und Wind [Modell].

## 1. Methode

- **Zeitraum:** 2018–2025, 8 Wetterjahre, 70.128 Stunden.
- **Nachfrage:** 2025er Profil, kalibriert auf 6.944 GWh und 1.624 MW Spitze; für
  2031/2035 auf 7,8/8,2 TWh skaliert.
- **Wetter:** Open-Meteo/ERA5, Prishtina (Solar/Temperatur), Kitka (Wind), Peja
  (Niederschlag).
- **Erzeugung:** PV und Wind mit stündlichen Kapazitätsfaktoren; Hydro mit
  Monatsprofil; Kohle als dispatchbare Leistung mit Mindestlast.
- **Speicher:** Batterie 170 MW / 340 MWh, 94 % einseitiger Wirkungsgrad.
- **Import:** Grenzkapazität, keine Preisoptimierung.
- **Reserve:** Demand Response/Notstrom, nur bei Knappheit.
- **Metriken:** LOLE (Stunden mit ungedeckter Last), EENS (nicht gelieferte Energie),
  Nettoimport, RES-Anteil, CO₂.

**Grenzen:** Kein Lastfluss, keine Unit-Commitment-Details, keine Marktpreisbildung,
keine Netzengpässe im Einzelfall, keine Pumpspeicher-Detailmodellierung. Das Modell
prüft Physik und Größenordnungen, nicht die Netzsicherheit im Einzelfall.

## 2. Szenarien

| Szenario | PV | Wind | Import | Batterie | Kohle | Nachfrage |
|---|---:|---:|---:|---:|---:|---:|
| Heute 2025 | 0,048 GW | 0,137 GW | 1,2 GW | 0 | 0,56 GW | 6,944 TWh |
| Dezember 2026 | 0,048 GW | 0,137 GW | 0,6 GW | 0 | 0,665 GW | 7,2 TWh |
| Plan 2031 | 0,75 GW | 0,65 GW | 1,2 GW | 170 MW | 0,56 GW | 7,8 TWh |
| Ohne Kohle 2035 | 1,2 GW | 1,0 GW | 1,2 GW | 340 MW | 0 | 8,2 TWh |
| Maximalausbau | 1,2 GW | 1,0 GW | 1,5 GW | 340 MW | 0 | 8,2 TWh |

Die Kohleleistung ist **effektiv verfügbar**, nicht Nennleistung. „Heute“ mit 0,56 GW
bildet die realen Ausfälle und die Alterung ab; „Dezember 2026“ mit 0,665 GW bildet
A3/A4/A5/B2 ohne B1 ab und begrenzt den Import auf 0,6 GW. Das ist ein Stressfall,
keine Ist-Bilanz. Die Szenarien sind Modellsetzungen, keine offiziellen Prognosen;
„Plan 2031“ ist kein Regierungsbeschluss.

## 3. Ergebnisse

| Szenario | LOLE max | Jahre ≤ 3 h | EENS max | Nettoimport | RES-Anteil | CO₂ |
|---|---:|---:|---:|---:|---:|---:|
| Heute 2025 | 0 h | 8/8 | 0 GWh | 1,70 TWh | 8,5 % | 4,89 Mt |
| Dezember 2026 | 401 h | 0/8 | 40,9 GWh | 1,14 TWh | 8,5 % | — |
| Plan 2031 | 2 h | 8/8 | 0,1 GWh | 1,26 TWh | 33,4 % | — |
| Ohne Kohle 2035 | 947 h | 0/8 | 198,5 GWh | 4,13 TWh | 48,0 % | — |
| Maximalausbau | 229 h | 0/8 | 26,7 GWh | 4,26 TWh | 48,0 % | — |

**Interpretation:**

- **Heute 2025:** Das Modell reproduziert die reale Jahresbilanz (4,66 TWh Kohle,
  1,70 TWh Nettoimport) und hält den Standard, weil es die Importe als verfügbar
  annimmt. Es zeigt damit: 2025 war knapp, aber nicht katastrophal. Die Katastrophe
  entsteht durch den B1-Ausfall und die Importknappheit.
- **Dezember 2026:** 401 Stunden Lastabwurf, 41 GWh EENS. Das ist die Größenordnung
  der realen rotierenden Abschaltungen. Die Ursache ist nicht das Wetter, sondern die
  fehlende Leistung.
- **Plan 2031:** Der Standard hält, obwohl die Nachfrage um 12 % steigt. Die
  Kohle bleibt als Brücke, RES erreichen 33,4 % (nicht 35 %, weil die Nachfrage
  wächst und Hydro wetterabhängig ist). Nettoimport 1,26 TWh.
- **Ohne Kohle 2035:** 947 Stunden, 198 GWh EENS. Die Importkapazität von 1,2 GW
  reicht nicht, um die Winterwoche zu decken. Das ist die zentrale Warnung.
- **Maximalausbau:** 229 Stunden, 26,7 GWh. Mehr Import (1,5 GW) und mehr RES
  reduzieren die Lücke, schließen sie aber nicht. Für null Stunden braucht es
  zusätzliche gesicherte Leistung oder Langzeitspeicher.

## 4. Was den Unterschied macht

| Hebel | Wirkung im Modell | Realer Engpass |
|---|---|---|
| Importkapazität +0,3 GW | reduziert LOLE deutlich | Grenzleitungen, Serbien, Nachbarn |
| Batterie 170 MW | verschiebt Stunden, nicht Wochen | 340 MWh = 2 Stunden Volllast |
| PV +0,3 GW | senkt Tageslücke, nicht Winterwoche | Fläche, Netz, Genehmigung |
| Wind +0,3 GW | senkt Energiebedarf, wetterabhängig | Netz, Akzeptanz, Ausschreibung |
| Kohle +0,3 GW | senkt LOLE sofort | Emissionen, Alter, Politik |
| Demand Response | senkt Spitze | Steuerung, Tarife, Industrie |

Die Botschaft ist unbequem: **Es gibt keinen einzelnen Hebel, der den Winter sichert.**
Die Kombination aus Import, Speicher, RES und Reserve ist nötig; jede Technologie hat
eine andere Zeitkonstante.

## 5. Maßnahmen 2026/27 (Sofort)

1. **B1 fertigstellen** und ans Netz bringen; EU-Vertrag, Bauaufsicht und
   Inbetriebnahme beschleunigen [Q10][Q27].
2. **Importkapazität sichern:** Albania +150 MW, MK/ME +100 MW; Verträge mit
   Nachbarn, Notfallbeschaffung [Q27].
3. **Demand Response:** Industrie, große Gewerbe, öffentliche Gebäude; transparente
   Priorisierung, keine Diskriminierung [Q9].
4. **Reserve:** mobile Generatoren, Batterien, Notstrom für kritische Infrastruktur.
5. **Transparenz:** stündliche Last-, Import- und Ausfallmeldungen; keine
   politischen Schuldzuweisungen ohne Daten.

## 6. Maßnahmen 2027–2031 (Struktur)

1. **Netze:** 400-kV-Ring, Prizren–Tetovo, Albania–Kosova, SCADA/EMS, Transformatoren
   [Q3][Q22].
2. **RES:** Kramovik 100 MW, KEK-Aschedeponie 100 MW, Akuo 98 MW, weitere Auktionen
   [Q16][Q17].
3. **Speicher:** 170 MW/340 MWh, danach 340 MW/680 MWh; klare Regeln für
   Sekundärregelung [Q5][Q18].
4. **Effizienz:** Gebäude, Wärmepumpen, Verluste, Smart Meter [Q6].
5. **Wärme:** Termokos-Solar, Gjakova-Biomasse, Wärmepumpen statt Stromdirektheizung.
6. **Markt:** BSA reformieren, Tarifstruktur, gezielte Transfers, keine
   Breitensubvention [Q7].
7. **Just Transition:** Umschulung, Investitionen in Obiliq, „jobs first“ [Q5].

## 7. Kosten und Finanzierung

Das Modell rechnet annualisierte CAPEX (WACC 5 %, 25 Jahre) plus Brennstoff, Importe
und CO₂-Schattenpreis. Die Größenordnung für den Plan 2031 liegt bei rund
**0,7–0,8 Mrd. €** Modellkosten pro Jahr (ohne Netz- und Effizienzinvestitionen);
mit Netzen und Effizienz sind es eher **1,0–1,2 Mrd. €**. Das ist
keine Tarifprognose, sondern eine Vergleichsgröße. Die Investitionen sind über WBIF,
EIB, KfW, EBRD, MCC und private Auktionen finanzierbar [Q5].

**Wichtig:** Die teuerste Option ist nicht der Ausbau, sondern der Weiter-so-Betrieb mit
Winterimporten zu 270–540 €/MWh [Q10]. Jede vermiedene Import-kWh ist eine Investition
in das eigene System.

## 8. Offene Fragen

- **Kohleausstieg:** Wann? Die Strategie nennt kein Datum; Kosova A soll Reserve
  bleiben [Q5]. Ohne Datum gibt es keine Planungssicherheit für Investoren.
- **Gas:** Keine Infrastruktur, keine Strategie; ein Gaskraftwerk wäre eine neue
  Abhängigkeit [Q6].
- **Serbien:** Die Blockade ist politisch; eine technische Lösung allein reicht nicht
  [Q13].
- **Norden:** Messung, Abrechnung und Verluste sind ungelöst [Q1][Q6].
- **Daten:** Es fehlen öffentliche stündliche Last-, Erzeugungs- und Ausfall Daten in
  maschinenlesbarer Form. Das Modell nutzt Näherungen.

**Fazit:** Kosova kann den Winter sicherer machen, aber nicht mit einem einzelnen
Kraftwerk. Die Reihenfolge lautet: **Sofort reserve + Import + B1; danach Netze, RES,
Speicher und Effizienz; langfristig ein ehrlicher Ausstiegspfad.** Das ist teuer, aber
billiger als jeder weitere Dezember wie 2026.
