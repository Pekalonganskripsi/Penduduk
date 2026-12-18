# Hasil Analisis Tahap 5

## S1. Efek penyetelan: ansambel dibanding model tunggal (seed >= 3)

Efek = MAE(penyetelan) − MAE(default); positif berarti penyetelan memperburuk. Model tunggal = rata-rata MAE per seed.

| keluarga | mekanisme | efek ansambel (rata-rata) | efek model tunggal (rata-rata) | sel memburuk (ansambel) | sel memburuk (tunggal) | n |
| --- | --- | --- | --- | --- | --- | --- |
| bilstm | gwo_levy | 0,0550 | 0,0362 | 5 | 4 | 5 |
| bilstm | random | 0,0443 | 0,0137 | 5 | 3 | 5 |
| bilstm | tpe | 0,0243 | −0,0059 | 4 | 1 | 5 |
| patchtst | gwo_levy | −0,0154 | −0,0868 | 1 | 0 | 5 |
| patchtst | random | −0,0236 | −0,1284 | 0 | 0 | 5 |
| patchtst | tpe | −0,0349 | −0,1389 | 1 | 0 | 5 |

## S2. Konvergensi pencarian

Kurva rata-rata dan rentang antar ulangan pada kurva_konvergensi.png; angka pada kurva_konvergensi.csv.

| keluarga | mekanisme | terbaik setelah 10 | setelah 25 | setelah 50 |
| --- | --- | --- | --- | --- |
| bilstm | gwo_levy | 0,4154 | 0,3589 | 0,3390 |
| bilstm | random | 0,4627 | 0,3615 | 0,3494 |
| bilstm | tpe | 0,4110 | 0,3695 | 0,3256 |
| patchtst | gwo_levy | 0,6430 | 0,4931 | 0,4394 |
| patchtst | random | 0,6755 | 0,6140 | 0,4931 |
| patchtst | tpe | 0,7314 | 0,4610 | 0,3935 |