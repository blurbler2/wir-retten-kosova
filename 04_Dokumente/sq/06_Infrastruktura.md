# 06 — Infrastruktura: çfarë ekziston, çfarë mungon

**Mesazhi kryesor:** Kosova ka një zinxhir të plotë, por të vjetruar, nga miniera te
termocentralet, rrjeti i transmetimit dhe shpërndarja. Infrastruktura nuk mungon në
kuptimin absolut; është **e vjetër, e nëndimensionuar dhe politikisht e bllokuar**.
Lista më poshtë është baza për çdo vendim riparimi dhe zgjerimi [Q1][Q2][Q3].

## 0. Përmbledhje

```mermaid
flowchart LR
  A["Kosova A<br/>365 MW real"] --> T["Rrjeti i transmetimit<br/>400/220/110 kV"]
  B["Kosova B<br/>580 MW real"] --> T
  H["Hidro<br/>136 MW"] --> T
  W["Erë<br/>137 MW"] --> T
  S["Diell<br/>~48 MW"] --> D["Shpërndarja<br/>KEDS"]
  T --> D
  T <--> AL["Shqipëria 400 kV"]
  T <--> MK["Maqedonia e Veriut 400 kV"]
  T <--> ME["Mali i Zi 400 kV"]
  T -. bllokuar .-> RS["Serbia 400 kV"]
  BAT["Bateria<br/>170 MW"] --> D
  D --> L["Ngarkesa<br/>1.624 MW maksimum"]
```



### Qymyri

| Anla | Blloqe | Instaluar | Real | Viti | Gjendja |
|---|---|---:|---:|---|---|
| Kosova A | A1/A2 | 190 MW | 0 | 1962/64 | jashtë |
| Kosova A | A3 | 200 MW | 120 MW | 1970 | në punë, rezervë |
| Kosova A | A4 | 200 MW | 120 MW | 1971 | në punë |
| Kosova A | A5 | 210 MW | 125 MW | 1975 | në punë |
| Kosova B | B1 | 339 MW | 280 MW | 1983 | jashtë 2026 për ESP/DeNOx |
| Kosova B | B2 | 339 MW | 300 MW | 1984 | në punë |
| **Shuma** | | **1.478 MW** | **945 MW** | | [Q2] |

Minimumi teknik është rreth **735 MW** për A+B. Fuqia reale është më e ulët se nominalja,
sepse blloqet janë të vjetra dhe shpesh jashtë. Në 2025 A3/A4/A5/B2 punuan vetëm 55,6–64,1 %
të orëve; B1 84,6 %, por doli jashtë në 2026 [Q1].

### RES

| Teknologjia | Instaluar | Prodhimi 2025 | Shënim |
|---|---:|---:|---|
| Hidro | 135,9 MW | 240 GWh | Ujmani 35 MW, kaskada Lumbardhi, EGU Belaja/Decani, HPP të vegjël |
| Erë | 137,2 MW | 370 GWh | Kitka 32,4 MW, Sowi Selaci 103,4 MW |
| Diell | rreth 48 MW (2025) | rreth 20–60 GWh | 26 MW (2024) + 21,48 MW (2025); prosumerët veç |
| Biomasë/BHKW | 1,12 MW | — | ngrohja e Gjakovës |
| **Shuma RES** | **rreth 339 MW** | **rreth 611 GWh** | [Q2][Q5][Q6] |

Shifrat e diellit ndryshojnë sipas përkufizimit: KOSTT liston 14 MW në shpërndarje, ERO
26 MW (2024), Roadmap 26,0 MW (2024) dhe 21,48 MW të reja (2025). Diferenca janë
prosumerët dhe datat e referencës. Modeli përdor 48 MW si përafrim për 2025.

## 2. Ruajtja

- **Bateri:** 170 MW / 340 MWh, financuar nga MCC, 45 MW për rregullim sekondar; ankanduar
  2024, zbatimi vijon [Q5][Q18].
- **Pompim:** nuk ka pompim të konsiderueshëm. Ujmani është hidrocentral me rezervuar të
  kufizuar, jo pompim.
- **Hidrogjen:** pa infrastrukturë; H₂ është opsion afatgjatë, jo rezervë afatshkurtër.
- **Demand response:** i ulët; industria dhe familjet nuk kontrollohen sistematikisht.

## 3. Rrjeti i transmetimit

