# Ringkasan angka naskah Revisi Mayor v3

Sumber: CSV di folder ini + `outputs_tahap2/{tahap3,tahap4}/`. Angka memakai koma desimal.

## Tabel 1 - panel (komposit vs lama)

| tahun | rata K | sb K | min K | max K | rata L | sb L | max L |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2015 | 11,85 | 6,21 | 3,93 | 28,17 | 11,85 | 6,21 | 28,17 |
| 2016 | 11,51 | 6,20 | 3,75 | 28,54 | 11,51 | 6,20 | 28,54 |
| 2017 | 11,32 | 6,01 | 3,77 | 27,62 | 11,32 | 6,01 | 27,62 |
| 2018 | 10,81 | 5,78 | 3,57 | 27,74 | 10,81 | 5,78 | 27,74 |
| 2019 | 10,46 | 5,68 | 3,47 | 27,53 | 10,46 | 5,68 | 27,53 |
| 2020 | 10,43 | 5,44 | 3,78 | 26,64 | 10,43 | 5,44 | 26,64 |
| 2021 | 10,76 | 5,40 | 4,53 | 26,86 | 10,76 | 5,40 | 26,86 |
| 2022 | 10,24 | 5,25 | 4,45 | 26,56 | 10,24 | 5,25 | 26,56 |
| 2023 | 10,09 | 5,18 | 4,25 | 26,03 | 10,09 | 5,18 | 26,03 |
| 2024 | 9,76 | 5,08 | 4,00 | 25,82 | 9,57 | 4,57 | 21,66 |
| 2025 | 9,16 | 4,89 | 3,72 | 25,47 | 9,02 | 4,45 | 20,66 |

- rata |delta| tahunan: lama 0,431 -> komposit 0,399
- rentang panel komposit: 3,47 - 28,54 (lama 3,47 - 28,54)
- narasi "kejanggalan 2024" gugur: maksimum 2024 komposit meneruskan 2023 (lihat kolom max K vs max L)

## Skala MASE per origin (Persamaan 9 baru)

| origin | komposit | lama | berubah |
| --- | --- | --- | --- |
| 2020 | 0,3868 | 0,3868 | - |
| 2021 | 0,3758 | 0,3758 | - |
| 2022 | 0,3693 | 0,3693 | - |
| 2023 | 0,3969 | 0,3969 | - |
| 2024 | 0,3774 | 0,3774 | - |
| 2025 | 0,3724 | 0,4019 | ya |

## Tabel 4 - kinerja ulangan 0 (urut MAE)

| # | config | MAE | RMSE | SMAPE | MASE | RelMAE |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | bilstm|default | 0.3892 | 0.5041 | 4.533 | 1.0287 | 0.9577 |
| 2 | baseline|naive | 0.4064 | 0.5227 | 4.479 | 1.0780 | 1.0000 |
| 3 | baseline|trend_LR | 0.4087 | 0.5312 | 4.804 | 1.0831 | 1.0058 |
| 4 | patchtst|tpe | 0.4108 | 0.5328 | 4.847 | 1.0896 | 1.0108 |
| 5 | bilstm|tpe | 0.4291 | 0.5537 | 4.835 | 1.1380 | 1.0558 |
| 6 | baseline|ARIMA_011 | 0.4294 | 0.5524 | 4.867 | 1.1391 | 1.0566 |
| 7 | tabpfn|random | 0.4426 | 0.6001 | 4.924 | 1.1766 | 1.0890 |
| 8 | tabpfn|tpe | 0.4427 | 0.5993 | 4.926 | 1.1773 | 1.0893 |
| 9 | tabpfn|gwo_levy | 0.4429 | 0.6000 | 4.926 | 1.1778 | 1.0898 |
| 10 | tabpfn|default | 0.4448 | 0.6072 | 4.934 | 1.1834 | 1.0946 |
| 11 | patchtst|gwo_levy | 0.4580 | 0.5710 | 5.317 | 1.2132 | 1.1271 |
| 12 | baseline|ETS | 0.4581 | 0.5980 | 5.407 | 1.2146 | 1.1273 |
| 13 | patchtst|random | 0.4581 | 0.5803 | 5.214 | 1.2148 | 1.1273 |
| 14 | bilstm|random | 0.4611 | 0.5859 | 5.321 | 1.2227 | 1.1346 |
| 15 | patchtst|default | 0.4623 | 0.5711 | 5.304 | 1.2209 | 1.1375 |
| 16 | bilstm|gwo_levy | 0.4965 | 0.6256 | 5.572 | 1.3184 | 1.2217 |

