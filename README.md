# Wir retten Kosova — Energie, Netz und Winter

**Ein reproduzierbares Adäquanz- und Infrastrukturprojekt für Kosova.** Arbeitsgrundlage im Stil
von „Wir retten Österreich“, aber für ein Land, in dem die Versorgungslage im Winter 2026/27
akuter ist: alte Braunkohle, blockierte Grenzleitungen, hohe Importpreise und ein Stromsystem,
das im Dezember 2026 erstmals seit Jahren wieder planmäßig abschalten musste.

> **Sprache:** Deutsch und Shqip. Die albanische Fassung steht in
> [`README.sq.md`](README.sq.md); die Dokumente liegen parallel unter
> `04_Dokumente/de/` und `04_Dokumente/sq/`.

**Dashboard:** <https://blurbler2.github.io/wir-retten-kosova/> ·
**Repo:** <https://github.com/blurbler2/wir-retten-kosova>

---

## In 60 Sekunden

Kosova verbrauchte 2025 **6.944 GWh** Strom, erzeugte aber nur **5.298 GWh**. Fast **90 %** der
Erzeugung kamen aus den Braunkohlekraftwerken Kosova A und B. **1,96 TWh** mussten importiert
werden, zu durchschnittlich **121,56 €/MWh**. Die Spitzenlast lag bei **1.624 MW**, die
Mindestlast bei **317 MW** — an einem einzigen Tag kann das System also mehr als das Fünffache
seiner nächtlichen Last brauchen.

Im Dezember 2026 wurde die Lage kritisch: Block **B1** von Kosova B war seit April wegen des
EU-finanzierten Filter- und DeNOx-Projekts offline, die Fertigstellung verzögerte sich über den
25. November hinaus. Am **10. Dezember 2026** ordnete KOSTT rotierende Abschaltungen an. Die
verfügbare Leistung lag bei rund **635 MW**, die Last bei **1.370 MW** und mehr. Allein in den
ersten acht Dezembertagen kosteten Importe rund **40 Mio. €**.

| Kennzahl | Wert | Quelle |
|---|---:|---|
| Stromnachfrage 2025 | 6.944 GWh | ERO 2025 |
| Eigenerzeugung 2025 | 5.298 GWh | ERO 2025 |
| davon Braunkohle | 4.687 GWh | ERO 2025 |
| Importe 2025 | 1.964 GWh | ERO 2025 |
| Nettoimport 2025 | 1.588 GWh | ERO 2025 |
| Spitzenlast 2025 | 1.624 MW (31.12., 18:00) | ERO 2025 |
| Mindestlast 2025 | 317 MW (07.06., 06:00) | ERO 2025 |
| Betriebsbereite Leistung | 1.249 MW | ERO 2025 |
| Adäquanzquote | 76,9 % der Spitzenlast | ERO 2025 |
| Verteilnetzverluste | 995 GWh (15,05 %) | ERO 2025 |
| CO₂ Stromsektor 2025 | 5,31 Mt (903 g/kWh) | Ember 2026 |
| Haushaltstarif 2025 | 8,17 ct/kWh (ohne MwSt.) | ERO 2025 |
| Energiearmut | 40,2 % können Wohnung nicht warm halten | OECD 2025 |
| Importe Jan–Okt 2026 | 205,3 Mio. € | Zoll/Reporteri 2026 |

## Warum das Projekt?

Das österreichische Original fragt: Wie kommt ein reiches Land mit 292 TWh Endenergie und einem
stabilen Netz bis 2040 auf null? Kosova ist der Gegenfall: **1,6 Millionen Menschen** [Q6], ein
Stromsystem von der Größe eines österreichischen Bundeslands, ein einziges großes
Erzeugungszentrum bei Obiliq und Grenzen, die politisch blockiert werden können.

Die Frage ist nicht „Wie dekarbonisieren wir in Ruhe bis 2050?“, sondern:

1. **Wie hält das System den nächsten Winter?** Reserve, Brennstoff, Importkapazität, Lastmanagement.
2. **Wie wird daraus kein Dauerprovisorium?** PV, Wind, Speicher, Netz, Wärmewende.
3. **Wer zahlt, und wer verliert?** 3.297 bis 4.000 Beschäftigte im Kohlesektor [Q5][Q24], einkommensschwache
   Haushalte, Industrie im liberalisierten Markt.
