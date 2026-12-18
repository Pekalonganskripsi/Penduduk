# -*- coding: utf-8 -*-
"""
analisis_tambahan.py
Modul pendamping hasilpenelitianv2.ipynb untuk menjawab catatan reviewer (revisi mayor v2).

Isi (nomor mengikuti catatan reviewer):
  3.3  komposit_papua()            panel dengan batas wilayah konsisten (agregasi berbobot)
  3.4  mase_per_origin()           MASE dengan skala yang hanya memakai data sampai origin-1
  3.7  friedman_lengkap(), holm()  statistik Friedman, df, W Kendall, koreksi Holm
  3.1  bandingkan_mekanisme()      uji langsung TPE vs GWO-Levy vs random search + TOST
  3.7  bootstrap_silang()          selang kepercayaan bootstrap silang provinsi x origin,
                                   dengan tingkat kepercayaan yang disesuaikan untuk m uji
  4.2  LogObjektif                 pencatat 50 kandidat (params, nilai objektif, waktu, gagal)
  3.2  seed_optimizer()            benih pencarian independen per (ulangan, mekanisme)
  4.3  simpan_prediksi_per_seed()  format panjang: config, seed, provinsi, origin, yhat

Seluruh fungsi statistik murni numpy/scipy/pandas dan bisa dijalankan tanpa torch/tabpfn.
Jalankan `python analisis_tambahan.py` untuk uji mandiri (data sintetis).
"""
from __future__ import annotations

import itertools
import time
from typing import Dict, List, Sequence

import numpy as np
import pandas as pd
from scipy import stats

# ---------------------------------------------------------------------------
# Utilitas umum
# ---------------------------------------------------------------------------

def holm(p: Sequence[float]) -> np.ndarray:
    """Koreksi Holm (step-down). Mengembalikan p terkoreksi dalam urutan asli."""
    p = np.asarray(p, dtype=float)
    m = len(p)
    order = np.argsort(p)
    out = np.empty(m)
    prev = 0.0
    for rank, idx in enumerate(order):
        prev = max(prev, (m - rank) * p[idx])
        out[idx] = min(1.0, prev)
    return out


# ---------------------------------------------------------------------------
# 3.3  Panel dengan batas wilayah konsisten (Papua dan Papua Barat)
# ---------------------------------------------------------------------------

# Induk -> daftar provinsi yang menyusun wilayah induk pada batas lama.
PEMEKARAN = {
    "Papua": ["Papua", "Papua Selatan", "Papua Tengah", "Papua Pegunungan"],
    "Papua Barat": ["Papua Barat", "Papua Barat Daya"],
}


def komposit_papua(df: pd.DataFrame, pemekaran: Dict[str, List[str]] = PEMEKARAN) -> pd.DataFrame:
    """
    Menyusun ulang P0 provinsi induk pada batas wilayah lama untuk seluruh tahun.

    df wajib berkolom: provinsi, tahun, pct (P0, %), jml_miskin (ribu jiwa).
    Jumlah penduduk tersirat tiap provinsi: pop = jml_miskin / (pct / 100).
    P0 komposit = 100 * sum(jml_miskin) / sum(pop), sehingga bobotnya adalah
    jumlah penduduk dari tabel BPS yang sama (tidak perlu sumber bobot lain).
    Pada tahun ketika provinsi baru belum ada (sebelum 2024), nilai induk dipakai apa adanya.

    Mengembalikan panel 34 provinsi (provinsi baru dibuang) dengan kolom pct_komposit.
    """
    d = df.copy()
    d["pop"] = d["jml_miskin"] / (d["pct"] / 100.0)
    keluar = []
    for induk, anggota in pemekaran.items():
        sub = d[d["provinsi"].isin(anggota)]
        agg = (sub.groupby("tahun")
                  .agg(jml=("jml_miskin", "sum"), pop=("pop", "sum"),
                       n=("provinsi", "nunique"))
                  .reset_index())
        agg["pct_komposit"] = 100.0 * agg["jml"] / agg["pop"]
        agg["provinsi"] = induk
        keluar.append(agg[["provinsi", "tahun", "pct_komposit", "n"]])
    komp = pd.concat(keluar, ignore_index=True)
    baru = set(itertools.chain.from_iterable(v[1:] for v in pemekaran.values()))
    d = d[~d["provinsi"].isin(baru)].copy()
    d["pct_komposit"] = d["pct"]
    kunci = d.set_index(["provinsi", "tahun"]).index
    for _, r in komp.iterrows():
        k = (r["provinsi"], r["tahun"])
        if k in kunci:
            d.loc[(d["provinsi"] == k[0]) & (d["tahun"] == k[1]), "pct_komposit"] = r["pct_komposit"]
    return d.drop(columns=["pop"])


