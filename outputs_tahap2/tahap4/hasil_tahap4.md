# Hasil Analisis Tahap 4 (tabel untuk naskah)

Disusun oleh `analisis_tahap4.py`. Ulangan 0 memuat tiga arsitektur dengan 10 seed pelatihan; ulangan 1 sampai 4 hanya BiLSTM dan PatchTST. Angka memakai koma desimal.

## T1. Kinerja ulangan 0 (urut MAE)

| config | MAE | RMSE | SMAPE | MASE_per_origin | RelMAE |
| --- | --- | --- | --- | --- | --- |
| bilstm|default | 0,3892 | 0,5041 | 4,5331 | 1,0287 | 0,9577 |
| baseline|naive | 0,4064 | 0,5227 | 4,4789 | 1,0780 | 1,0000 |
| baseline|trend_LR | 0,4087 | 0,5312 | 4,8042 | 1,0831 | 1,0058 |
| patchtst|tpe | 0,4108 | 0,5328 | 4,8472 | 1,0896 | 1,0108 |
| bilstm|tpe | 0,4291 | 0,5537 | 4,8345 | 1,1380 | 1,0558 |
| baseline|ARIMA_011 | 0,4294 | 0,5524 | 4,8669 | 1,1391 | 1,0566 |
| tabpfn|random | 0,4426 | 0,6001 | 4,9236 | 1,1766 | 1,0890 |
| tabpfn|tpe | 0,4427 | 0,5993 | 4,9264 | 1,1773 | 1,0893 |
| tabpfn|gwo_levy | 0,4429 | 0,6000 | 4,9263 | 1,1778 | 1,0898 |
| tabpfn|default | 0,4448 | 0,6072 | 4,9339 | 1,1834 | 1,0946 |
| patchtst|gwo_levy | 0,4580 | 0,5710 | 5,3173 | 1,2132 | 1,1271 |
| baseline|ETS | 0,4581 | 0,5980 | 5,4066 | 1,2146 | 1,1273 |
| patchtst|random | 0,4581 | 0,5803 | 5,2144 | 1,2148 | 1,1273 |
| bilstm|random | 0,4611 | 0,5859 | 5,3205 | 1,2227 | 1,1346 |
| patchtst|default | 0,4623 | 0,5711 | 5,3041 | 1,2209 | 1,1375 |
| bilstm|gwo_levy | 0,4965 | 0,6256 | 5,5721 | 1,3184 | 1,2217 |


## T2. Efek optimasi terhadap default (ulangan 0)

Delta = MAE default dikurangi MAE mekanisme; positif berarti penyetelan membantu. Holm atas sembilan uji. IK 95% adalah selang t biasa tanpa penyesuaian; IK bootstrap silang disesuaikan untuk sembilan uji.

| arsitektur | mekanisme | delta_MAE | p_t | p_wilcoxon | ik95_lo | ik95_hi | ik_boot_lo | ik_boot_hi | p_t_holm | p_wilcoxon_holm |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| tabpfn | tpe | 0,0021 | 0,2155 | 0,2854 | -0,0013 | 0,0056 | -0,0182 | 0,0225 | 1,0000 | 1,0000 |
| tabpfn | gwo_levy | 0,0019 | 0,2251 | 0,3092 | -0,0013 | 0,0051 | -0,0168 | 0,0204 | 1,0000 | 1,0000 |
| tabpfn | random | 0,0022 | 0,2412 | 0,3174 | -0,0016 | 0,0061 | -0,0160 | 0,0216 | 1,0000 | 1,0000 |
| bilstm | tpe | -0,0399 | 0,0030 | 0,0041 | -0,0652 | -0,0146 | -0,1874 | 0,0987 | 0,0207 | 0,0285 |
| bilstm | gwo_levy | -0,1073 | 3,7e-09 | 8,1e-10 | -0,1348 | -0,0798 | -0,2615 | 0,0625 | 3,4e-08 | 7,3e-09 |
| bilstm | random | -0,0719 | 4,1e-07 | 5,0e-07 | -0,0952 | -0,0486 | -0,2257 | 0,0815 | 3,3e-06 | 4,0e-06 |
| patchtst | tpe | 0,0515 | 0,0186 | 0,0391 | 0,0092 | 0,0938 | -0,1708 | 0,2684 | 0,1118 | 0,2346 |
| patchtst | gwo_levy | 0,0042 | 0,8234 | 0,6243 | -0,0340 | 0,0424 | -0,1901 | 0,1961 | 1,0000 | 1,0000 |
| patchtst | random | 0,0041 | 0,7998 | 0,9194 | -0,0286 | 0,0369 | -0,2361 | 0,1932 | 1,0000 | 1,0000 |


