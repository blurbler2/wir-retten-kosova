# 06 — Infrastruktur: Was steht, was fehlt

**Kernaussage:** Kosova hat eine vollständige, aber alternde Kette von der Mine über die
Kraftwerke und das Übertragungsnetz bis zur Verteilung. Die Infrastruktur ist nicht
„unterentwickelt“ im Sinne von fehlend, sondern **überaltert, unterdimensioniert und
politisch blockiert**. Die Liste unten ist die Grundlage für jede Sanierungs- und
Ausbauentscheidung [Q1][Q2][Q3].

## 0. Überblick

```mermaid
flowchart LR
  A["Kosova A<br/>365 MW real"] --> T["Übertragungsnetz<br/>400/220/110 kV"]
  B["Kosova B<br/>580 MW real"] --> T
  H["Hydro<br/>136 MW"] --> T
  W["Wind<br/>137 MW"] --> T
  S["Solar<br/>~48 MW"] --> D["Verteilnetz<br/>KEDS"]
  T --> D
  T <--> AL["Albanien 400 kV"]
  T <--> MK["Nordmazedonien 400 kV"]
  T <--> ME["Montenegro 400 kV"]
  T -. blockiert .-> RS["Serbien 400 kV"]
  BAT["Batterie<br/>170 MW"] --> D
  D --> L["Last<br/>1.624 MW Spitze"]
```



### Kohle

| Anlage | Blöcke | Installiert | Real verfügbar | Baujahr | Status |
|---|---|---:|---:|---|---|
| Kosova A | A1/A2 | 190 MW | 0 | 1962/64 | stillgelegt |
| Kosova A | A3 | 200 MW | 120 MW | 1970 | in Betrieb, Reserve |
| Kosova A | A4 | 200 MW | 120 MW | 1971 | in Betrieb |
| Kosova A | A5 | 210 MW | 125 MW | 1975 | in Betrieb |
| Kosova B | B1 | 339 MW | 280 MW | 1983 | 2026 wegen ESP/DeNOx offline |
| Kosova B | B2 | 339 MW | 300 MW | 1984 | in Betrieb |
| **Summe** | | **1.478 MW** | **945 MW** | | [Q2] |

Die technische Mindestlast liegt bei rund **735 MW** für A+B. Die real verfügbare
Leistung ist niedriger als die Nennleistung, weil die Blöcke gealtert sind und häufig
ausfallen. 2025 liefen A3/A4/A5/B2 nur zwischen 55,6 % und 64,1 % der Jahresstunden;
B1 lief 84,6 %, fiel aber 2026 aus [Q1].

### Erneuerbare

| Technologie | Installiert | Erzeugung 2025 | Anmerkung |
|---|---:|---:|---|
| Hydro | 135,9 MW | 240 GWh | Ujmani 35 MW, Lumbardhi-Kaskade, EGU Belaja/Decani, Klein-HPP |
| Wind | 137,2 MW | 370 GWh | Kitka 32,4 MW, Sowi Selaci 103,4 MW |
| Solar | ca. 48 MW (2025) | ca. 20–60 GWh | 26 MW (2024) + 21,48 MW (2025); Prosumer separat |
| Biomasse/BHKW | 1,12 MW | — | Fernwärme Gjakova |
| **Summe RES** | **ca. 339 MW** | **ca. 611 GWh** | [Q2][Q5][Q6] |

Die Zahlen für Solar schwanken je nach Abgrenzung: KOSTT listet 14 MW im Verteilnetz,
die ERO 26 MW (2024), der Just Transition Roadmap 26,0 MW (2024) und 21,48 MW neu (2025).
Die Differenz sind Prosumer-Anlagen und unterschiedliche Stichtage. Das Modell nutzt
48 MW als Näherung für 2025.

## 2. Speicher

- **Batterie:** 170 MW / 340 MWh, MCC-finanziert, davon 45 MW für Sekundärregelung;
  Projekt 2024 ausgeschrieben, Umsetzung läuft [Q5][Q18].
- **Pumpspeicher:** Kein nennenswerter Pumpspeicher. Ujmani ist ein
  Speicherkraftwerk mit begrenztem Volumen, kein Pumpspeicher.
- **Wasserstoffspeicher:** Keine Infrastruktur; H₂ ist langfristig eine Option, nicht
  eine kurzfristige Reserve.
- **Demand Response:** Gering; Industrie und Haushalte sind nicht systematisch
  steuerbar.

## 3. Übertragungsnetz