# ---------------------------------------------------------------------------
# 3.4  MASE yang sesuai desain temporal
# ---------------------------------------------------------------------------

def mase_per_origin(pred: pd.DataFrame, panel: pd.DataFrame) -> pd.Series:
    """
    MASE berskala per origin (Hyndman dan Koehler, 2006).

    pred : kolom config, pid, t (indeks target, 0 = 2015), y, yhat
    panel: kolom pid, t, pct
    Skala origin o = rata-rata |y_s - y_{s-1}| untuk s = 1..o-1 pada seluruh provinsi
    (hanya data yang sudah tersedia saat prakiraan dibuat). Galat tiap baris dibagi skala
    origin-nya, lalu dirata-ratakan atas seluruh baris config tersebut.
    """
    skala = {}
    for o in sorted(pred["t"].unique()):
        h = panel[panel["t"] <= o - 1]
        skala[o] = np.mean([np.abs(np.diff(g.sort_values("t")["pct"].values)).mean()
                            for _, g in h.groupby("pid")])
    p = pred.copy()
    p["q"] = np.abs(p["y"] - p["yhat"]) / p["t"].map(skala)
    return p.groupby("config")["q"].mean().rename("MASE_per_origin")


def skor_relatif_naif(E: Dict[str, np.ndarray], naif: str = "baseline|naive") -> pd.Series:
    """Rasio MAE terhadap naive (RelMAE); <1 berarti lebih baik daripada naive."""
    base = E[naif].mean()
    return pd.Series({k: v.mean() / base for k, v in E.items()}, name="RelMAE_vs_naive")


# ---------------------------------------------------------------------------
# 3.7  Friedman lengkap dan bootstrap silang
# ---------------------------------------------------------------------------

def friedman_lengkap(M: np.ndarray) -> dict:
    """
    M: matriks N blok x k perlakuan. Mengembalikan chi2, df, p, W Kendall, N, k.
    scipy.stats.friedmanchisquare sudah memakai koreksi peringkat sama (ties).
    """
    N, k = M.shape
    chi2, p = stats.friedmanchisquare(*[M[:, j] for j in range(k)])
    return {"chi2": float(chi2), "df": k - 1, "p": float(p),
            "W_Kendall": float(chi2 / (N * (k - 1))), "N": N, "k": k,
            "ada_peringkat_sama": bool(np.any([len(np.unique(r)) < k for r in M]))}


def bootstrap_silang(D: np.ndarray, B: int = 10000, m_uji: int = 1,
                     alpha: float = 0.05, seed: int = 0) -> dict:
    """
    Bootstrap silang atas matriks selisih galat D[provinsi, origin].
    Provinsi dan origin diundi terpisah dengan pengembalian, sehingga ketergantungan
    antarprovinsi pada origin yang sama (guncangan nasional) ikut tercermin.
    m_uji > 1 menghasilkan selang yang disesuaikan Bonferroni (tingkat alpha/m_uji).
    Catatan: dengan 6 origin, selang ini lebar dan sengaja konservatif.
    """
    rng = np.random.default_rng(seed)
    n_p, n_o = D.shape
    rata = np.empty(B)
    for b in range(B):
        ip = rng.integers(0, n_p, n_p)
        io = rng.integers(0, n_o, n_o)
        rata[b] = D[np.ix_(ip, io)].mean()
    a = alpha / m_uji
    lo, hi = np.quantile(rata, [a / 2, 1 - a / 2])
    p_boot = min(1.0, 2 * min((rata <= 0).mean(), (rata >= 0).mean()))
    return {"delta": float(D.mean()), "lo": float(lo), "hi": float(hi),
            "p_boot": float(max(p_boot, 1.0 / B)), "tingkat": 1 - a}