4. **Was heißt das elektrotechnisch?** Ein 1,6-GW-System mit 339-MW-Blöcken, niedriger Trägheit,
   hohen Verlusten und blockierten 400-kV-Leitungen ist kein kleines Österreich.

## Die vier Hintergründe

### Geopolitisch

Kosova ist nicht Teil der EU, aber Vertragspartei der **Energiegemeinschaft** und an den
europäischen Strommarkt gekoppelt. KOSTT ist eine eigenständige Regelzone innerhalb des
Kosova-Albanien-Regelblocks [Q1]. Die **400-kV-Leitungen nach Serbien** (Niš–Kosova B, Kruševac–Podujevo)
sind kommerziell nicht nutzbar: Serbiens Übertragungsnetzbetreiber EMS setzt keine
Grenzkapazität fest. Die Energiegemeinschaft eröffnete das Verfahren **ECS-02/21**; die Frist
**1. Juli 2026** verstrich ohne Umsetzung. Kosova erhöhte im Gegenzug die Kapazität mit Albanien
um 150 MW und mit Nordmazedonien und Montenegro um je 100 MW. Am 16. November 2026 verbot die
Regierung den Stromhandel mit Unternehmen, die mit Serbien verbunden sind, und verhängte einen
**60-Tage-Energienotstand**. Das ist keine technische Frage mehr, sondern eine
Sicherheitsfrage: Wer im Winter Strom braucht, verhandelt über Leitungen, nicht über Preise.

Dazu kommt die Westbalkan-Gasfrage: Die USA drängen auf LNG-Korridore über die Adria und
Griechenland, Deutschland und die EU auf erneuerbare Erzeugung. Kosova hat **keine
Gasinfrastruktur** und plant laut EU-Bericht 2026 auch keine. Ein Gaskraftwerk wäre also kein
„Backup“, sondern eine neue Importabhängigkeit mit neuer Infrastruktur.

### Wirtschaftlich

Die Stromrechnung ist ein Makrofaktor. 2025 kosteten die Importe rund **239 Mio. €** (1,964 TWh ×
121,56 €/MWh); von Januar bis Oktober 2026 waren es bereits **205 Mio. €**, im Dezember kamen
**40 Mio. €** in acht Tagen dazu. Die OECD schätzt die implizite Subvention durch niedrige
Strompreise für 2018–2023 auf **2,2 Mrd. €**, die direkte Finanzhilfe auf **608 Mio. €**; 2022
waren das **2,8 % des BIP**. Gleichzeitig liegt der Haushaltspreis mit **8,17 ct/kWh** weit unter
dem EU-Niveau. Der Tarif ist sozialpolitisch heikel: **40,2 %** der Menschen können ihre Wohnung
nicht angemessen warm halten, **49,4 %** hatten 2021 Zahlungsrückstände bei Versorgern. Eine
reine Marktöffnung ohne zielgerichtete Hilfe würde die Ärmsten treffen, nicht die Industrie.

Wachstum: BIP 2025 rund **12,4 Mrd. USD** [Q20], real **+3,6 %**, Inflation **3,9 %** (2026 zeitweise
über 7 %). Arbeitslosigkeit **10,9 %**, Jugendarbeitslosigkeit **19,5 %**, Erwerbsbeteiligung nur
**49,2 %**. Die Energieintensität ist **3,6-mal** so hoch wie im EU-Schnitt. Strom ist also nicht
nur ein Kostenfaktor, sondern ein Standortfaktor: Wer im liberalisierten Markt kauft, zahlt die
Winterknappheit direkt.

### Ökologisch

Braunkohle ist der dominante Emissionspfad: 2025 wurden **7,34 Mt** Lignit verbraucht, der
Stromsektor emittierte **5,31 Mt CO₂** bei **903 g/kWh** — einer der höchsten Werte Europas.
Kosova A (1962–1975) und Kosova B (1983/84) sind alt, häufig außer Betrieb und hatten 2021
Staubemissionen bis zum **Vierfachen** der Grenzwerte. Die **NOx-Emissionen** lagen 2023
**2,73-mal** über der NERP-Obergrenze. Die EU finanzierte deshalb Elektrofilter und DeNOx für B1;
die Fertigstellung ist genau das Projekt, das im Winter 2026 fehlt. FGD für SO₂ und die
Stilllegung der nicht betriebenen A-Blöcke stehen noch aus.