| Tensioni | Shtrirja | Funksioni |
|---|---|---|
| 400 kV | 4 linja, 308 km | kufij AL, MK, MZ, RS; transit |
| 220 kV | 17 linja, 741 km | AL, RS, korridore të brendshme |
| 110 kV | 81 linja, 1.554 km | transmetim/shpërndarje rajonale |
| Nënstacione | 37–38 | 400/220/110 kV |
| Transformatorë | rreth 6.400 MVA | [Q3][Q30] |

**Pikat kufitare:**

- 400 kV: Shqipëri, Maqedoni e Veriut, Mal i Zi, Serbi (2 linja, të bllokuara).
- 220 kV: Shqipëri, Serbi.
- 110 kV: Serbi (2 linja).

**Projektet kryesore:**

- **Rikonfigurimi i unazës 400 kV / Shqipëri–Kosovë** (PECI E06) [Q22].
- **Prizren–Tetovo** (400 kV, Maqedoni e Veriut), planifikim [Q13].
- **Malisheva 220/35/20 kV**, ndërtim [Q3].
- **Dragash 110 kV**, Prizren 2, Fushë Kosovë, Ferizaj 3 [Q3].
- **Zëvendësimi i SCADA/EMS** dhe migrimi i telekomit [Q3].
- **Reaktor shunt 100 MVar** në Ferizaj 2 [Q3].

## 4. Rrjeti i shpërndarjes

KEDS operon 35 kV, 10(20) kV, 6 kV dhe 0,4 kV. Në 2025 u konvertuan 45 dalje nga 10 kV
në 20 kV; kjo dyfishon kapacitetin, ul humbjet dhe mundëson unaza [Q1]. Humbjet teknike
ishin 995 GWh (15,05 %) [Q1]. Matësit inteligjentë po instalohen në veri; mbulimi i plotë
është i hapur [Q6].

## 5. Ngrohja

- **Termokos (Prishtinë):** 140 MW_th KWK nga Kosova B, 120 MW_th termocentral ngrohjeje,
  14 MW_th klinika; 2024/25 prodhoi 362 GWh_th, dorëzoi 326 GWh_th [Q1].
- **Gjakova:** 15 MW_th biomasë/BHKW, 2024/25 20,2 GWh_th [Q1].
- **Solar4Kosova:** 30 MW_th diell termik, 50 MW_th zgjerim rrjeti, 38.000 banorë të re
  [Q5].
- **Familjet:** kryesisht dru, rrymë, ndonjëherë lignit; ndërtesa të paizoluara.

## 6. Gaz dhe naftë

- **Gaz:** pa tubacione, pa rrjet shpërndarjeje, pa depozita. Komisioni Evropian vëren se
  Kosova nuk planifikon infrastrukturë gazi [Q6].
- **Naftë:** karburantet importohen kryesisht nga portet e Adriatikut shqiptar; rezervat
  strategjike nuk përputhen me acquis-në e BE-së [Q6].
- **Qymyr:** miniera e Sibovcit pranë Obiliqit; furnizim me shirit transportues.

## 7. Çfarë ndërtohet më pas

| Projekti | Kapaciteti | Gjendja | Burimi |
|---|---:|---|---|
| Kramovik Solar | 100 MW | filloi korrik 2026, PPA 48,88 €/MWh | [Q6][Q17] |
| KEK solar mbi depozitë hiri | 100 MW | financim WBIF/EIB/KfW, 104 mln € | [Q5] |
| Akuo Wind | 98 MW | fitoi ankandin, 75,94 €/MWh | [Q16] |
| Bateri | 170 MW / 340 MWh | MCC, 236,7 mln USD | [Q5][Q18] |
| Shqipëri–Kosovë 400 kV | forcim | PECI, planifikim | [Q22] |
| Prizren–Tetovo 400 kV | linjë e re | planifikim | [Q13] |
| B1 ESP/DeNOx | mjedis | nga prilli 2026, i vonuar | [Q6][Q27] |
| B1/B2 turbina | +30 MW, jetëgjatësi | modernizim | [Q7] |

## 8. Infrastruktura si pengesë

Lista tregon: nuk mungojnë projektet, por **radha, financimi dhe leja**. Parku solar i
Kramovikut u fitua në 2024 dhe filloi vetëm në korrik 2026 [Q6]. Ankandi i erës 2024/26
zgjati dy vjet [Q16][Q28]. B1 duhej të përfundonte në nëntor 2026 dhe nuk përfundoi [Q10].

Për sigurinë e furnizimit nuk numëron njoftimi, por lidhja në rrjet. Prandaj dashboardi mat
kontributin e një teknologjie në **fuqi të sigurt** dhe **energji orare**, jo në MW të
njoftimeve për shtyp.