# ---------------------------------------------------------------------------
# 3.1  Perbandingan langsung antarmekanisme dalam arsitektur yang sama (PP3)
# ---------------------------------------------------------------------------

def tost_berpasangan(d: np.ndarray, margin: float, alpha: float = 0.05) -> dict:
    """TOST berpasangan: H1 = |rata-rata selisih| < margin. p_tost = maks dua p satu arah."""
    t_lo = stats.ttest_1samp(d + margin, 0.0, alternative="greater")
    t_hi = stats.ttest_1samp(d - margin, 0.0, alternative="less")
    p = float(max(t_lo.pvalue, t_hi.pvalue))
    return {"p_tost": p, "setara": p < alpha, "margin": margin}


def bandingkan_mekanisme(E: Dict[str, np.ndarray], arsitektur: Sequence[str],
                         mekanisme: Sequence[str] = ("tpe", "gwo_levy", "random"),
                         margin: float = 0.02, B: int = 5000, seed: int = 0) -> pd.DataFrame:
    """
    E[config] = matriks galat absolut |y - yhat| berukuran [provinsi, origin],
    dengan kunci 'arsitektur|mekanisme'. Selisih = galat mekanisme A - galat mekanisme B
    (positif berarti B lebih baik). Keluarga uji = seluruh pasangan x arsitektur.
    Kolom keluaran: selisih, p Wilcoxon (Holm dalam keluarga), selang bootstrap silang yang
    disesuaikan, TOST kesetaraan pada margin, serta Friedman tiga mekanisme per arsitektur.
    """
    pasangan = list(itertools.combinations(mekanisme, 2))
    m_uji = len(pasangan) * len(arsitektur)
    baris = []
    for a in arsitektur:
        for (x, y) in pasangan:
            D = E[f"{a}|{x}"] - E[f"{a}|{y}"]
            dp = D.mean(axis=1)                       # per provinsi
            identik = bool(np.allclose(D, 0.0, atol=1e-12))
            try:
                p_w = float(stats.wilcoxon(dp).pvalue)
            except ValueError:                        # semua selisih nol (scipy lama)
                p_w = 1.0
            if not np.isfinite(p_w):                  # scipy >= 1.15 mengembalikan NaN
                p_w = 1.0
            bs = bootstrap_silang(D, B=B, m_uji=m_uji, seed=seed)
            tost = tost_berpasangan(dp, margin)
            if identik:                               # prediksi identik: kesetaraan trivial, bukan temuan
                tost = {"p_tost": float("nan"), "setara": False, "margin": margin}
            baris.append({"arsitektur": a, "A": x, "B": y, "selisih_A_minus_B": D.mean(),
                          "p_wilcoxon": p_w, "ik_lo": bs["lo"], "ik_hi": bs["hi"],
                          "p_tost": tost["p_tost"], "setara_pada_margin": tost["setara"],
                          "prediksi_identik": identik})
    df = pd.DataFrame(baris)
    df["p_holm"] = holm(df["p_wilcoxon"].values)
    fr = []
    for a in arsitektur:
        M = np.column_stack([E[f"{a}|{x}"].mean(axis=1) for x in mekanisme])
        r = friedman_lengkap(M)
        fr.append({"arsitektur": a, **{f"friedman_{k}": v for k, v in r.items()}})
    fr = pd.DataFrame(fr)
    fr["friedman_p_holm"] = holm(fr["friedman_p"].values)
    return df.merge(fr, on="arsitektur")


# ---------------------------------------------------------------------------
# 4.2 / 3.2  Pencatat kandidat dan benih optimizer independen
# ---------------------------------------------------------------------------

class LogObjektif:
    """
    Membungkus fungsi objektif make_objective(family) agar setiap pemanggilan tercatat:
    indeks, hyperparameter, nilai objektif, durasi, penanda gagal (nilai >= 1e6).
    Dipakai identik untuk TPE (params dict), GWO-Levy dan random (vektor u in [0,1]^d).
    """
    def __init__(self, obj, family: str, sample_vec):
        self.obj, self.family, self.sample_vec = obj, family, sample_vec
        self.catatan: List[dict] = []

    def __call__(self, u_or_params):
        params = u_or_params if isinstance(u_or_params, dict) else self.sample_vec(self.family, u_or_params)
        t0 = time.time()
        v = self.obj(u_or_params)
        self.catatan.append({"idx": len(self.catatan), "nilai": float(v),
                             "detik": time.time() - t0, "gagal": bool(v >= 1e6),
                             **{f"hp_{k}": val for k, val in params.items()}})
        return v

    def ke_dataframe(self) -> pd.DataFrame:
        d = pd.DataFrame(self.catatan)
        d["terbaik_sampai_sini"] = d["nilai"].cummin()
        return d