Gesundheit: Die WHO schätzt **1.150 Todesfälle pro Jahr** durch PM2,5 in Kosova, davon **758
vermeidbar**. Prishtina und Obiliq gehören zu den belastetsten städtischen Räumen der Region.
Dazu kommen Aschedeponien, Grundwasser, Flächenverbrauch und die Frage, was mit 3.297–4.000
Beschäftigten passiert [Q5][Q24]. Der **Just Transition Roadmap** (Juni 2026) setzt auf „jobs first“:
Weiterbildung, neue Erzeugung, wirtschaftliche Diversifizierung in Obiliq und Fushë Kosova —
aber ohne festes Kohle-Ausstiegsdatum.

### Elektrotechnisch

Kosova ist ein **50-Hz-System** im kontinentalen ENTSO-E-Verbund, mit **400/220/110 kV**-
Übertragungsnetz, 37–38 Umspannwerken und rund **6.400 MVA** Transformatorkapazität. Die
Besonderheit ist die Größe: Bei **1.624 MW** Spitzenlast ist ein **339-MW-Block** rund **21 %**
der Last. Fällt B1 im Winter aus, fehlt nicht „etwas Erzeugung“, sondern ein Fünftel der
gesicherten Leistung. Die verbleibenden Blöcke A3, A4, A5 und B2 liefern real nur rund
**635 MW**; die technische Mindestlast der Kohle liegt bei etwa **735 MW** (A+B). Nachts, bei
317 MW Last, muss das System also exportieren oder abregeln; tagsüber importiert es. Das erklärt
die scheinbar paradoxen **gleichzeitigen Importe und Exporte**.

Weitere technische Punkte:

- **N-1:** Das Netz erfüllt laut ERO die N-1-Regel auf allen Hochspannungsebenen. Die
  Erzeugungsadäquanz tut das nicht: 1.249 MW betriebsbereite Leistung gegen 1.624 MW Spitze.
- **Trägheit:** Wenig rotierende Masse, hoher Inverter-Anteil, große Lastsprünge. Frequenz- und
  Spannungsstabilität werden mit jeder PV- und Windanlage anspruchsvoller.
- **Verluste:** 15,05 % technische Verteilnetzverluste (995 GWh) plus kommerzielle Verluste,
  besonders im Norden. Das ist doppelt so hoch wie in der EU.
- **Regelreserve:** KOSTT betreibt den Kosova-Albanien-Regelblock; 45 MW der geplanten
  170-MW-Batterie sind für Sekundärregelung reserviert.
- **Grenzkapazität:** 400 kV nach Albanien, Nordmazedonien, Montenegro und Serbien; 220 kV nach
  Albanien und Serbien; zwei 110-kV-Leitungen nach Serbien. Die serbischen 400-kV-Leitungen sind
  kommerziell auf null.
- **Transit:** 2.370 GWh (28 % der Nachfrage) flossen 2025 im Transit durch Kosova. Das Netz ist
  also nicht nur für das eigene Land da; es ist regionaler Korridor.

## Was du persönlich tun kannst

Wenn du ein Haus in Kosova hast, ist die Reihenfolge wichtiger als die Technik:
**Hülle → Heizung → PV → Batterie/Backup → Gemeinschaft.** Die Langfassung mit Kosten,
Förderungen, Net-Billing und typischen Fehlern steht in
[`04_Dokumente/de/09_Persoenlicher-Beitrag.md`](04_Dokumente/de/09_Persoenlicher-Beitrag.md).
Kurz: erst dämmen und effizient heizen, dann 3–7 kWp PV für den Eigenverbrauch, Batterie
nur für Backup, keine überdimensionierte Einspeisung.

## Das Modell

`02_Modell/` enthält ein stündliches Adäquanzmodell über **8 Wetterjahre (2018–2025)** und
**70.128 Stunden**. Es ist kein Marktmodell und keine Netzlastflussrechnung. Es prüft, ob
Erzeugung, Speicher und Importe die Last in jeder Stunde decken.

- **Nachfrage:** Jahresprofil 2025, kalibriert auf 6.944 GWh und 1.624 MW Spitze; Temperaturgang
  aus Prishtina.
