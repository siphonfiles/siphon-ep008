# Ep. 008 — fișa de fapte: „Billions Stolen. Bitcoin Never Broke.” (5 dec 2026, 23:50)

Teza (formulată cinstit): **criptografia Bitcoin n-a fost spartă niciodată; s-au spart oamenii, cheile ținute prost și software-ul din jurul ei.** Protocolul a avut două bug-uri grave (2010, 2018), ambele reparate. Singura întrebare deschisă: calculatoarele cuantice / AI, cu date. Fără sfat de investiții (regula 5); fără „nu poate fi spart niciodată” ca absolut.
Data-limită a informației: **5 decembrie 2026** (regula „As of the date this video was made” unde faptul e în mișcare).

## 1. Marile furturi — unde s-a rupt de fapt
| Caz | Ce s-a furat | Cum (sursa) | S |
|---|---|---|---|
| **Mt. Gox** (2011–2014) | ~650.000 BTC lipsă la prăbușire (850.000 anunțat, ~200.000 regăsiți) | Cheile hot wallet-ului furate în **sept. 2011** printr-un **fișier wallet.dat copiat**; golit treptat ani de zile; „insolvabil ani de zile, golit practic până în 2013” (WizSec). Amprenta: cele 100 de chei pre-generate din keypool | S1, S2 |
| **Bitfinex** (aug. 2016) | **119.754 BTC** (~71 mil. $ atunci) | Ilya Lichtenstein a intrat în rețeaua Bitfinex cu „unelte avansate de hacking” și a autorizat **peste 2.000 de tranzacții** frauduloase (DOJ). Recuperați **94.643 BTC** din același portofel; a pledat vinovat (aug. 2023), 60 de luni | S3, S4 |
| **Bybit** (21 feb 2025) | ~**1,5 mld $** (ETH, nu BTC) | Laptopul unui dezvoltator Safe{Wallet} compromis (proiect Docker descărcat pe 4 feb), JavaScript modificat pe app.safe.global; semnatarii Bybit au semnat o tranzacție deghizată. FBI: TraderTraitor (Coreea de Nord) | S5, S6 |
| **Binance** (29 oct 2026) | ~**6,3 mld $** (TRM 6,36; Chainalysis ~6,4) din 20:05 UTC, grosul în ~20 min; ultimul transfer 23:56 UTC; ~10 blockchain-uri | **Raportul Binance din 3 nov (sursă primară, verificat):** iunie 2026 — inginerul A din Wallet DevOps caută o unealtă AI populară de programare și descarcă un **installer Homebrew modificat**; pe laptop avea un token de deploy pentru containere; septembrie — un al doilea inginer rulează o „temă de programare” dintr-un **interviu de angajare fals**; trei calculatoare de ingineri compromise; 29 oct — container → **serviciul intern de semnare** → tranzacții în afara procedurii normale; pe Ethereum, abuz de **EIP-7702** (delegări on-chain pe care pauza retragerilor nu le putea opri). Update Binance 30 oct, 02:23 UTC: **„nicio dovadă că s-au scurs chei private”**. FBI (31 oct): TraderTraitor (Coreea de Nord). Înghețat/interceptat ~2,85 mld $; 98% din tokeni înlocuiți până pe 3 nov | S7, S8, S9 |
| **Coldcard** (din 30 iul 2026) | ~1.816 BTC (~116 mil. $ TRM; ~130 mil. Galaxy) din 5.200+ adrese, 4 valuri; primul: 1.083 BTC din 1.196 adrese în ~41 min | Eroare de build în firmware **4.0.0 (martie 2021)**: la generarea cheii, dispozitivul ocolea cipul hardware de aleatoriu și folosea un substitut software previzibil → seed-uri de doar **~40 de biți** de entropie, ghicite **offline**. Nimeni n-a atins vreun dispozitiv. Nu ECDSA, nu SHA-256: cheia era slabă de la naștere. (Ep. 003) | S10, ep. 003 |
| **Ledger / CryptoBilis** (2026) | — | Dispozitive vândute deja modificate (implant). Lanțul de aprovizionare, nu criptografia. (Ep. 004) | ep. 004 |

