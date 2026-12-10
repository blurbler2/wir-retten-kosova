# 07 — Skenarët dhe masat: çfarë e mban dimrin

**Mesazhi kryesor:** Modeli tregon tri gjëra. Së pari: status quo-ja është e ngushtë në
mesatare, por kritike në dimër. Së dyti: një paketë 2031 me 750 MW PV, 650 MW erë,
170 MW bateri, 560 MW qymyr dhe 1,2 GW import e mban standardin 3-orësh në të tetë vjetët.
Së treti: dalja nga qymyri pa më shumë fuqi të sigurt, ruajtje ose import sjell qindra orë
shkarkimi — edhe me shumë PV dhe erë [Modeli].

## 1. Metoda

- **Periudha:** 2018–2025, 8 vjet moti, 70.128 orë.
- **Kërkesa:** profili 2025, kalibruar në 6.944 GWh dhe 1.624 MW; për 2031/2035 në
  7,8/8,2 TWh.
- **Moti:** Open-Meteo/ERA5, Prishtinë (diell/temperaturë), Kitka (erë), Peja (reshje).
- **Prodhimi:** PV dhe erë me faktorë orar; hidro me profil mujor; qymyr si fuqi e
  kontrollueshme me minimum teknik.
- **Ruajtja:** bateri 170 MW / 340 MWh, efikasitet 94 % njëkahësh.
- **Importi:** kapacitet kufitar, pa optimizim çmimesh.
- **Rezerva:** demand response/emergjencë, vetëm në mungesë.
- **Metrikat:** LOLE (orë me ngarkesë të pambuluar), EENS (energji e pambuluar), import
  neto, pjesa RES, CO₂.

**Kufijtë:** pa rrjedhje rrjeti, pa unit commitment të detajuar, pa formim çmimesh, pa
bllokime rrjeti në rastin konkret, pa modelim të detajuar të pompimit. Modeli kontrollon
fizikën dhe rendet e madhësisë, jo sigurinë e rrjetit në çdo rast.

## 2. Skenarët

| Skenari | PV | Erë | Import | Bateri | Qymyr | Kërkesa |
|---|---:|---:|---:|---:|---:|---:|
| Sot 2025 | 0,048 GW | 0,137 GW | 1,2 GW | 0 | 0,56 GW | 6,944 TWh |
| Dhjetor 2026 | 0,048 GW | 0,137 GW | 0,6 GW | 0 | 0,665 GW | 7,2 TWh |
| Plani 2031 | 0,75 GW | 0,65 GW | 1,2 GW | 170 MW | 0,56 GW | 7,8 TWh |
| Pa qymyr 2035 | 1,2 GW | 1,0 GW | 1,2 GW | 340 MW | 0 | 8,2 TWh |
| Zgjerim maksimal | 1,2 GW | 1,0 GW | 1,5 GW | 340 MW | 0 | 8,2 TWh |

Fuqia e qymyrit është **efektive**, jo nominale. „Sot“ me 0,56 GW pasqyron avaritë dhe
vjetërsinë; „Dhjetor 2026“ me 0,665 GW pasqyron A3/A4/A5/B2 pa B1 dhe e kufizon importin
në 0,6 GW. Ky është skenar stresi, jo bilanc real. Skenarët janë supozime modeli, jo
parashikime zyrtare; „Plani 2031“ nuk është vendim qeverie.

## 3. Rezultatet

| Skenari | LOLE max | Vjet ≤ 3 h | EENS max | Import neto | Pjesa RES | CO₂ |
|---|---:|---:|---:|---:|---:|---:|
| Sot 2025 | 0 h | 8/8 | 0 GWh | 1,70 TWh | 8,5 % | 4,89 Mt |
| Dhjetor 2026 | 401 h | 0/8 | 40,9 GWh | 1,14 TWh | 8,5 % | — |
| Plani 2031 | 2 h | 8/8 | 0,1 GWh | 1,26 TWh | 33,4 % | — |
| Pa qymyr 2035 | 947 h | 0/8 | 198,5 GWh | 4,13 TWh | 48,0 % | — |
| Zgjerim maksimal | 229 h | 0/8 | 26,7 GWh | 4,26 TWh | 48,0 % | — |

**Interpretimi:**

- **Sot 2025:** Modeli riprodhon bilancin real (4,66 TWh qymyr, 1,70 TWh import neto) dhe
  e mban standardin, sepse e supozon importin të disponueshëm. Tregon se 2025 ishte e
  ngushtë, por jo katastrofë. Katastrofa vjen me B1 dhe mungesën e importit.
- **Dhjetor 2026:** 401 orë shkarkim, 41 GWh EENS. Kjo është shkalla e ndërprerjeve reale.
  Shkaku nuk është moti, por mungesa e fuqisë.
- **Plani 2031:** Standardi mbahet, ndonëse kërkesa rritet 12 %. Qymyri mbetet urë; RES
  arrijnë 33,4 % (jo 35 %, sepse kërkesa rritet dhe hidro varet nga moti). Import neto
  1,26 TWh.
- **Pa qymyr 2035:** 947 orë, 198 GWh EENS. Importi 1,2 GW nuk mjafton për javën e dimrit.
  Ky është paralajmërimi kryesor.
