# Hasil Analisis Tahap 3 (keluaran Tahap 2)

Laporan ini disusun oleh `analisis_tahap3.py` dari `outputs_tahap2/` (ulangan 0, 10 seed pelatihan) dan `u1`..`u4` (ulangan 1 sampai 4, BiLSTM dan PatchTST). Seluruh angka memakai koma desimal. Selang bootstrap silang mengundi provinsi dan origin terpisah dan konservatif karena hanya ada enam origin.

## A1. Tiap konfigurasi dibandingkan dengan naive (ulangan 0)

Selisih = MAE konfigurasi dikurangi MAE naive (negatif berarti lebih baik). Holm dan selang bootstrap (tingkat Bonferroni) dihitung atas 17 konfigurasi.

| config | selisih_vs_naive | p_wilcoxon | p_holm | ik_lo | ik_hi | origin_lebih_baik |
| --- | --- | --- | --- | --- | --- | --- |
| bilstm|default | -0,0172 | 0,6484 | 1,0000 | -0,1436 | 0,1020 | 2 |
| baseline|AR1_FE | 0,0003 | 0,7230 | 1,0000 | -0,0611 | 0,0881 | 5 |
| baseline|trend_LR | 0,0023 | 0,6486 | 1,0000 | -0,1517 | 0,1335 | 2 |
| patchtst|tpe | 0,0044 | 0,6123 | 1,0000 | -0,1368 | 0,1698 | 3 |
| bilstm|tpe | 0,0227 | 0,0445 | 0,2557 | -0,1378 | 0,2168 | 3 |
| baseline|ARIMA_011 | 0,0230 | 0,0273 | 0,1913 | -0,0369 | 0,0917 | 2 |
| tabpfn|random | 0,0362 | 0,0061 | 0,0584 | -0,1545 | 0,3422 | 3 |
| tabpfn|tpe | 0,0363 | 0,0049 | 0,0584 | -0,1616 | 0,3457 | 3 |
| tabpfn|gwo_levy | 0,0365 | 0,0049 | 0,0584 | -0,1617 | 0,3473 | 3 |
| tabpfn|default | 0,0384 | 0,0032 | 0,0415 | -0,1587 | 0,3629 | 3 |
| baseline|AR2_FE | 0,0495 | 2,8e-06 | 4,5e-05 | -0,0165 | 0,1325 | 1 |
| patchtst|gwo_levy | 0,0516 | 0,0077 | 0,0615 | -0,0728 | 0,2036 | 2 |
| baseline|ETS | 0,0517 | 0,0426 | 0,2557 | -0,0908 | 0,2675 | 2 |
| patchtst|random | 0,0518 | 0,0015 | 0,0205 | -0,1037 | 0,2120 | 1 |
| bilstm|random | 0,0547 | 6,2e-05 | 0,0009 | -0,1322 | 0,2571 | 3 |
| patchtst|default | 0,0559 | 0,0055 | 0,0584 | -0,1298 | 0,2153 | 1 |
| bilstm|gwo_levy | 0,0901 | 3,7e-07 | 6,4e-06 | -0,0871 | 0,2776 | 1 |


Konfigurasi yang lebih baik daripada naive pada uji provinsi setelah Holm: **0 dari 17**.

## A2. Perbandingan langsung antarmekanisme (ulangan 0)

Margin kesetaraan TOST 0,005 titik persentase (sekitar 1% dari MAE naive); sensitivitas pada 0,01 dan 0,02 di bawah. Pasangan dengan prediksi identik ditandai dan tidak dihitung sebagai temuan kesetaraan.

| arsitektur | A | B | selisih_A_minus_B | p_wilcoxon | p_holm | ik_lo | ik_hi | p_tost | setara_pada_margin | prediksi_identik |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| bilstm | tpe | gwo_levy | -0,0674 | 1,0e-08 | 9,2e-08 | -0,1848 | 0,0143 | 1,0000 | False | False |
| bilstm | tpe | random | -0,0320 | 0,0003 | 0,0019 | -0,0877 | 0,0182 | 0,9991 | False | False |
| bilstm | gwo_levy | random | 0,0354 | 2,9e-05 | 0,0002 | -0,0536 | 0,1453 | 0,9990 | False | False |
| patchtst | tpe | gwo_levy | -0,0473 | 0,0019 | 0,0096 | -0,1368 | 0,0495 | 0,9968 | False | False |
| patchtst | tpe | random | -0,0474 | 8,1e-06 | 6,5e-05 | -0,1163 | 0,0210 | 0,9998 | False | False |
| patchtst | gwo_levy | random | -0,0001 | 0,7357 | 1,0000 | -0,1027 | 0,0977 | 0,3765 | False | False |
| tabpfn | tpe | gwo_levy | -0,0002 | 0,3258 | 1,0000 | -0,0024 | 0,0017 | 4,3e-25 | True | False |
| tabpfn | tpe | random | 0,0001 | 0,6363 | 1,0000 | -0,0139 | 0,0227 | 1,0e-05 | True | False |
| tabpfn | gwo_levy | random | 0,0003 | 0,8132 | 1,0000 | -0,0136 | 0,0214 | 1,7e-05 | True | False |