Clasament Crystal: atacatorii țintesc acum „oamenii și sistemele din jurul cheilor”; Binance, Bybit, WazirX, DMM — prin sisteme de semnare, interfețe sau angajați (S11).
Context: Chainalysis — 3,4 mld $ furate în 2025, din care ~1,5 mld Bybit; Coreea de Nord 2,02 mld $ în 2025, 6,75 mld $ în total (S12). „Single point of failure: private keys” (ForkLog după Chainalysis).

## 2. Singurele două dăți când s-a rupt chiar Bitcoin (codul, nu criptografia)
- **15 aug 2010, blocul 74.638 — „value overflow”:** o tranzacție a creat **184.467.440.737,09551616 BTC** (2 adrese × ~92,2 mld). Cauza: verificarea nu trata ieșirile atât de mari încât suma lor depășea capacitatea numărului (overflow). În ~5 ore a apărut un client nou (0.3.10, Satoshi + Gavin Andresen) care respingea astfel de tranzacții; lanțul „bun” l-a depășit pe cel rău la blocul **74.691** (S13, S14).
- **CVE-2018-17144:** bug în Bitcoin Core 0.14–0.16.2 (introdus de o optimizare din 2017): DoS + **inflație** în 0.15–0.16.2. Raportat anonim pe 17 sep 2018, reparat în 0.16.3 pe 18 sep, dezvăluire completă pe 20 sep. **Niciodată exploatat pe rețeaua principală** (exploatat doar pe testnet după dezvăluire) (S15, S16).

## 3. De ce nu se poate ghici o cheie — puzzle-ul de 1000 BTC (demonstrația vizuală)
- Creat **15 ian 2015** (blocul 339.085): 256 de adrese cu chei slăbite intenționat — puzzle n = cheie de n biți; premiile 0,001→0,256 BTC (32,896 BTC), mărite ulterior; în total ~1000 BTC (S17, S18).
- **#66 (sep. 2024, 6,6 BTC ≈ 400k $):** rezolvat, dar tranzacția a fost **furată din mempool** (cineva a văzut cheia publică și a spart-o mai repede, cu o taxă mai mare) (S17).
- **#67–#70** rezolvate 2025–2026, ocolind mempool-ul public (S17, S18).
- **#120/#125/#130/#135 — RetiredCoder** (4 puzzle-uri, 40,2 BTC în total). #135 (13,5 BTC): mutat pe **28 iul 2026, 08:20 UTC, blocul 959.946**; la 08:39:40 RetiredCoder scrie pe BitcoinTalk (**verificat**): „Yeah, finally I solved #135, it took about 5 months on 200GPUs. It was... long. I quit, officially. Happy solving #140 without me.” Metoda: Pollard kangaroo (thread-ul lui „Solving ECDLP with Kangaroos”, unealta RCKangaroo) — posibil doar pentru că **cheia publică era expusă** (S19, S20).
- **Contrastul-cheie:** Coldcard — seed-uri de ~40 de biți, golite în 41 de minute; #135 — 135 de biți, 200 de plăci, 5 luni; o cheie Bitcoin reală — 256 de biți.
- **#71 (7,1 BTC):** doar adresa, fără cheie publică → la viteza pool-ului ~**422 de ani** (S18).
- Iunie 2026: 82/160 rezolvate, ~916 BTC nerevendicați (~58,9 mil. $) (S18).
- Concluzia: fiecare bit dublează munca; o cheie reală are **256 de biți** (≈ 1,16 × 10^77 posibilități). Puzzle-ul #71 are 71 de biți și durează secole.

## 4. Întrebarea deschisă: cuantic și AI (cu date, fără panică)
- **24 apr 2026, Project Eleven (Q-Day Prize, 1 BTC):** Giancarlo Lelli a spart o cheie de curbă eliptică de **15 biți** pe un calculator cuantic public (spațiu de 32.767), de 512× mai mare decât demonstrația din sep. 2025 (6 biți). Bitcoin: 256 de biți (S21, S22).
- **~6,9 mil. BTC** stau în portofele cu cheia publică vizibilă (Project Eleven) (S21).
- **ECDSA.Fail (Eigen Labs):** resursele estimate pentru pasul de atac au scăzut cu **86%** până pe 26 iul 2026 (10,75 mld → 1,496 mld; 1.151 qubiți logici) (S23).
- Legătura cu ep. 006: avertismentul NSA/CISA din 2 dec, BIP-360, 9 dezvoltatori: drafturi până la sfârșitul lui ian 2027.
- Puterea de calcul a rețelei: ~**1,06 ZH/s** (21 nov 2026) — „mai mult de un sextilion de calcule pe secundă” (S24).

