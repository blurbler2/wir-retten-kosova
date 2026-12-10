# 05 — Elektroteknika: pse një bllok 339 MW është një e pesta

**Mesazhi kryesor:** Kosova nuk është „Austri e vogël“, por një sistem sinkron i vogël me
makineri të mëdha. Me ngarkesë maksimale 1.624 MW, një bllok 339 MW është rreth 21 % e
ngarkesës. Frekuenca, rezerva rregullatore dhe kriteri N-1 varen më shumë nga njësi të
veçanta sesa në sisteme të mëdha [Q1][Q2][Q3].

## 1. Frekuenca dhe zona sinkrone

Kosova është në zonën sinkrone kontinentale të **ENTSO-E** me 50 Hz. Të gjithë
gjeneratorët rrotullohen në ritmin e frekuencës; frekuenca mat ekuilibrin mes prodhimit
dhe konsumit:

$$
\Delta f \approx \frac{\Delta P}{K}
$$

Ku $\Delta P$ është ndryshimi i menjëhershëm i fuqisë aktive dhe $K$ është karakteristika
e rrjetit (MW/Hz). Për Evropën kontinentale $K$ është në rendin 15.000–20.000 MW/Hz.
Humbja e 339 MW, thjesht fizikisht dhe pa rregullim, do ta ulte frekuencën me

$$
\Delta f \approx \frac{339\,\text{MW}}{15.000\,\text{MW/Hz}} \approx 0{,}023\,\text{Hz}
$$

Duket e vogël, por është e madhe: operimi normal lëkundet ±0,02 Hz. Prandaj ndërhyjnë me
radhë **rregullimi primar** (sekonda), **sekondar** (minuta) dhe **terciar** (15 minuta).
Në një sistem të vogël rënia është më e madhe, sepse ka më pak masë rrotulluese dhe më
pak rezervë.

**Inercia** është energjia rrotulluese e turbinave. Ajo përcakton sa shpejt bie frekuenca
(RoCoF). Inerci e ulët do të thotë:

- devijime më të mëdha frekuence,
- kërkesa më të larta për rregullim,
- rrezik shkarkimi nga mbrojtjet,
- integrim më i vështirë i PV dhe erës me inverter.

Kosova ka inerci relativisht të ulët, sepse blloqet e qymyrit janë të vjetra dhe pjesa RES
rritet. Bateritë mund të japin inerci sintetike dhe rregullim të shpejtë; bateria e
planifikuar 170 MW me **45 MW për rregullim sekondar** është pikërisht për këtë [Q5].

## 2. Adekuaca, siguria dhe N-1

| Koncepti | Pyetja | Gjendja në Kosovë |
|---|---|---|
| **Adekuaca** | A mjaftojnë prodhimi, ruajtja dhe importi për ngarkesën në çdo orë? | 1.249 MW operativë kundrejt 1.624 MW = 76,9 % [Q1] |
| **N-1** | A qëndron rrjeti pas humbjes së një elementi? | Rrjeti transmetimit plotëson N-1 sipas ERO [Q1] |
| **Siguria e furnizimit** | A qëndron furnizimi edhe me mungesë, mot dhe politikë? | Në dimrin 2026/27 jo [Q9][Q10] |

Rrjeti mund të plotësojë N-1, ndërsa prodhimi nuk është adekuat. Kjo është situata: linjat
përballojnë humbjen e një linje, por termocentralet nuk përballojnë humbjen e një blloku.

## 3. Struktura e rrjetit

Kosova ka rrjet transmetimi **400/220/110 kV**, shpërndarje **35/10(20)/6/0,4 kV** dhe
37–38 nënstacione. Shuma e transformatorëve është rreth **6.400 MVA** [Q3].

| Niveli | Funksioni | Kosova |
|---|---|---|
| 400 kV | transmetim, kufij, transit | Shqipëri, Maqedoni e Veriut, Mal i Zi, Serbi |
| 220 kV | transmetim rajonal | Shqipëri, Serbi, korridore të brendshme |
| 110 kV | transmetim/shpërndarje, qytete | 81 linja, 1.554 km [Q3] |
| 35/20/10 kV | mesatare | KEDS, konvertim 10→20 kV |
| 0,4 kV | tension i ulët | familje, biznese |

Linjat 400 kV drejt Serbisë ekzistojnë fizikisht, por janë zero komercialisht [Q13].
Linja 400 kV me Shqipërinë dhe forcimet e planifikuara (Prizren–Tetovo, Shqipëri–Kosovë)
janë boshti i zhvillimit [Q22].