_KODE_MEKANISME = {"tpe": 1, "gwo_levy": 2, "random": 3}


def seed_optimizer(ulangan: int, mekanisme: str, independen: bool = True) -> int:
    """
    Benih pencarian untuk ulangan ke-r.
    independen=True : tiap mekanisme memperoleh aliran acak sendiri (disarankan; menghilangkan
                      kesamaan 10 titik awal GWO-Levy dan 10 undian pertama random search).
    independen=False: benih sama untuk semua mekanisme (common random numbers); hanya pakai
                      bila memang disengaja dan dinyatakan di metode.
    """
    if not independen:
        return int(ulangan)
    return int(np.random.SeedSequence([ulangan, _KODE_MEKANISME[mekanisme]]).generate_state(1)[0])


# ---------------------------------------------------------------------------
# 4.3  Prediksi per seed (format panjang)
# ---------------------------------------------------------------------------

def simpan_prediksi_per_seed(rows: List[tuple], path: str) -> pd.DataFrame:
    """
    rows: tuple (config, seed, provinsi, tahun, y, yhat). Gunakan seed = 'avg' untuk rata-rata
    tiga seed yang dipakai pada tabel. Menyimpan dan mengembalikan DataFrame.
    """
    d = pd.DataFrame(rows, columns=["config", "seed", "provinsi", "tahun", "y", "yhat"])
    d.to_csv(path, index=False)
    return d


def cek_avg_sama_dengan_rata_seed(d: pd.DataFrame, tol: float = 1e-9) -> bool:
    """Memeriksa bahwa baris seed='avg' sama dengan rata-rata seed numerik (jejak tabel hasil)."""
    s = d[d["seed"].astype(str) != "avg"].copy()
    rata = s.groupby(["config", "provinsi", "tahun"])["yhat"].mean()
    avg = d[d["seed"].astype(str) == "avg"].set_index(["config", "provinsi", "tahun"])["yhat"]
    return bool(np.allclose(rata.sort_index().values, avg.sort_index().values, atol=tol))


# ---------------------------------------------------------------------------
# Uji mandiri dengan data sintetis
# ---------------------------------------------------------------------------

