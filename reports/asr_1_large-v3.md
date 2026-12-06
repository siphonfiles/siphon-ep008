# ASR check (large-v3)

| line | result | differences (script → heard) | heard |
|---|---|---|---|
| a10_s3 | CHECK 0.96 | traitor → trater | Binance said it had found no evidence that any wallet private key had leaked. The FBI attributed the theft to a North Korean group known as Trader Trater. |
| a10_s7 | CHECK 0.96 | traitor → trader | Binance said it had found no evidence that any wallet private key had leaked. The FBI attributed the theft to a North Korean group known as Trader Trader. |
| a10_s11 | CHECK 0.96 | traitor → trader | Binance said it had found no evidence that any wallet private key had leaked. The FBI attributed the theft to a North Korean group known as Trader Trader. |
| g3_s3 | OK 1.00 |  | Cold card. A key that was weak from the day it was made. |
| g3_s7 | BAD 0.88 | cold card → coldcard | Coldcard, a key that was weak from the day it was made. |
| g3_s11 | OK 1.00 |  | Cold card A key that was weak from the day it was made |
| t1_s3 | BAD 0.80 | ∅ → prunty seven | An open vault, empty, prunty seven. |
| t1_s7 | BAD 0.80 | ∅ → i stay | An open vault. Empty. I stay. |
| t1_s11 | OK 1.00 |  | An open vault. Empty. |

6 lines to look at

## Words heard with low confidence (p < 0.5)

| line | words |
|---|---|
| g3_s11 | card@0.9s p0.30, A@1.1s p0.09 |
| t1_s7 | stay.@2.6s p0.23 |