Friedman tiga mekanisme per arsitektur:

| arsitektur | friedman_chi2 | friedman_df | friedman_p | friedman_W_Kendall | friedman_p_holm |
| --- | --- | --- | --- | --- | --- |
| bilstm | 44,8824 | 2 | 1,8e-10 | 0,6600 | 5,4e-10 |
| patchtst | 14,3529 | 2 | 0,0008 | 0,2111 | 0,0015 |
| tabpfn | 1,4706 | 2 | 0,4794 | 0,0216 | 0,4794 |


Sensitivitas margin (jumlah pasangan setara, tidak termasuk pasangan identik):

- margin 0,005: 3 dari 9
- margin 0,010: 3 dari 9
- margin 0,020: 3 dari 9

## B1. MAE per ulangan penyetelan (BiLSTM dan PatchTST)

Ulangan = pengulangan seluruh pencarian hyperparameter dengan peracak awal berbeda. Default tidak ikut dicari ulang, jadi variasi default hanya mencerminkan determinisme pelatihan.

| config | 0 | 1 | 2 | 3 | 4 | rata | sd | min | maks |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| bilstm|default | 0,3892 | 0,3892 | 0,3892 | 0,3892 | 0,3892 | 0,3892 | 0,0000 | 0,3892 | 0,3892 |
| bilstm|tpe | 0,4291 | 0,4397 | 0,4370 | 0,4148 | 0,3956 | 0,4232 | 0,0183 | 0,3956 | 0,4397 |
| bilstm|gwo_levy | 0,4965 | 0,4457 | 0,4242 | 0,4224 | 0,4543 | 0,4486 | 0,0301 | 0,4224 | 0,4965 |
| bilstm|random | 0,4611 | 0,4204 | 0,4442 | 0,4438 | 0,4236 | 0,4386 | 0,0167 | 0,4204 | 0,4611 |
| patchtst|default | 0,4623 | 0,4623 | 0,4623 | 0,4623 | 0,4623 | 0,4623 | 5,6e-17 | 0,4623 | 0,4623 |
| patchtst|tpe | 0,4108 | 0,4460 | 0,4656 | 0,4514 | 0,4045 | 0,4356 | 0,0267 | 0,4045 | 0,4656 |
| patchtst|gwo_levy | 0,4580 | 0,3951 | 0,4555 | 0,4392 | 0,4599 | 0,4415 | 0,0272 | 0,3951 | 0,4599 |
| patchtst|random | 0,4581 | 0,4589 | 0,4509 | 0,4351 | 0,4657 | 0,4537 | 0,0117 | 0,4351 | 0,4657 |
| baseline|naive | 0,4064 | 0,4064 | 0,4064 | 0,4064 | 0,4064 | 0,4064 | 6,2e-17 | 0,4064 | 0,4064 |


Rentang MAE default antar ulangan: BiLSTM 0,000000, PatchTST 5,6e-17 (0 berarti pelatihan default sepenuhnya dapat diulang).

## B2. Manfaat penyetelan terhadap default per ulangan

| arsitektur | mekanisme | ulangan_lebih_baik_dari_default | dari | selisih_rata | selisih_min | selisih_maks |
| --- | --- | --- | --- | --- | --- | --- |
| bilstm | tpe | 0 | 5 | 0,0340 | 0,0064 | 0,0506 |
| bilstm | gwo_levy | 0 | 5 | 0,0594 | 0,0332 | 0,1073 |
| bilstm | random | 0 | 5 | 0,0494 | 0,0312 | 0,0719 |
| patchtst | tpe | 4 | 5 | -0,0266 | -0,0578 | 0,0033 |
| patchtst | gwo_levy | 5 | 5 | -0,0207 | -0,0672 | -0,0023 |
| patchtst | random | 4 | 5 | -0,0085 | -0,0272 | 0,0035 |


Jumlah ulangan tempat tiap mekanisme menjadi yang terbaik di antara ketiganya:

| arsitektur | menang_tpe | menang_gwo_levy | menang_random |
| --- | --- | --- | --- |
| bilstm | 3 | 1 | 1 |
| patchtst | 2 | 1 | 2 |


## B3. Perbandingan antarmekanisme pada galat yang dirata-ratakan atas ulangan

| arsitektur | A | B | selisih_A_minus_B | p_wilcoxon | p_holm | ik_lo | ik_hi | p_tost | setara_pada_margin |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| bilstm | tpe | gwo_levy | -0,0254 | 2,2e-06 | 1,1e-05 | -0,1212 | 0,0263 | 0,9999 | False |
| bilstm | tpe | random | -0,0154 | 3,2e-07 | 1,9e-06 | -0,0437 | 0,0032 | 1,0000 | False |
| bilstm | gwo_levy | random | 0,0100 | 0,0065 | 0,0195 | -0,0307 | 0,0790 | 0,8723 | False |
| patchtst | tpe | gwo_levy | -0,0059 | 0,3974 | 0,3974 | -0,0656 | 0,0562 | 0,5481 | False |
| patchtst | tpe | random | -0,0181 | 0,0002 | 0,0008 | -0,0578 | 0,0244 | 0,9983 | False |
| patchtst | gwo_levy | random | -0,0122 | 0,0238 | 0,0475 | -0,0521 | 0,0213 | 0,9146 | False |


## C. Nilai validasi terpilih terhadap MAE luar sampel

Spearman antara nilai terpilih pada jendela 2018-2019 (rata-rata tiga seed) dan MAE luar sampel, tiga mekanisme dikali ulangan.

| arsitektur | n_titik | rho_spearman | p |
| --- | --- | --- | --- |
| bilstm | 15 | 0,0179 | 0,9496 |
| patchtst | 15 | 0,1214 | 0,6664 |


## D. Pola hyperparameter terpilih (seluruh ulangan)

| pola | jumlah | dari |
| --- | --- | --- |
| BiLSTM: layers = 1 (dropout tidak aktif) | 12 | 15 |
| BiLSTM: W = 2 (batas bawah ruang) | 10 | 15 |
| BiLSTM: epochs = 80 (batas atas ruang) | 10 | 15 |
| PatchTST: patch = 1 (urutan lag tidak dikodekan) | 8 | 15 |
| PatchTST: W = 2 (batas bawah ruang) | 11 | 15 |
| PatchTST: epochs = 80 (batas atas ruang) | 12 | 15 |


## E. Variasi antar seed pelatihan dan efek ansambel (ulangan 0)

| config | mae_seed_rata | mae_seed_min | mae_seed_maks | sd_antar_seed | mae_ansambel | keuntungan_ansambel |
| --- | --- | --- | --- | --- | --- | --- |
| bilstm|default | 0,4610 | 0,4232 | 0,4919 | 0,0240 | 0,3892 | 0,0718 |
| bilstm|gwo_levy | 0,5313 | 0,4505 | 0,6487 | 0,0602 | 0,4965 | 0,0348 |
| bilstm|random | 0,4850 | 0,3822 | 0,5407 | 0,0536 | 0,4611 | 0,0239 |
| bilstm|tpe | 0,4715 | 0,4078 | 0,5490 | 0,0544 | 0,4291 | 0,0425 |
| patchtst|default | 0,6314 | 0,5617 | 0,7104 | 0,0567 | 0,4623 | 0,1691 |
| patchtst|gwo_levy | 0,5417 | 0,4513 | 0,6371 | 0,0661 | 0,4580 | 0,0837 |
| patchtst|random | 0,5252 | 0,4158 | 0,6098 | 0,0701 | 0,4581 | 0,0671 |
| patchtst|tpe | 0,5277 | 0,4090 | 0,6344 | 0,0729 | 0,4108 | 0,1169 |
| tabpfn|default | 0,4474 | 0,4265 | 0,4637 | 0,0140 | 0,4448 | 0,0026 |
| tabpfn|gwo_levy | 0,4441 | 0,4314 | 0,4626 | 0,0108 | 0,4429 | 0,0012 |
| tabpfn|random | 0,4446 | 0,4347 | 0,4624 | 0,0079 | 0,4426 | 0,0020 |
| tabpfn|tpe | 0,4438 | 0,4314 | 0,4622 | 0,0108 | 0,4427 | 0,0011 |


Keuntungan ansambel 10 seed terhadap satu seed: rata-rata 0,0514, maksimum 0,1691.


Baseline AR(1) dan AR(2) global dengan efek tetap provinsi ikut diuji pada bagian A1.