Friedman atas efek lintas tiga arsitektur per mekanisme:

| mekanisme | chi2 | df | p | W_Kendall | p_holm_3_mekanisme |
| --- | --- | --- | --- | --- | --- |
| tpe | 9,2353 | 2 | 0,0099 | 0,1358 | 0,0099 |
| gwo_levy | 40,6471 | 2 | 1,5e-09 | 0,5978 | 4,5e-09 |
| random | 27,5882 | 2 | 1,0e-06 | 0,4057 | 2,0e-06 |


## T3. MAE per origin dan rasio terhadap naive (ulangan 0)

| config | mae_2020 | mae_2021 | mae_2022 | mae_2023 | mae_2024 | mae_2025 | rasio_2020 | rasio_2021 | rasio_2022 | rasio_2023 | rasio_2024 | rasio_2025 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline|ARIMA_011 | 0,3188 | 0,3750 | 0,6443 | 0,2680 | 0,3757 | 0,5945 | 0,9609 | 1,1136 | 1,1451 | 1,1138 | 1,1297 | 0,9376 |
| baseline|ETS | 0,3804 | 0,6672 | 0,5194 | 0,2470 | 0,2921 | 0,6425 | 1,1467 | 1,9811 | 0,9231 | 1,0268 | 0,8784 | 1,0135 |
| baseline|naive | 0,3318 | 0,3368 | 0,5626 | 0,2406 | 0,3326 | 0,6340 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 1,0000 |
| baseline|trend_LR | 0,3431 | 0,4490 | 0,3828 | 0,2316 | 0,3555 | 0,6904 | 1,0340 | 1,3334 | 0,6804 | 0,9626 | 1,0690 | 1,0889 |
| bilstm|default | 0,3440 | 0,3613 | 0,5716 | 0,3684 | 0,2059 | 0,4840 | 1,0368 | 1,0730 | 1,0159 | 1,5311 | 0,6190 | 0,7635 |
| bilstm|gwo_levy | 0,4136 | 0,5779 | 0,8738 | 0,2421 | 0,3851 | 0,4864 | 1,2467 | 1,7160 | 1,5530 | 1,0061 | 1,1581 | 0,7672 |
| bilstm|random | 0,4680 | 0,6444 | 0,7171 | 0,2300 | 0,2524 | 0,4546 | 1,4107 | 1,9134 | 1,2745 | 0,9560 | 0,7590 | 0,7171 |
| bilstm|tpe | 0,3884 | 0,6103 | 0,6289 | 0,2166 | 0,2782 | 0,4520 | 1,1707 | 1,8122 | 1,1178 | 0,9001 | 0,8365 | 0,7129 |
| patchtst|default | 0,3923 | 0,3852 | 0,3912 | 0,3785 | 0,5695 | 0,6568 | 1,1825 | 1,1437 | 0,6953 | 1,5733 | 1,7124 | 1,0360 |
| patchtst|gwo_levy | 0,3506 | 0,5779 | 0,5955 | 0,3328 | 0,2951 | 0,5964 | 1,0569 | 1,7160 | 1,0583 | 1,3831 | 0,8873 | 0,9407 |
| patchtst|random | 0,3703 | 0,5713 | 0,6943 | 0,2733 | 0,3574 | 0,4822 | 1,1162 | 1,6963 | 1,2341 | 1,1359 | 1,0747 | 0,7606 |
| patchtst|tpe | 0,3979 | 0,5142 | 0,6215 | 0,2069 | 0,2389 | 0,4851 | 1,1993 | 1,5268 | 1,1046 | 0,8601 | 0,7183 | 0,7652 |
| tabpfn|default | 0,3029 | 0,3669 | 1,0736 | 0,2703 | 0,2097 | 0,4454 | 0,9130 | 1,0894 | 1,9082 | 1,1236 | 0,6307 | 0,7025 |
| tabpfn|gwo_levy | 0,3028 | 0,3887 | 1,0432 | 0,2760 | 0,2033 | 0,4433 | 0,9126 | 1,1541 | 1,8542 | 1,1470 | 0,6113 | 0,6992 |
| tabpfn|random | 0,3083 | 0,3552 | 1,0445 | 0,2916 | 0,2043 | 0,4514 | 0,9293 | 1,0549 | 1,8564 | 1,2122 | 0,6144 | 0,7120 |
| tabpfn|tpe | 0,3027 | 0,3906 | 1,0398 | 0,2762 | 0,2036 | 0,4432 | 0,9125 | 1,1599 | 1,8480 | 1,1482 | 0,6120 | 0,6990 |