- **Solar:** Globalstrahlung und Temperaturderating, Prishtina.
- **Wind:** ERA5-Wind 100 m, Kitka, auf die belegte Erzeugung 2025 (370 GWh) kalibriert.
- **Wasser:** 240 GWh, Monatsprofil; Ujmani und Laufwasser.
- **Kohle:** effektiv verfügbare Leistung, Mindestlast; keine Unit-Commitment-Details.
- **Batterie:** 170 MW / 340 MWh, 94 % einseitiger Wirkungsgrad.
- **Import/Export:** Grenzkapazität, keine Preisoptimierung.
- **Reserve:** Demand Response / Notstrom, nur bei Knappheit.

Ergebnisse (Auszug, `02_Modell/ergebnisse.md`). Die Szenarien sind eigene Modellsetzungen;
„Plan 2031“ ist kein Regierungsbeschluss:

| Szenario | LOLE max | Jahre ≤ 3 h | EENS max | Nettoimport | RES-Anteil | CO₂ |
|---|---:|---:|---:|---:|---:|---:|
| Heute 2025 | 0 h | 8/8 | 0 GWh | 1,70 TWh | 8,5 % | 4,89 Mt |
| Dezember 2026 (B1 aus) | 401 h | 0/8 | 40,9 GWh | 1,14 TWh | 8,5 % | — |
| Plan 2031 | 2 h | 8/8 | 0,1 GWh | 1,26 TWh | 33,4 % | — |
| Ohne Kohle 2035 | 947 h | 0/8 | 198,5 GWh | 4,13 TWh | 48,0 % | — |
| Maximalausbau | 229 h | 0/8 | 26,7 GWh | 4,26 TWh | 48,0 % | — |

**Lesart:** Der 3-h-Standard ist ein Planungsrichtwert, kein Naturgesetz. „Ohne Kohle 2035“
scheitert im Modell nicht am Jahresmittel, sondern an der Winterwoche: 1,2 GW Import, 340 MW
Batterie und 500 MW Reserve reichen nicht, wenn PV und Wind gleichzeitig schwach sind. Der
Maximalausbau mit 1,5 GW Import reduziert die Lücke auf 229 h, schließt sie aber nicht. Das ist
die zentrale Aussage: **Kosova kann nicht gleichzeitig aus der Kohle aussteigen und die
Importabhängigkeit senken, ohne mehr gesicherte Leistung, mehr Speicher oder mehr regionale
Kooperation.**

## Verzeichnis

```
02_Modell/
  stundensimulation.py      Stundenmodell, Dispatch, Metriken
  modell.py                 Szenarien, Kosten, ergebnisse.md/.csv
  dashboard_data.py         erzeugt 03_Dashboard/data.json
  annahmen.yaml             einzige Quelle für Szenarien und Kosten
  data/wetter_2018_2025.csv.gz  Open-Meteo/ERA5, 3 Standorte
03_Dashboard/               statisches GitHub-Pages-Dashboard (DE/SQ)
04_Dokumente/
  README.md                 Inhaltsverzeichnis DE/SQ
  de/01_Lagebild.md         Daten, Chronologie Dezember 2026
  de/02_Geopolitik.md       Energiegemeinschaft, Serbien, Gas, Albanien
  de/03_Wirtschaft.md       Importe, Tarife, Energiearmut, CBAM
  de/04_Oekologie.md        CO₂, Luft, Gesundheit, Just Transition
  de/05_Elektrotechnik.md   Frequenz, N-1, Netz, Verluste, Schutz
  de/06_Infrastruktur.md    Kraftwerke, Leitungen, Speicher, Projekte
  de/07_Szenarien-und-Massnahmen.md  Modell und Maßnahmen
  de/08_Quellen.md          vollständige Quellenliste [Q1]–[Q31]
  de/09_Persoenlicher-Beitrag.md  Haus, PV, Heizung, Backup, Reihenfolge
  sq/                       dieselben Kapitel auf Shqip
tests/                      Kalibrierung, Energiebilanz, Szenarien
.github/workflows/          CI und GitHub Pages
```

## Reproduzieren

```bash
uv sync
uv run python 02_Modell/modell.py
uv run python 02_Modell/dashboard_data.py
uv run pytest
```

`annahmen.yaml` ist die einzige Quelle für Szenarien und Kosten. Die Wetterdaten sind
eingecheckt; das Modell braucht keinen Netzzugang.