## 5. Ideea vizuală / narativă
- Prima imagine: un seif deschis — gol. Pe masă, lacătul neatins.
- Omul: RetiredCoder — 5 luni, 200 de plăci, ca să spargă o cheie de **135** biți slăbită intenționat; apoi „I quit”. O cheie reală are 256.
- T-minus: cele 20 de minute ale Binance (29 oct 2026, 20:05 UTC).
- Amprenta plantată: „copied wallet.dat” la Mt. Gox (2011) ↔ „installer modificat” la Binance (2026): același tip de ușă, 15 ani distanță.
- Finalul: înapoi la lacăt — „nobody picked the lock; they stole the keys”; plus întrebarea cuantică, cu data.

## Surse
- S1 WizSec, „Breaking open the MtGox case” (27 iul 2017); „The missing MtGox bitcoins” (19 apr 2015) — blog.wizsec.jp
- S2 WizSec, „MtGox March 2011 theft” (19 iun 2020)
- S3 DOJ, sentința Lichtenstein (14 nov 2024) — justice.gov
- S4 Dosarul DCD 1:23-cr-00239 (restituire, 94.643,298 BTC) — courtlistener
- S5 FBI PSA (26 feb 2025) / TechTarget, SecurityWeek
- S6 Safe{Wallet} + Sygnia/Verichains (26 feb 2025) — BleepingComputer, The Hacker News
- S7 Binance, „29 October 2026 Binance Security Incident: Initial Findings and Response Update” (3 nov 2026) — binance.com/square; update 30 oct, 02:23 UTC
- S8 TRM Labs / Chainalysis / Elliptic (cifre) — tech-insider, savedelete
- S9 FBI (31 oct 2026) — Tangem, emergentmind
- S10 TRM Labs / Galaxy, Coldcard (aug 2026) — KuCoin/Incrypted, Cryptonomist
- S11 Crystal Intelligence, „The 10 biggest crypto hacks in history”
- S12 Chainalysis, 2026 Crypto Crime Report (preview, 18 dec 2025) — The Block
- S13 Bitcoin Wiki, CVE-2010-5139 (Value overflow incident)
- S14 Blockchain.com, blocul 74.638; BitcoinTalk thread 822
- S15 bitcoincore.org, „Full disclosure” CVE-2018-17144 (20 sep 2018)
- S16 Bitcoin Optech (bitcoinops.org), CVE-2018-17144
- S17 github.com/roadhero/Bitcoin-Puzzle-Info; Hacker News (15 sep 2024)
- S18 news.bitcoin.com (23 iun 2026), btcpuzzle.info
- S19 BitcoinTalk: „Solving ECDLP with Kangaroos” (topic 5517607, postarea din 28 iul 2026, 08:39:40, citată și în topicul 5589967); privatekeys.pw (istoric puzzle)
- S20 Habr, „Головоломка 135 вскрыта” (iul 2026)
- S21 CoinDesk / Project Eleven (24 apr 2026)
- S22 PRNewswire, Project Eleven (24 apr 2026)
- S23 Decrypt / Crowdfund Insider, ECDSA.Fail (iul 2026)
- S24 Bitcoin.com News / Hashrate Index (21 nov 2026)

## Verificat (5 dec 2026, ~23:55)
- ✔ RetiredCoder, citatul exact (BitcoinTalk, 28 iul 2026, 08:39:40). Captură: de făcut la montaj (embed nu există; pagina BitcoinTalk).
- ✔ Raportul Binance din 3 nov 2026 (Binance Square, „29 October 2026 Binance Security Incident: Initial Findings and Response Update”): installer Homebrew, interviu fals, serviciul de semnare, EIP-7702; „no evidence of a wallet private key leak” (update 30 oct).
- ✔ WizSec 2017: „the MtGox hot wallet private keys were stolen, in a case of a simple copied wallet.dat file”; până la mijlocul lui 2013, ~630.000 BTC furați.
- ✔ Coldcard (din dosarul ep. 003): firmware 4.0.0, ~40 de biți, 1.816 BTC, 5.200+ adrese, primul val 41 de minute.
- Cerere YouTube (5 dec): Binance 2,6M/2,6M/1,6M/1,4M; quantum/AI 300k/181k/156k/103k.