| Spannung | Umfang | Funktion |
|---|---|---|
| 400 kV | 4 Leitungen, 308 km | Kuppelstellen AL, MK, ME, RS; Transit |
| 220 kV | 17 Leitungen, 741 km | AL, RS, interne Korridore |
| 110 kV | 81 Leitungen, 1.554 km | Regionale Verteilung/Übertragung |
| Umspannwerke | 37–38 | 400/220/110 kV |
| Transformatoren | ca. 6.400 MVA | [Q3][Q30] |

**Grenzstellen:**

- 400 kV: Albanien, Nordmazedonien, Montenegro, Serbien (2 Leitungen, blockiert).
- 220 kV: Albanien, Serbien.
- 110 kV: Serbien (2 Leitungen).

**Wichtige Projekte:**

- **Reconfiguration 400-kV-Ring / Albania–Kosova** (PECI E06) [Q22].
- **Prizren–Tetovo** (400 kV, Nordmazedonien), Planung [Q13].
- **Malisheva 220/35/20 kV**, Bau [Q3].
- **Dragash 110 kV**, Prizren 2, Fushë Kosova, Ferizaj 3 [Q3].
- **SCADA/EMS-Erneuerung** und Telecom-Migration [Q3].
- **Shunt-Reaktor 100 MVar** in Ferizaj 2 [Q3].

## 4. Verteilnetz

KEDS betreibt 35 kV, 10(20) kV, 6 kV und 0,4 kV. 2025 wurden 45 Abgänge von 10 kV auf
20 kV umgestellt; das verdoppelt die Kapazität, reduziert Verluste und ermöglicht
Ringschlüsse [Q1]. Die technischen Verluste lagen bei 995 GWh (15,05 %) [Q1].
Smart Meter werden im Norden installiert; die vollständige Abdeckung ist offen [Q6].

## 5. Wärme

- **Termokos (Prishtina):** 140 MW_th KWK aus Kosova B, 120 MW_th Heizwerk,
  14 MW_th Klinik; 2024/25 362 GWh_th erzeugt, 326 GWh_th geliefert [Q1].
- **Gjakova:** 15 MW_th Biomasse/BHKW, 2024/25 20,2 GWh_th [Q1].
- **Solar4Kosova:** 30 MW_th solarthermisch, 50 MW_th Netzausbau, 38.000 neue
  Anschlüsse [Q5].
- **Haushalte:** überwiegend Holz, Strom, teils Lignit; Gebäude schlecht isoliert.

## 6. Gas und Öl

- **Gas:** keine Pipelines, keine Verteilnetze, keine Speicher. Die EU-Kommission
  stellt fest, dass Kosova keine Gasinfrastruktur plant [Q6].
- **Öl:** Treibstoffe werden importiert, hauptsächlich über albanische Adriahäfen;
  strategische Vorräte sind nicht konform mit dem EU-Acquis [Q6].
- **Kohle:** Tagebau Sibovc bei Obiliq; Versorgung der Kraftwerke per Band.

## 7. Was als Nächstes gebaut wird

| Projekt | Kapazität | Status | Quelle |
|---|---:|---|---|
| Kramovik Solar | 100 MW | Baustart Juli 2026, PPA 48,88 €/MWh | [Q6][Q17] |
| KEK-Solar auf Aschedeponie | 100 MW | Finanzierung WBIF/EIB/KfW, 104 Mio. € | [Q5] |
| Akuo Wind | 98 MW | Auktion gewonnen, 75,94 €/MWh | [Q16] |
| Batterie | 170 MW / 340 MWh | MCC, 236,7 Mio. USD | [Q5][Q18] |
| Albania–Kosova 400 kV | Verstärkung | PECI, Planung | [Q22] |
| Prizren–Tetovo 400 kV | neue Leitung | Planung | [Q13] |
| B1 ESP/DeNOx | Umweltnachrüstung | seit April 2026, verzögert | [Q6][Q27] |
| B1/B2 Turbinen | +30 MW, Lebensdauer | Modernisierung | [Q7] |

## 8. Infrastruktur als Engpass

Die Liste zeigt: Es fehlt nicht an Projekten, sondern an **Reihenfolge, Finanzierung und
Genehmigung**. Der Kramovik-Solarpark wurde 2024 gewonnen und erst im Juli 2026 begonnen
[Q6]. Die Windauktion 2024/26 zog sich über zwei Jahre [Q16][Q28]. B1 sollte im November
2026 fertig sein und ist es nicht [Q10].

Für die Versorgungssicherheit zählt nicht die Ankündigung, sondern der Netzanschluss.
Deshalb misst das Dashboard den Beitrag einer Technologie in **gesicherter Leistung**
und **Stundenenergie**, nicht in MW-Pressemeldungen.