## T4a. Konsistensi antarmekanisme antar ulangan

Dengan lima ulangan, Wilcoxon eksak dua arah tidak dapat lebih kecil dari 0,0625.

| arsitektur | A | B | selisih_rata | sd_antar_ulangan | A_lebih_baik_di | dari | p_wilcoxon_eksak | selisih_per_ulangan |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| bilstm | tpe | gwo_levy | -0,0254 | 0,0355 | 4 | 5 | 0,3125 | -0,0674 -0,0060 0,0129 -0,0076 -0,0587 |
| bilstm | tpe | random | -0,0154 | 0,0218 | 4 | 5 | 0,1875 | -0,0320 0,0193 -0,0072 -0,0291 -0,0280 |
| bilstm | gwo_levy | random | 0,0100 | 0,0283 | 2 | 5 | 0,3125 | 0,0354 0,0253 -0,0201 -0,0214 0,0308 |
| patchtst | tpe | gwo_levy | -0,0059 | 0,0447 | 2 | 5 | 1,0000 | -0,0473 0,0510 0,0101 0,0122 -0,0555 |
| patchtst | tpe | random | -0,0181 | 0,0354 | 3 | 5 | 0,6250 | -0,0474 -0,0129 0,0147 0,0163 -0,0612 |
| patchtst | gwo_levy | random | -0,0122 | 0,0292 | 3 | 5 | 0,6250 | -0,0001 -0,0639 0,0046 0,0041 -0,0058 |


## T4b. Hasil penyetelan terhadap naive per ulangan

| arsitektur | mekanisme | ulangan_di_bawah_naive | dari | mae_min | mae_maks |
| --- | --- | --- | --- | --- | --- |
| bilstm | tpe | 1 | 5 | 0,3956 | 0,4397 |
| bilstm | gwo_levy | 0 | 5 | 0,4224 | 0,4965 |
| bilstm | random | 0 | 5 | 0,4204 | 0,4611 |
| patchtst | tpe | 1 | 5 | 0,4045 | 0,4656 |
| patchtst | gwo_levy | 1 | 5 | 0,3951 | 0,4599 |
| patchtst | random | 0 | 5 | 0,4351 | 0,4657 |


## T5. Biaya penyetelan (detik per sel) dan jumlah pelatihan