- naive 0.4064; di bawah naive: 1 dari 16 (bilstm|default)
- RelMAE konfigurasi hasil penyetelan: 1.011 - 1.222

## Tabel 5 - efek optimasi vs default (u0)

uji utama = uji-t berpasangan per provinsi + Holm-9 (p_t, p_t_holm); ik95 = selang t 95% biasa; ik_boot = bootstrap silang Bonferroni-9

| arsitektur | mekanisme | delta | ik95 | p_t | p_t_holm | p_wilk_holm | ik_boot | dua ukuran |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| tabpfn | tpe | +0.0021 | [-0.0013; +0.0056] | 0.2155 | 1.0000 | 1.0000 | [-0.0182; +0.0225] | tidak |
| tabpfn | gwo_levy | +0.0019 | [-0.0013; +0.0051] | 0.2251 | 1.0000 | 1.0000 | [-0.0168; +0.0204] | tidak |
| tabpfn | random | +0.0022 | [-0.0016; +0.0061] | 0.2412 | 1.0000 | 1.0000 | [-0.0160; +0.0216] | tidak |
| bilstm | tpe | -0.0399 | [-0.0652; -0.0146] | 0.0030 | 0.0207 | 0.0285 | [-0.1874; +0.0987] | tidak |
| bilstm | gwo_levy | -0.1073 | [-0.1348; -0.0798] | 0.0000 | 0.0000 | 0.0000 | [-0.2615; +0.0625] | tidak |
| bilstm | random | -0.0719 | [-0.0952; -0.0486] | 0.0000 | 0.0000 | 0.0000 | [-0.2257; +0.0815] | tidak |
| patchtst | tpe | +0.0515 | [+0.0092; +0.0938] | 0.0186 | 0.1118 | 0.2346 | [-0.1708; +0.2684] | tidak |
| patchtst | gwo_levy | +0.0042 | [-0.0340; +0.0424] | 0.8234 | 1.0000 | 1.0000 | [-0.1901; +0.1961] | tidak |
| patchtst | random | +0.0041 | [-0.0286; +0.0369] | 0.7998 | 1.0000 | 1.0000 | [-0.2361; +0.1932] | tidak |

- ik bootstrap Bonferroni-9 memuat nol pada 9 dari 9 sel; uji-t Holm menandai 3 sel (bilstm); keduanya sama-sama menandai perbedaan pada 0 sel, tidak sepakat pada 3 sel (bilstm), dan sama-sama tidak menemukan perbedaan pada 6 sel -> laporkan keduanya apa adanya

## Friedman + pasangan lintas arsitektur (per mekanisme)

- tpe: chi2=9.235, p=9.88e-03, Holm(3)=0.0099
- gwo_levy: chi2=40.647, p=1.49e-09, Holm(3)=0.0000
- random: chi2=27.588, p=1.02e-06, Holm(3)=0.0000
- tpe tabpfn-bilstm: delta=+0.0136, p=0.1293, Holm3=0.2586, Holm9=0.7758
- tpe tabpfn-patchtst: delta=+0.0319, p=0.0669, Holm3=0.2008, Holm9=0.4684
- tpe bilstm-patchtst: delta=+0.0183, p=0.1682, Holm3=0.2586, Holm9=0.8410
- gwo_levy tabpfn-bilstm: delta=-0.0536, p=0.0000, Holm3=0.0001, Holm9=0.0003
- gwo_levy tabpfn-patchtst: delta=-0.0152, p=0.3880, Holm3=0.3880, Holm9=0.8410
- gwo_levy bilstm-patchtst: delta=+0.0384, p=0.0548, Holm3=0.1095, Holm9=0.4382
- random tabpfn-bilstm: delta=-0.0185, p=0.1682, Holm3=0.5046, Holm9=0.8410
- random tabpfn-patchtst: delta=-0.0156, p=0.6243, Holm3=0.6243, Holm9=0.8410
- random bilstm-patchtst: delta=+0.0029, p=0.2485, Holm3=0.5046, Holm9=0.8410