## Quellen (Auswahl)

1. **ERO (2026):** *Annual Report 2025.* Prishtina.
   [PDF](https://www.ero-ks.org/zrre/sites/default/files/Publikimet/Raportet%20Vjetor/ERO_Annual%20Report%202025%20-_0.pdf)
2. **KOSTT (2026):** *Installed capacities of generation 2026.*
   [PDF](https://kostt.com/Content/ViewFiles/Transparency/BasicMarketDataOnGeneration/Kapacitetet%20e%20instaluara%20te%20njesive%20gjeneruese.pdf)
3. **KOSTT (2025):** *Transmission Development Plan 2025–2034.*
   [PDF](https://kostt.com/Content/ViewFiles/Index/EN/Transmission%20Development%20Plan%202025-2034.pdf)
4. **Ministerium für Wirtschaft (2023):** *Energy Strategy 2022–2031.*
   [PDF](https://me.rks-gov.net/wp-content/uploads/2023/04/Energy-Strategy-of-the-Republic-of-Kosovo-2022-2031-1-1.pdf)
5. **Regierung Kosovas (2026):** *Just Transition Roadmap.*
   [PDF](https://me.rks-gov.net/wp-content/uploads/2026/06/JUST-TRANSITION-ROADMAP.pdf)
6. **Europäische Kommission (2026):** *Kosova Report 2026*, SWD(2026) 692.
   [PDF](https://enlargement.ec.europa.eu/document/download/fbf2d883-1d14-4e09-8aba-c904ba0d5d9b_en?filename=kosovo-report-2026.pdf)
7. **OECD (2025):** *Energy Prices and Subsidies in the Western Balkans.*
   [PDF](https://www.oecd.org/content/dam/oecd/en/publications/reports/2025/05/energy-prices-and-subsidies-in-the-western-balkans_41eed42b/082ea26a-en.pdf)
8. **Ember (2026):** *Electricity data 2025.* [Daten](https://ember-energy.org/data/)
9. **KOSTT/KEDS/KESCO (10.12.2026):** rotierende Abschaltungen.
   [Bericht](https://pamfleti.net/english/kosova/kosova-perballet-me-mungese-te-energjise-nisin-nderprerjet-me-orar-i366139)
10. **Vreme (10.12.2026):** B1-Ausfall, 30 % Produktionsverlust, Importkosten.
    [Bericht](https://vreme.com/en/ekonomija/kosovo-problem-termoelektrana-uvozi-struja-kurti-eu/)
11. **Reporteri (13.11.2026):** 205 Mio. € Importe Jan–Okt 2026.
    [Bericht](https://reporteri.net/sq/lajme/paralajmerime-per-dimer-te-veshtire-me-rrymen-bizneset-dhe-qytetaret-perballe-kostove-te-larta/)
12. **MrEast (18.08.2026):** Serbien blockiert Grenzkapazität.
    [Bericht](https://www.mreast.eu/2026/08/kosovo-presses-eu-as-serbia-withholds-grid-access/)
13. **IntelliNews (16.11.2026):** 60-Tage-Energienotstand.
    [Bericht](http://www.intellinews.com/kosovo-bans-electricity-trading-by-companies-linked-to-serbias-declares-60-day-energy-emergency-485434?source=kosovo)
14. **WHO/HEAL (2021):** Luftqualität und Gesundheit in Prishtina.
    [PDF](https://www.env-health.org/wp-content/uploads/2021/12/AQ_City_briefings_Pristina.pdf)
15. **Weltbank (2024):** *Kosova Country Compendium*, Braunkohlereserven.
    [PDF](https://documents1.worldbank.org/curated/en/099100324121037634/pdf/P17920519a54a30bb1abe41c87eaa27d582.pdf)

Die vollständige, mit Seitenzahlen belegte Liste steht in
[`04_Dokumente/de/08_Quellen.md`](04_Dokumente/de/08_Quellen.md).

## KI-Hinweis

Für dieses Projekt wurden KI-Werkzeuge für Recherche, Code und Text verwendet. Die Inhalte wurden
redaktionell geprüft; alle Modellzahlen sind über das offene Repo und `annahmen.yaml`
reproduzierbar. Fehler bitte als [GitHub-Issue](https://github.com/blurbler2/wir-retten-kosova/issues)
melden.
