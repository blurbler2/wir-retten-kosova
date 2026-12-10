# 05 — Elektrotechnik: Warum ein 339-MW-Block ein Fünftel ist

**Kernaussage:** Kosova ist kein „kleines Österreich“, sondern ein kleines
Synchronsystem mit großen Maschinen. Bei 1.624 MW Spitzenlast ist ein 339-MW-Block rund
21 % der Last. Die Netzfrequenz, die Regelreserve und die N-1-Sicherheit hängen deshalb
stärker von einzelnen Anlagen ab als in großen Systemen [Q1][Q2][Q3].

## 1. Frequenz und Synchrongebiet

Kosova liegt im **kontinentalen ENTSO-E-Synchrongebiet** mit 50 Hz. Alle Generatoren
drehen sich im Takt der Netzfrequenz; die Frequenz ist ein Maß für das Gleichgewicht
von Erzeugung und Verbrauch:

$$
\Delta f \approx \frac{\Delta P}{K}
$$

Dabei ist $\Delta P$ die plötzliche Wirkleistungsänderung und $K$ die
Netzkennlinie (Leistungs-Frequenz-Verhalten) des Verbundnetzes. Für Kontinentaleuropa
liegt $K$ in der Größenordnung von 15.000–20.000 MW/Hz. Ein Ausfall von 339 MW würde,
rein physikalisch und ohne Regelung, die Frequenz um etwa

$$
\Delta f \approx \frac{339\,\text{MW}}{15.000\,\text{MW/Hz}} \approx 0{,}023\,\text{Hz}
$$

senken. Das klingt klein, ist aber groß: Der Normalbetrieb schwankt um ±0,02 Hz. Deshalb
greifen **Primärregelung** (Sekunden), **Sekundärregelung** (Minuten) und
**Tertiärregelung** (15 Minuten) gestaffelt ein. In einem kleinen System ist der
Frequenzabfall nach dem Ausfall des größten Blocks größer, weil weniger rotierende Masse
und weniger Reserve vorhanden sind.

**Trägheit** ist die gespeicherte Rotationsenergie der Turbinen. Sie bestimmt, wie schnell
die Frequenz fällt (RoCoF, rate of change of frequency). Wenig Trägheit bedeutet:

- größere Frequenzabweichungen,
- höhere Anforderungen an die Regelung,
- Risiko von Schutzauslösungen und Lastabwurf,
- schwierigere Integration von inverterbasierten PV- und Windanlagen.

Kosova hat relativ wenig Trägheit, weil die Kohleblöcke alt und die RES-Anteile
wachsen. Batterien können synthetische Trägheit und schnelle Frequenzregelung liefern;
die geplante 170-MW-Batterie mit **45 MW für Sekundärregelung** ist genau dafür relevant
[Q5].

## 2. Adequanz, Sicherheit und N-1

Drei Begriffe werden oft verwechselt:

| Begriff | Frage | Kosova-Befund |
|---|---|---|
| **Adäquanz** | Reichen Erzeugung, Speicher und Importe, um die Last in jeder Stunde zu decken? | 1.249 MW betriebsbereit gegen 1.624 MW Spitze = 76,9 % [Q1] |
| **N-1** | Bleibt das Netz nach Ausfall eines Betriebsmittels stabil? | Übertragungsnetz erfüllt N-1 laut ERO [Q1] |
| **Versorgungssicherheit** | Bleibt die Versorgung auch bei Knappheit, Wetter und Politik stabil? | Im Winter 2026/27 nein [Q9][Q10] |

Das Netz kann also N-1-fest sein, während die Erzeugung nicht adäquat ist. Genau das ist
die Situation: Die Leitungen halten den Ausfall einer Leitung aus, aber die Kraftwerke
halten den Ausfall eines Blocks nicht aus.

## 3. Netzstruktur

Kosova hat **400/220/110 kV**-Übertragungsnetz, **35/10(20)/6/0,4 kV**-Verteilung und
37–38 Umspannwerke. Die Transformatorsumme liegt bei rund **6.400 MVA** [Q3].

| Ebene | Funktion | Kosova |
|---|---|---|
| 400 kV | Übertragung, Kuppelstellen, Transit | Albanien, Nordmazedonien, Montenegro, Serbien |
| 220 kV | Regionale Übertragung | Albanien, Serbien, interne Korridore |
| 110 kV | Verteilung/Übertragung, Stadtversorgung | 81 Leitungen, 1.554 km [Q3] |
| 35/20/10 kV | Mittelspannung | KEDS, Umstellung 10→20 kV |
| 0,4 kV | Niederspannung | Haushalte, Gewerbe |

Die 400-kV-Leitungen nach Serbien sind physisch vorhanden, aber kommerziell auf null
[Q13]. Die 400-kV-Leitung nach Albanien und die geplanten Verstärkungen (Prizren–Tetovo,
Albanien–Kosova) sind die eigentliche Entwicklungsachse [Q22].