def _uji_mandiri():
    rng = np.random.default_rng(1)

    # --- komposit Papua: pecahan penduduk harus kembali ke rasio gabungan ---
    d = pd.DataFrame([
        ("Papua", 2023, 26.0, 900.0), ("Papua Barat", 2023, 20.0, 150.0),
        ("Papua", 2024, 20.0, 200.0), ("Papua Selatan", 2024, 10.0, 30.0),
        ("Papua Tengah", 2024, 30.0, 300.0), ("Papua Pegunungan", 2024, 35.0, 350.0),
        ("Papua Barat", 2024, 21.0, 90.0), ("Papua Barat Daya", 2024, 18.0, 36.0),
    ], columns=["provinsi", "tahun", "pct", "jml_miskin"])
    k = komposit_papua(d)
    c = k[(k.provinsi == "Papua") & (k.tahun == 2024)]["pct_komposit"].iloc[0]
    pop = 200 / .20 + 30 / .10 + 300 / .30 + 350 / .35
    assert abs(c - 100 * (200 + 30 + 300 + 350) / pop) < 1e-9
    assert k[(k.provinsi == "Papua") & (k.tahun == 2023)]["pct_komposit"].iloc[0] == 26.0
    assert set(k.provinsi) == {"Papua", "Papua Barat"}

    # --- Holm: cocok dengan implementasi rujukan di pipeline ---
    p = np.array([0.0001, 0.0162, 0.5830, 0.0027])
    assert np.allclose(holm(p), [0.0004, 0.0324, 0.5830, 0.0081], atol=1e-4)

    # --- Friedman ---
    M = rng.normal(size=(34, 3)) + np.array([0, 0.5, 1.0])
    r = friedman_lengkap(M)
    assert r["df"] == 2 and 0 <= r["W_Kendall"] <= 1 and r["p"] < 0.05

    # --- bootstrap silang: selang memuat nol bila tak ada efek, tidak bila efek besar ---
    D0 = rng.normal(0, 0.05, size=(34, 6))
    assert bootstrap_silang(D0, B=2000)["lo"] < 0 < bootstrap_silang(D0, B=2000)["hi"]
    D1 = rng.normal(0.2, 0.05, size=(34, 6))
    assert bootstrap_silang(D1, B=2000)["lo"] > 0

    # --- perbandingan langsung: dua mekanisme identik harus 'setara' pada margin kecil ---
    base = rng.uniform(0.3, 0.6, size=(34, 6))
    E = {}
    for a in ["bilstm", "patchtst"]:
        E[f"{a}|tpe"] = base + rng.normal(0, 0.003, base.shape)
        E[f"{a}|random"] = base + rng.normal(0, 0.003, base.shape)
        E[f"{a}|gwo_levy"] = base + 0.10 + rng.normal(0, 0.003, base.shape)
    out = bandingkan_mekanisme(E, ["bilstm", "patchtst"], margin=0.02, B=1000)
    tr = out[(out.A == "tpe") & (out.B == "random")]
    assert tr["setara_pada_margin"].all()
    gw = out[(out.A == "tpe") & (out.B == "gwo_levy")]
    assert (gw["p_holm"] < 0.05).all() and not gw["setara_pada_margin"].any()

    # --- MASE per origin: skala tidak boleh memakai data setelah origin-1 ---
    pan = pd.DataFrame([(p_, t, 10 + 0.1 * t * (1 + p_ % 3) + (5 if t >= 8 else 0))
                        for p_ in range(4) for t in range(11)], columns=["pid", "t", "pct"])
    pr = pd.DataFrame([("m", p_, 5, 1.0, 1.2) for p_ in range(4)] +
                      [("m", p_, 9, 1.0, 1.2) for p_ in range(4)],
                      columns=["config", "pid", "t", "y", "yhat"])
    m1 = mase_per_origin(pr, pan)["m"]
    pan2 = pan.copy()
    pan2.loc[pan2.t >= 9, "pct"] += 100        # perubahan data masa depan
    pr5 = pr[pr.t == 5]
    assert abs(mase_per_origin(pr5, pan)["m"] - mase_per_origin(pr5, pan2)["m"]) < 1e-12
    assert m1 > 0

    # --- pencatat kandidat ---
    from_vec = lambda fam, u: {"x%d" % i: float(v) for i, v in enumerate(u)}
    lg = LogObjektif(lambda u: float(np.sum(np.asarray(u) ** 2)), "toy", from_vec)
    for _ in range(5):
        lg(rng.random(3))
    df = lg.ke_dataframe()
    assert len(df) == 5 and df["terbaik_sampai_sini"].is_monotonic_decreasing

    # --- benih independen ---
    assert seed_optimizer(0, "gwo_levy") != seed_optimizer(0, "random")
    assert seed_optimizer(0, "gwo_levy", independen=False) == seed_optimizer(0, "random", independen=False)

    # --- jejak rata-rata seed ---
    rows = []
    for s in [0, 1, 2]:
        rows.append(("c", s, "A", 2020, 1.0, 1.0 + s))
    rows.append(("c", "avg", "A", 2020, 1.0, 2.0))
    assert cek_avg_sama_dengan_rata_seed(pd.DataFrame(rows, columns=["config", "seed", "provinsi", "tahun", "y", "yhat"]))
    E2 = {f"a|{m}": base.copy() for m in ["tpe", "gwo_levy", "random"]}
    o2 = bandingkan_mekanisme(E2, ["a"], margin=0.02, B=500)
    assert o2["prediksi_identik"].all() and o2["p_tost"].isna().all() and (o2["p_wilcoxon"] == 1.0).all()
    print("analisis_tambahan: seluruh uji mandiri LULUS")


if __name__ == "__main__":
    _uji_mandiri()