## Tabel 6 - biaya (detik)

| keluarga | TPE | GWO-Lévy | random | satu pelatihan |
| --- | --- | --- | --- | --- |
| tabpfn | 1.148,1 | 1.389,4 | 1.034,8 | 36,8 |
| bilstm | 1.147,7 | 766,4 | 589,7 | 24,3 |
| patchtst | 680,3 | 882,4 | 648,7 | 35,8 |

## Tabel 7 - MAE per ulangan (robustness)

| config | u0 | u1 | u2 | u3 | u4 | rata | sd | < naive |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| bilstm|default | 0.3892 | 0.3892 | 0.3892 | 0.3892 | 0.3892 | 0.3892 | 0.0000 | 5 |
| bilstm|tpe | 0.4291 | 0.4397 | 0.4370 | 0.4148 | 0.3956 | 0.4232 | 0.0183 | 1 |
| bilstm|gwo_levy | 0.4965 | 0.4457 | 0.4242 | 0.4224 | 0.4543 | 0.4486 | 0.0301 | 0 |
| bilstm|random | 0.4611 | 0.4204 | 0.4442 | 0.4438 | 0.4236 | 0.4386 | 0.0167 | 0 |
| patchtst|default | 0.4623 | 0.4623 | 0.4623 | 0.4623 | 0.4623 | 0.4623 | 0.0000 | 0 |
| patchtst|tpe | 0.4108 | 0.4460 | 0.4656 | 0.4514 | 0.4045 | 0.4356 | 0.0267 | 1 |
| patchtst|gwo_levy | 0.4580 | 0.3951 | 0.4555 | 0.4392 | 0.4599 | 0.4415 | 0.0272 | 1 |
| patchtst|random | 0.4581 | 0.4589 | 0.4509 | 0.4351 | 0.4657 | 0.4537 | 0.0117 | 0 |
| baseline|naive | 0.4064 | 0.4064 | 0.4064 | 0.4064 | 0.4064 | 0.4064 | 0.0000 | 0 |

## Tabel 3 - bestval + params terpilih (u0)

| keluarga | mekanisme | bestval | rata3seed | seed | detik |
| --- | --- | --- | --- | --- | --- |
| bilstm | tpe | 0.2976 | 0.3330 | 3964924996 | 1.653,4 |
| bilstm | gwo_levy | 0.3319 | 0.3842 | 3141116543 | 1.204,2 |
| bilstm | random | 0.3305 | 0.3534 | 2613022947 | 655,9 |
| patchtst | tpe | 0.3955 | 0.4082 | 3964924996 | 718,3 |
| patchtst | gwo_levy | 0.3611 | 0.4383 | 3141116543 | 1.081,8 |
| patchtst | random | 0.6157 | 0.5243 | 2613022947 | 748,3 |
| tabpfn | tpe | 0.3499 | 0.3569 | 3964924996 | 1.148,1 |
| tabpfn | gwo_levy | 0.3510 | 0.3579 | 3141116543 | 1.389,4 |
| tabpfn | random | 0.3533 | 0.3536 | 2613022947 | 1.034,8 |

## S dan sigma (bagian 3.4)

| arsitektur | S | sigma default | rentang origin default | sigma/S |
| --- | --- | --- | --- | --- |
| tabpfn | 0.0022 | 0.3185 | 0.210-1.074 | 141.7x |
| bilstm | 0.1073 | 0.1258 | 0.206-0.572 | 1.2x |
| patchtst | 0.0515 | 0.1202 | 0.379-0.657 | 2.3x |

## TOST margin 0,005 (dari tahap3/mekanisme_u0_margin0005.csv)