**Transit:** 2025 flossen **2.370 GWh** (28 % der Nachfrage) im Transit durch Kosova
[Q1]. Das Netz ist also ein regionaler Korridor. Transit erhöht die Verluste, die
Netzbelastung und den Verschleiß, bringt aber auch Einnahmen über das
ITC-Mechanismus.

## 4. Last, Erzeugung und Dispatch

Die stündliche Bilanz hat drei charakteristische Muster:

1. **Tagesgang:** Morgen- und Abendspitze, nachts Minimum. Die Spitze ist im Winter
   etwa doppelt so hoch wie im Sommer [Q7].
2. **Saison:** Dezember/Januar Spitze, Juni Minimum. 2025: 930 GWh im Dezember,
   440 GWh im Juni [Q1].
3. **Import/Export gleichzeitig:** Tagsüber importiert Kosova, nachts exportiert es,
   weil die Kohle nicht unter ihre Mindestlast kann [Q1][Q2].

Das Modell in `02_Modell/` bildet diese Muster ab. Es ist kein Lastflussmodell; es
prüft die Energie- und Leistungsbilanz. Für die Netzbetriebsführung braucht es
zusätzlich:

- **Lastflussrechnung** (Wirk- und Blindleistung, Spannungshaltung),
- **Kurzschlussrechnung** (Schutzauslegung, Anlagenfestigkeit),
- **Stabilitätsanalyse** (Rotordrehzahl, Spannung, Frequenz),
- **Prognose** (Last, PV, Wind) und **Reservebeschaffung**,
- **SCADA/EMS** und Cybersecurity.

## 5. Blindleistung, Spannung und Schutz

Wirkleistung ist die Arbeit, Blindleistung ist die Magnetisierung von Motoren,
Transformatoren und Leitungen. Ohne Blindleistungsmanagement sinkt die Spannung, und
Anlagen fallen aus. In einem langen 110-kV-Netz mit vielen verteilten PV-Anlagen wird
die Spannungshaltung schwieriger, weil PV-Anlagen meist keine Blindleistung liefern.

Kosova plant **Shunt-Reaktoren** (100 MVar in Ferizaj 2) und den Ersatz von
Transformatoren [Q3]. Das sind klassische Maßnahmen gegen Spannungs- und
Blindleistungsprobleme. Dazu kommen:

- **Schutzkonzepte** (Distanzschutz, Differentialschutz, Überstrom),
- **Netzleittechnik** (SCADA/EMS-Erneuerung, RTUs, Kommunikation),
- **Cyber-Sicherheit** (Segmentierung, Zugriffskontrolle, Notfallübungen).

Ein Ausfall der Netzleittechnik ist kein Stromausfall, aber er kann ihn auslösen, wenn
die Operatoren keine Übersicht mehr haben.

## 6. Verluste

Die Verteilnetzverluste lagen 2025 bei **995 GWh** oder **15,05 %** der Verteilnachfrage
[Q1]. Die Übertragungsverluste lagen bei **1,41 %** [Q1]. Nach Bankwatch betrugen die
gesamten Übertragungs- und Verteilverluste 2024 **1.614 GWh** bei 8.170 GWh Verbrauch,
also **19,75 %** [Q23]. Das ist mehr als das Doppelte des EU-Niveaus.

Verluste entstehen durch:

- technische Verluste (Widerstand, Transformatoren, Blindleistung),
- nicht abgerechnete Mengen (Messfehler, illegale Anschlüsse),
- kommerzielle Verluste (Zahlungsausfälle, Norden),
- Netzengpässe und Umwege.

Jede eingesparte kWh Verlust ist billiger als eine neue kWh Erzeugung. Deshalb sind
Netzinvestitionen und Messsysteme (Smart Meter) keine Nebensache, sondern
Versorgungssicherheit.

## 7. Was technisch fehlt

| Lücke | Wirkung | Lösung |
|---|---|---|
| Keine gesicherte Leistung über der Spitze | Lastabwurf im Winter | Reserve, Demand Response, Speicher |
| Ein 339-MW-Block als N-1-Kriterium | 21 % der Last fallen aus | zuverlässigere Blöcke, kleinere Einheiten, Import |
| Wenig Trägheit | Frequenzabfall | Batterien, Synchrongeneratoren, Regelung |
| Hohe Verluste | verschwendete Energie | Netz, Messung, Diebstahlbekämpfung |
| Blockierte 400-kV-Leitungen | teure Umwege | Energiegemeinschaft, Alternativen |
| SCADA/EMS veraltet | Betriebsrisiko | Erneuerung, Cyber-Härtung |

**Fazit:** Die Elektrotechnik erklärt, warum „mehr PV“ allein nicht reicht. PV liefert
Energie, aber keine gesicherte Leistung in der Dunkelflaute. Wind liefert Energie, aber
nicht garantiert in der Kältewelle. Kohle liefert gesicherte Leistung, aber zu hohen
ökologischen und politischen Kosten. Die Lösung ist ein Mix aus gesicherter Leistung,
Speicher, Netzen und flexibler Nachfrage — und ein ehrlicher Umgang mit den Grenzen.
