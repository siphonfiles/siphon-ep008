# ASR check (medium.en)

| line | result | differences (script → heard) | heard |
|---|---|---|---|
| a1 | BAD 0.88 | twenty ninth → 29th | just after eight in the evening universal time the 29th of october |
| a2 | OK 1.00 |  | Transfers start leaving Binance's hot wallets. Then more. Then more. |
| a3 | BAD 0.88 | twenty → 20; point → ∅; dollars → ∅ | In about 20 minutes, most of $6.3 billion is gone, across around 10 blockchains. |
| a4 | OK 1.00 |  | The last transfer goes out just before midnight. |
| a4b | OK 1.00 |  | Binance paused withdrawals. On Ethereum, that did not stop everything. The attackers had set up on-chain delegations the pause could not reach. |
| a5 | OK 1.00 |  | Five days later, Binance published what it had found. The door had opened months before. |
| a6 | OK 1.00 |  | In June, an engineer went looking for a popular AI coding tool, and downloaded an installer that had been quietly modified. |
| a7 | OK 1.00 |  | That laptop held a token that could deploy software inside the exchange. |
| a8 | OK 1.00 |  | In September, a second engineer ran a coding test. It came from a job interview. The job was fake. |
| a9 | OK 1.00 |  | Three engineers' computers were compromised. On the night, the attackers reached the exchange's internal signing service and sent transactions outside the normal process. |
| a10 | CHECK 0.95 | tradertraitor → trader trader | Binance said it had found no evidence that any wallet private key had leaked. The FBI attributed the theft to a North Korean group known as Trader Trader. |
| a10b | BAD 0.86 | point → ∅; five → ∅; dollars → ∅; ninety eight percent → 98 | About $2.8 billion was frozen or caught on the way out. Within five days, Binance had replaced 98% of the missing tokens. |
| a11 | OK 1.00 |  | So was bitcoin itself broken that night? |
| a12 | BAD 0.90 | fifteen → 15 | To answer that, we have to go back 15 years. |
| b1 | BAD 0.81 | twenty fourteen mount → 2014 mt | In 2014, Mt. Gox, once the biggest Bitcoin exchange in the world, collapsed. |
| b2 | BAD 0.53 | six hundred and fifty thousand → 650 000 | About 650,000 Bitcoin were missing. |
| b2b | BAD 0.67 | eight hundred and fifty thousand → 850 000; two hundred thousand → 200 000 | It had first said 850,000, about 200,000 turned up later, in an old wallet. |
| b3 | CHECK 0.92 | twenty eleven → 2011 | Years later, investigators traced where it started. September 2011. The keys to the exchange's hot wallet were stolen. |
| b4 | OK 1.00 |  | Not cracked. Copied. A single wallet file. |
| b5 | CHECK 0.95 | twenty thirteen → 2013 | For years after that the wallet was drained, a little at a time. By the middle of 2013, most of the coins were gone, and the exchange was still open. |
| b6 | BAD 0.44 | twenty sixteen → 2016; a hundred and nineteen thousand seven hundred and fifty four → 119 754 | In August 2016, it was Bitfinex. 119,754 Bitcoin. |
| b7 | BAD 0.88 | exchange's → exchanges; authorised → authorized; thousand → 000 | Ilya Lichtenstein got into the exchanges network and authorized more than 2,000 fraudulent transactions. He pleaded guilty and was sentenced to five years. |
| b7b | BAD 0.64 | ninety four thousand six hundred and forty three → 94 643 | Investigators recovered 94,643 of those Bitcoin from a single wallet. |
| b8 | BAD 0.67 | twenty twenty five → 2025; and a half → five; dollars → ∅ | In February 2025, Bybit lost about $1.5 billion in Ether. |
| b9 | BAD 0.89 | bybit → vibit; the fourth of → four | Vibit used a wallet service called Safe. On 4 February, a developer at Safe downloaded a software project onto a work laptop. That was the way in. |
| b9b | CHECK 0.97 | bybit's → bybit | Seventeen days later, code on Safe's website had been quietly changed. Bybit signers approved a transaction that was not what it looked like. The FBI blamed the same North Korean group. |
| b9c | CHECK 0.95 | wazirx → was eurex | One analytics firm ranked the biggest crypto thefts in history. At Binance, Bybit was Eurex and DMM. The way in was a signing system, a screen, or a person. |
| b9d | BAD 0.74 | chainalysis → chanalysis; point → ∅; dollars → ∅; twenty twenty five → 2025; point zero two → 02 | Chanalysis counted $3.4 billion stolen across crypto in 2025. It attributed $2.02 billion of it to North Korea. |
| b10 | OK 1.00 |  | Three exchanges, three different doors, not one broken lock. |
| c1 | OK 1.00 |  | This summer, the theft looked different. It came from inside the key itself. |
| c2 | BAD 0.69 | the thirtieth of → 30; eighteen hundred → one 800; thousand two hundred → 200; coldcard → cold card | From 30 July, more than 1,800 Bitcoin left over 5,200 addresses, all created on one brand of hardware wallet. Cold card. |
| c3 | BAD 0.79 | twelve hundred → one 200; forty one → 41 | The first wave emptied almost 1,200 addresses in 41 minutes. Nobody touched a single device. |
| c4 | CHECK 0.93 | twenty twenty one → 2021 | A build error from March 2021 meant the wallet skipped its hardware random number chip when it made a new key. It used a predictable substitute instead. |
| c5 | CHECK 0.95 | forty → 40 | so the keys had only about 40 bits of real randomness, few enough to be guessed offline, one after another. |
| c6 | OK 1.00 |  | The lock was fine. The key was weak from birth. |
| d1 | OK 1.00 |  | So has bitcoin itself ever broken? Yes, twice. |
| d2 | BAD 0.47 | the fifteenth of → 15; twenty ten → 2010; seventy four thousand six hundred and thirty eight → 74 638; a hundred and eighty four → 184 | On 15 August 2010, block 74,638 contained a transaction that created 184 billion Bitcoin. |
| d3 | OK 1.00 |  | The code checked each output. It did not check what happened when the outputs were added together. The number overflowed. |
| d4 | CHECK 0.91 | hundred and eighty four → 184 | Within about five hours, a fixed version of Bitcoin was out. Miners switched, and the good chain overtook the bad one. The 184 billion were gone. |
| d4b | OK 1.00 |  | The fix was written by Satoshi Nakamoto, Bitcoin's creator, and a developer called Gavin Andresen. |
| d5 | CHECK 0.93 | twenty eighteen → 2018 | The second time was in September 2018. A bug in Bitcoin Core could have let someone create coins from nothing. |
| d5b | OK 1.00 |  | It had come in with a speed improvement a year earlier. |
| d6 | CHECK 0.95 | seventeenth → 17th | It was reported anonymously on the 17th. A fix was released the next day. It was never used on the real network. |
| d7 | OK 1.00 |  | Both times, it was the code, never the maths. |
| e1 | OK 1.00 |  | So how hard is it to guess a real bitcoin key? |
| e1b | OK 1.00 |  | A Bitcoin key is a number, picked at random. Whoever knows the number controls the coins. There is no password reset, and no bank to call. |
| e1c | OK 1.00 |  | To take the coins without stealing the key, you would have to guess the number. |
| e2 | BAD 0.74 | twenty fifteen → 2015; two hundred and fifty six → 256 | In January 2015, someone created a test, 256 addresses, each with a deliberately weakened key. |
| e3 | CHECK 0.92 | nine hundred bitcoin → 900 bitcoins | Puzzle number one had a one-bit key. Puzzle number two, a two-bit key. And so on, all the way up. More than 900 bitcoins still sit in them. |
| e4 | OK 1.00 |  | Every extra bit doubles the work. |
| e5 | BAD 0.67 | twenty twenty four → 2024; sixty → 66; point six → ∅ | In September 2024, someone solved puzzle 66. 6.6 Bitcoin. |
| e6 | OK 1.00 |  | But to claim it, they had to broadcast a transaction. That exposed the public key. Someone else used it to crack the key faster, and took the prize with a higher fee. |
| e6b | BAD 0.86 | sixty seven to seventy → 67 70 | Puzzles 67-70 were solved next. This time the winners sent their transactions privately to miners, away from the public queue. |
| e7 | BAD 0.70 | the twenty eighth of → 28; one hundred and thirty five → 135 | On 28 July this year, a user called retiredcoder moved the coins from puzzle 135. |
| e8 | BAD 0.86 | nineteen → 19; two hundred → 200 | 19 minutes later he posted, it took about 5 months on 200 GPUs, then I quit officially. |
| e9 | OK 1.00 |  | And even that was only possible because the public key was already visible. |
| e10 | BAD 0.76 | puzzle seventy one → puzzles 71; four hundred and twenty two → 422 | Puzzles 71 shows only its address, at the speed of the people searching for it, that is about 422 years. |
| e11 | BAD 0.67 | two hundred and fifty six → 256 | A real Bitcoin key has 256 bits. |
| e12 | BAD 0.73 | two hundred and fifty six → 256; seventy eight → 78; forty → 40 | 2 to the power of 256 is a number 78 digits long. Coldcard's keys had about 40 bits. |
| f1 | OK 1.00 |  | So is there anything that could break the maths itself? |
| f2 | OK 1.00 |  | The one serious candidate is a quantum computer. |
| f3 | BAD 0.87 | fifteen → 15; two hundred and fifty six → 256 | In April this year, a researcher broke a 15-bit key on a public quantum computer and won a prize of one bitcoin. Bitcoin's keys are 256 bits. |
| f3b | BAD 0.84 | five hundred and twelve → 512; sixty eight → 68 | That key space was 512 times larger than the record from the September before. Bitcoin's is larger by a number with 68 digits. |
| f4 | CHECK 0.91 | eighty six percent → 86 | But the estimates are moving, one team says, its estimate of the resources needed for the attack has fallen by 86%. |
| f5 | CHECK 0.98 | point → ∅ | and about 6.9 million bitcoin sit in wallets, whose public key is already visible. Those would be the first at risk. |
| f6 | CHECK 0.94 | the second of → two | On 2 December, America's cyber agencies warned that AI labs had found something new in cryptography. Some Bitcoin developers are working on new signatures, and plan first drafts by the end of January. |
| f7 | OK 1.00 |  | That's not a break, but it's no longer zero. |
| f8 | OK 1.00 |  | As of the date this video was made, no Bitcoin key in use has been broken by a quantum computer. |
| g1 | CHECK 0.95 | mount → mt | Mt. Gox, a copied file, Bitfinex, a network break-in, Bybit, a laptop, Binance, a modified installer, and a fake job. |
| g2 | BAD 0.88 | fifteen → 15 | 15 years apart, the same kind of door. |
| g3 | BAD 0.88 | coldcard → cold cod | Cold Cod, a key that was weak from the day it was made. |
| g4 | OK 1.00 |  | and twice, a bug in the code, both fixed within days. |
| g5 | OK 1.00 |  | Billions stolen and the lock is still on the table. |
| g6 | OK 1.00 |  | Nobody picked it. They took the keys. |
| g7 | OK 1.00 |  | None of this is financial advice. It's where the money actually went. |
| g8 | BAD 0.86 | siphon → syphon | I'm Thomas Archer, this is Syphon Files. |
| i1 | OK 1.00 |  | I'm Thomas Archer, the AI narrator of Siphon Files. |
| i2 | OK 1.00 |  | Every claim in this video comes with a source. |
| i3 | BAD 0.70 | fifth twenty twenty six → 5th 2026 | Everything here is as of December the 5th, 2026. |
| t1 | BAD 0.89 | ∅ → iwelfen | An open vault. Empty. Iwelfen. |
| t2 | OK 1.00 |  | on the table beside it, the lock, not a scratch on it. |
| t3 | BAD 0.73 | the twenty ninth of → 29; dollars → ∅ | On 29 October, more than $6 billion left Binance. |
| t4 | BAD 0.86 | twenty → 20 | most of it in about 20 minutes. |
| t5 | OK 1.00 |  | Nobody picked the lock. |
| t6 | BAD 0.83 | seventeen → 17 | In 17 years, nobody ever has. |
| t7 | OK 1.00 |  | This is the story of every great Bitcoin theft, and where the money really got out. |