**Transiti:** në 2025 kaluan **2.370 GWh** (28 % e kërkesës) në transit nëpër Kosovë
[Q1]. Rrjeti është korridor rajonal. Transiti rrit humbjet, ngarkesën dhe konsumin e
pajisjeve, por sjell të ardhura nga mekanizmi ITC.

## 4. Ngarkesa, prodhimi dhe dispatch

Bilanci orar ka tre modele:

1. **Cikli ditor:** maksimum në mëngjes dhe mbrëmje, minimum natën. Maksimumi i dimrit
   është rreth dyfishi i verës [Q7].
2. **Sezonaliteti:** dhjetor/janar maksimum, qershor minimum. 2025: 930 GWh dhjetor,
   440 GWh qershor [Q1].
3. **Import/eksport i njëkohshëm:** ditën importon, natën eksporton, sepse qymyri nuk
   zbret nën minimumin teknik [Q1][Q2].

Modeli në `02_Modell/` i paraqet këto modele. Nuk është model rrjedhjeje; kontrollon
bilancin e energjisë dhe fuqisë. Për operimin real duhen edhe:

- **llogaritje rrjedhjeje** (fuqi aktive/reaktive, tension),
- **llogaritje qarku të shkurtër** (mbrojtje, qëndrueshmëri),
- **analizë stabiliteti** (rotor, tension, frekuencë),
- **parashikim** (ngarkesë, PV, erë) dhe **blerje rezerve**,
- **SCADA/EMS** dhe siguri kibernetike.

## 5. Fuqia reaktive, tensioni dhe mbrojtja

Fuqia aktive është puna; fuqia reaktive magnetizon motorët, transformatorët dhe linjat.
Pa menaxhim të fuqisë reaktive tensioni bie dhe pajisjet shkëputen. Në një rrjet të gjatë
110 kV me shumë PV të shpërndara, mbajtja e tensionit bëhet më e vështirë, sepse PV shpesh
nuk jep fuqi reaktive.

Kosova planifikon **reaktor shunt** (100 MVar në Ferizaj 2) dhe zëvendësim
transformatorësh [Q3]. Këto janë masa klasike kundër problemeve të tensionit dhe fuqisë
reaktive. Shtohen:

- **skema mbrojtjeje** (distancë, diferenciale, mbirrymë),
- **telekomandim rrjeti** (SCADA/EMS, RTU, komunikim),
- **siguri kibernetike** (segmentim, kontroll aksesi, ushtrime emergjence).

Një dështim i SCADA nuk është ndërprerje, por mund ta shkaktojë atë, nëse operatorët
humbin pamjen.

## 6. Humbjet

Humbjet e shpërndarjes në 2025 ishin **995 GWh** ose **15,05 %** e kërkesës [Q1].
Humbjet e transmetimit **1,41 %** [Q1]. Sipas Bankwatch, humbjet totale të transmetimit
dhe shpërndarjes në 2024 ishin **1.614 GWh** nga 8.170 GWh konsum, pra **19,75 %** [Q23].
Kjo është më shumë se dyfishi i nivelit të BE-së.

Humbjet vijnë nga:

- humbje teknike (rezistencë, transformatorë, fuqi reaktive),
- sasi të pafaturuara (gabime matjeje, lidhje ilegale),
- humbje komerciale (mospagesa, veriu),
- bllokime dhe rrugë të gjata.

Çdo kWh humbje e kursyer është më e lirë se një kWh e re. Prandaj investimet në rrjet dhe
matje inteligjente nuk janë dytësore; janë siguri furnizimi.

## 7. Çfarë mungon teknikisht

| Mungesa | Efekti | Zgjidhja |
|---|---|---|
| Pa fuqi të sigurt mbi maksimumin | shkarkim në dimër | rezervë, demand response, ruajtje |
| Një bllok 339 MW si N-1 | 21 % e ngarkesës bie | blloqe më të besueshme, njësi më të vogla, import |
| Inerci e ulët | rënie frekuence | bateri, gjeneratorë sinkron, rregullim |
| Humbje të larta | energji e harxhuar | rrjet, matje, luftë kundër vjedhjes |
| Linja 400 kV të bllokuara | rrugë të shtrenjta | Komuniteti i Energjisë, alternativa |
| SCADA/EMS i vjetër | rrezik operativ | zëvendësim, siguri kibernetike |

**Përfundim:** Elektroteknika shpjegon pse „më shumë PV“ nuk mjafton. PV jep energji, por
jo fuqi të sigurt në ditë pa diell. Era jep energji, por jo të garantuar në valë të ftohtë.
Qymyri jep fuqi të sigurt, por me kosto ekologjike dhe politike të larta. Zgjidhja është
kombinim i fuqisë së sigurt, ruajtjes, rrjetit dhe kërkesës fleksibël — dhe një qëndrim i
sinqertë ndaj kufijve.