| family | optimizer | mean | min | max | count |
| --- | --- | --- | --- | --- | --- |
| bilstm | gwo_levy | 766,4 | 522,2 | 1204,2 | 5 |
| bilstm | random | 589,7 | 422,4 | 743,3 | 5 |
| bilstm | tpe | 1147,7 | 688,5 | 1828,5 | 5 |
| patchtst | gwo_levy | 882,4 | 410,9 | 1159,9 | 5 |
| patchtst | random | 648,7 | 423,4 | 877,9 | 5 |
| patchtst | tpe | 680,3 | 542,3 | 877,7 | 5 |
| tabpfn | gwo_levy | 1389,4 | 1389,4 | 1389,4 | 1 |
| tabpfn | random | 1034,8 | 1034,8 | 1034,8 | 1 |
| tabpfn | tpe | 1148,1 | 1148,1 | 1148,1 | 1 |



| tahap | pelatihan_per_sel | pelatihan_per_konfigurasi |
| --- | --- | --- |
| penyetelan (50 evaluasi x 2 origin validasi x 1 seed) | 100 | n/a |
| seleksi ulang (5 kandidat x 3 seed x 2 origin) | 30 | n/a |
| evaluasi akhir (6 origin x 10 seed) | n/a | 60 |
| konfigurasi default (tanpa penyetelan) | n/a | 60 |


## T6. Objektif jendela 2018-2019: default dibanding hasil penyetelan

| arsitektur | ulangan | mekanisme | validasi_default | validasi_terpilih | terpilih_lebih_baik_pada_validasi |
| --- | --- | --- | --- | --- | --- |
| bilstm | 0 | tpe | 0,8972 | 0,3330 | True |
| bilstm | 0 | gwo_levy | 0,8972 | 0,3842 | True |
| bilstm | 0 | random | 0,8972 | 0,3534 | True |
| bilstm | 1 | tpe | 0,8972 | 0,3488 | True |
| bilstm | 1 | gwo_levy | 0,8972 | 0,4090 | True |
| bilstm | 1 | random | 0,8972 | 0,3749 | True |
| bilstm | 2 | tpe | 0,8972 | 0,3411 | True |
| bilstm | 2 | gwo_levy | 0,8972 | 0,3524 | True |
| bilstm | 2 | random | 0,8972 | 0,4180 | True |
| bilstm | 3 | tpe | 0,8972 | 0,3589 | True |
| bilstm | 3 | gwo_levy | 0,8972 | 0,3870 | True |
| bilstm | 3 | random | 0,8972 | 0,3730 | True |
| bilstm | 4 | tpe | 0,8972 | 0,3976 | True |
| bilstm | 4 | gwo_levy | 0,8972 | 0,3898 | True |
| bilstm | 4 | random | 0,8972 | 0,4231 | True |
| patchtst | 0 | tpe | 1,9100 | 0,4082 | True |
| patchtst | 0 | gwo_levy | 1,9100 | 0,4383 | True |
| patchtst | 0 | random | 1,9100 | 0,5243 | True |
| patchtst | 1 | tpe | 1,9100 | 0,4720 | True |
| patchtst | 1 | gwo_levy | 1,9100 | 0,5545 | True |
| patchtst | 1 | random | 1,9100 | 0,5735 | True |
| patchtst | 2 | tpe | 1,9100 | 0,5158 | True |
| patchtst | 2 | gwo_levy | 1,9100 | 0,6011 | True |
| patchtst | 2 | random | 1,9100 | 0,5145 | True |
| patchtst | 3 | tpe | 1,9100 | 0,4785 | True |
| patchtst | 3 | gwo_levy | 1,9100 | 0,4727 | True |
| patchtst | 3 | random | 1,9100 | 0,5226 | True |
| patchtst | 4 | tpe | 1,9100 | 0,4098 | True |
| patchtst | 4 | gwo_levy | 1,9100 | 0,4544 | True |
| patchtst | 4 | random | 1,9100 | 0,4554 | True |


Hasil penyetelan lebih baik daripada default pada validasi di 30 dari 30 sel.