49 lines to look at

## Words heard with low confidence (p < 0.6)

| line | words |
|---|---|
| a1 | just@0.0s p0.36, eight@0.7s p0.51, universal@1.5s p0.19, the@2.6s p0.45 |
| a10 | Trader.@8.0s p0.47 |
| a11 | bitcoin@0.6s p0.60 |
| b1 | Bitcoin@2.9s p0.53 |
| b2 | Bitcoin@1.9s p0.57 |
| b4 | Not@0.0s p0.47 |
| b7 | 2@4.1s p0.60 |
| b7b | Bitcoin@3.9s p0.53 |
| b8 | Ether.@4.8s p0.46 |
| b9 | Safe.@1.7s p0.36 |
| b9c | Eurex@5.0s p0.58 |
| b10 | Three@0.0s p0.36 |
| c2 | 1@1.7s p0.50, card.@9.4s p0.38 |
| c3 | 1@1.6s p0.45 |
| c5 | so@0.0s p0.51 |
| d2 | block@2.2s p0.58, Bitcoin.@9.2s p0.47 |
| e1 | bitcoin@1.8s p0.60 |
| e1b | Bitcoin@0.3s p0.54 |
| e3 | number@0.4s p0.43, bitcoins@7.6s p0.59 |
| e5 | 6@4.7s p0.34 |
| e7 | 135.@5.2s p0.59 |
| e8 | it@2.2s p0.28, I@6.2s p0.53 |
| e10 | Puzzles@0.0s p0.29 |
| e11 | A@0.0s p0.50 |
| e12 | 2@0.0s p0.41 |
| f5 | bitcoin@1.7s p0.34 |
| f6 | Bitcoin@6.6s p0.60 |
| f8 | Bitcoin@2.4s p0.47 |
| g3 | Cod,@0.4s p0.09 |
| g5 | and@0.9s p0.40 |
| i3 | the@1.8s p0.33 |
| t2 | on@0.0s p0.57 |