- **Zgjerim maksimal:** 229 orë, 26,7 GWh. Më shumë import (1,5 GW) dhe RES e zvogëlojnë
  mangësinë, por nuk e mbyllin. Për zero orë duhet fuqi shtesë e sigurt ose ruajtje
  afatgjatë.

## 4. Çfarë bën diferencën

| Leva | Efekti në model | Pengesa reale |
|---|---|---|
| Import +0,3 GW | ul LOLE ndjeshëm | linjat, Serbia, fqinjët |
| Bateri 170 MW | zhvendos orë, jo javë | 340 MWh = 2 orë në fuqi të plotë |
| PV +0,3 GW | ul boshllëkun e ditës, jo javën e dimrit | sipërfaqe, rrjet, leje |
| Erë +0,3 GW | ul nevojën për energji, e varur nga moti | rrjet, pranim, ankand |
| Qymyr +0,3 GW | ul LOLE menjëherë | emisione, vjetërsi, politikë |
| Demand response | ul maksimumin | kontroll, tarifa, industri |

Mesazhi është i pakëndshëm: **nuk ka levë të vetme që e siguron dimrin.** Duhet kombinim
importi, ruajtjeje, RES dhe rezerve; secila teknologji ka konstantë të ndryshme kohe.

## 5. Masat 2026/27 (të menjëhershme)

1. **Përfundimi i B1** dhe lidhja në rrjet; kontratë, mbikëqyrje dhe vënje në punë më
   shpejt [Q10][Q27].
2. **Sigurimi i importit:** Shqipëri +150 MW, MK/MZ +100 MW; marrëveshje me fqinjët,
   blerje emergjence [Q27].
3. **Demand response:** industri, biznese të mëdha, ndërtesa publike; prioritizim
   transparent, pa diskriminim [Q9].
4. **Rezervë:** gjeneratorë të lëvizshëm, bateri, emergjencë për infrastrukturën kritike.
5. **Transparencë:** të dhëna orare për ngarkesën, importin dhe avaritë; pa fajësime
   politike pa të dhëna.

## 6. Masat 2027–2031 (strukturore)

1. **Rrjeti:** unaza 400 kV, Prizren–Tetovo, Shqipëri–Kosovë, SCADA/EMS, transformatorë
   [Q3][Q22].
2. **RES:** Kramovik 100 MW, depozita e hirit e KEK 100 MW, Akuo 98 MW, ankande të tjera
   [Q16][Q17].
3. **Ruajtja:** 170 MW/340 MWh, pastaj 340 MW/680 MWh; rregulla të qarta për rregullim
   sekondar [Q5][Q18].
4. **Efikasiteti:** ndërtesa, pompa të nxehtësisë, humbje, matës inteligjentë [Q6].
5. **Ngrohja:** Termokos solar, Gjakova biomasë, pompa nxehtësie në vend të ngrohjes
   direkte me rrymë.
6. **Tregu:** reformë e BSA, strukturë tarifash, transferta të synuara, pa subvencion të
   gjerë [Q7].
7. **Tranzicioni i drejtë:** rikualifikim, investime në Obiliq, „jobs first“ [Q5].

## 7. Kostot dhe financimi

Modeli llogarit CAPEX të annualizuar (WACC 5 %, 25 vjet) plus karburant, importe dhe çmim
hije CO₂. Rendi për Planin 2031 është rreth **0,7–0,8 mld €** kosto modeli në vit (pa
investime rrjeti dhe efikasiteti); me rrjet dhe efikasitet janë më shumë **1,0–1,2 mld €**. Nuk është parashikim tarife, por madhësi
krahasimi. Investimet mund të financohen nga WBIF, EIB, KfW, EBRD, MCC dhe ankande
private [Q5].

**E rëndësishme:** Opsioni më i shtrenjtë nuk është zgjerimi, por vazhdimi me importe
dimri me 270–540 €/MWh [Q10]. Çdo kWh import i shmangur është investim në sistemin e
vet.

## 8. Pyetje të hapura

- **Dalja nga qymyri:** kur? Strategjia nuk jep datë; Kosova A duhet të mbetet rezervë
  [Q5]. Pa datë nuk ka siguri planifikimi për investitorët.
- **Gazi:** pa infrastrukturë, pa strategji; një termocentral me gaz do ishte varësi e re
  [Q6].
- **Serbia:** bllokada është politike; zgjidhja teknike e vetme nuk mjafton [Q13].
- **Veriu:** matja, faturimi dhe humbjet janë të pazgjidhura [Q1][Q6].
- **Të dhënat:** mungojnë të dhëna publike orare për ngarkesën, prodhimin dhe avaritë në
  format të lexueshëm nga makina. Modeli përdor përafrime.

**Përfundim:** Kosova mund ta bëjë dimrin më të sigurt, por jo me një termocentral të
vetëm. Radha është: **rezervë + import + B1 menjëherë; pastaj rrjet, RES, ruajtje dhe
efikasitet; afatgjatë një rrugë e sinqertë daljeje.** Është e shtrenjtë, por më e lirë se
çdo dhjetor tjetër si 2026.