| arsitektur | A | B | selisih_A_minus_B | p_wilcoxon | p_holm | ik_lo | ik_hi | p_tost | setara_pada_margin |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| bilstm | tpe | gwo_levy | -0.06742 | 1.024e-08 | 9.22e-08 | -0.1848 | 0.01427 | 1 | False |
| bilstm | tpe | random | -0.03203 | 0.0003149 | 0.00189 | -0.08768 | 0.01819 | 0.9991 | False |
| bilstm | gwo_levy | random | 0.0354 | 2.866e-05 | 0.0002006 | -0.0536 | 0.1453 | 0.999 | False |
| patchtst | tpe | gwo_levy | -0.04728 | 0.001916 | 0.009581 | -0.1368 | 0.04951 | 0.9968 | False |
| patchtst | tpe | random | -0.04738 | 8.101e-06 | 6.481e-05 | -0.1163 | 0.02098 | 0.9998 | False |
| patchtst | gwo_levy | random | -0.0001047 | 0.7357 | 1 | -0.1027 | 0.0977 | 0.3765 | False |
| tabpfn | tpe | gwo_levy | -0.0001939 | 0.3258 | 1 | -0.002444 | 0.001685 | 4.267e-25 | True |
| tabpfn | tpe | random | 0.0001099 | 0.6363 | 1 | -0.01385 | 0.02274 | 1e-05 | True |
| tabpfn | gwo_levy | random | 0.0003038 | 0.8132 | 1 | -0.01356 | 0.02135 | 1.686e-05 | True |

- aturan lapor: bilstm tpe-gwo p_holm 9,2e-08 TETAPI ik bootstrap [-0,1848; 0,0143] memuat nol -> keduanya dilaporkan; tabpfn 3 pasangan setara pada margin 0,005 (p_tost), dua pasangan melawan random punya ik lebih lebar dari margin

## T6 - validasi 2018-2019: default vs terpilih

| keluarga | seed0 | seed1 | seed2 | rata |
| --- | --- | --- | --- | --- |
| bilstm | 1.4022 | 0.6468 | 0.6425 | 0.8972 |
| patchtst | 2.1788 | 2.4317 | 1.1194 | 1.9100 |
| tabpfn | 0.3780 | 0.3606 | 0.3921 | 0.3769 |
- terpilih menang di 30/30 sel validasi; di luar sampel bilstm default justru terbaik (0,3892) -> seleksi menyesuaikan diri pada validasi

## Seleksi top-5, seed, dan total biaya

- pemenang ulang berbeda dari pemenang satu seed pada 17 dari 33 sel
- kandidat total 1650, gagal 0, pelatihan pipeline 6930
- detik penyetelan total 27.148,2, detik evaluasi total 53.934,4
- seed lama: satu nilai per ulangan dipakai bersama ketiga mekanisme (common random numbers; GWO-Levy dan random search berbagi awal acak yang sama); seed baru: satu nilai per (ulangan x mekanisme) -> 15 nilai berbeda untuk 33 sel

## Konsistensi antarmekanisme (T4a, tingkat ulangan - dipakai untuk klaim)

| arsitektur | A | B | rata | sd | A menang | p eksak |
| --- | --- | --- | --- | --- | --- | --- |
| bilstm | tpe | gwo_levy | -0.0254 | 0.0355 | 4/5 | 0.3125 |
| bilstm | tpe | random | -0.0154 | 0.0218 | 4/5 | 0.1875 |
| bilstm | gwo_levy | random | +0.0100 | 0.0283 | 2/5 | 0.3125 |
| patchtst | tpe | gwo_levy | -0.0059 | 0.0447 | 2/5 | 1.0000 |
| patchtst | tpe | random | -0.0181 | 0.0354 | 3/5 | 0.6250 |
| patchtst | gwo_levy | random | -0.0122 | 0.0292 | 3/5 | 0.6250 |

Aturan lapor: uji provinsi (tahap3) dan bootstrap silang dilaporkan berdua bila tidak sepakat; klaim antarmekanisme memakai tabel ini (tingkat ulangan), bukan galat rata-rata 5 ulangan.

## Validasi 2018-2019 vs luar sampel (korelasi Spearman)

| arsitektur | n_titik | rho | p | keterangan |
| --- | --- | --- | --- | --- |
| bilstm | 15 | 0,018 | 0,95 | tidak teramatau |
| patchtst | 15 | 0,121 | 0,67 | tidak teramatau |

Aturan lapor: hubungan antara galat validasi 2018-2019 dan galat luar sampel TIDAK TERAMATAU pada kedua arsitektur yang diuji (p > 0,05); sebutkan frasa "tidak teramatau" beserta rho dan p.
