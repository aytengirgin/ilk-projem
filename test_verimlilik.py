import pandas as pd
import numpy as np
import pytest


# Çalışma modelini belirleyen fonksiyon
def calisma_modeli(gun):
    if pd.isna(gun):
        return np.nan
    if gun == 0:
        return "Ofisten"
    elif 1 <= gun <= 4:
        return "Hibrit"
    elif gun == 5:
        return "Uzaktan"
    return "Tanımsız"


# Çalışma modellerine göre ortalama verimlilik hesaplama
def verimlilik_hesapla(veri):
    gerekli = ["WFH_Days_Per_Week", "Productivity_Score"]

    if not all(sutun in veri.columns for sutun in gerekli):
        raise KeyError("Gerekli sütunlar veri setinde bulunamadı.")

    sonuc = veri.copy()
    sonuc["Calisma_Modeli"] = sonuc["WFH_Days_Per_Week"].apply(calisma_modeli)
    sonuc["Productivity_Score"] = pd.to_numeric(
        sonuc["Productivity_Score"], errors="coerce"
    )

    sonuc = sonuc[sonuc["Calisma_Modeli"].isin(
        ["Ofisten", "Hibrit", "Uzaktan"]
    )]

    return sonuc.groupby("Calisma_Modeli")["Productivity_Score"].mean()


# TEST 1: Sıfır gün ofisten çalışma olarak sınıflandırılmalı
def test_ofisten_calisma():
    assert calisma_modeli(0) == "Ofisten"


# TEST 2: Bir ile dört gün arası hibrit olmalı
def test_hibrit_calisma():
    assert calisma_modeli(3) == "Hibrit"


# TEST 3: Beş gün uzaktan çalışma olmalı
def test_uzaktan_calisma():
    assert calisma_modeli(5) == "Uzaktan"


# TEST 4: Eksik gün değeri eksik kalmalı
def test_eksik_deger():
    assert pd.isna(calisma_modeli(np.nan))


# TEST 5: Geçersiz gün değeri tanımsız olmalı
def test_gecersiz_deger():
    assert calisma_modeli(7) == "Tanımsız"


# TEST 6: Verimlilik ortalamaları doğru hesaplanmalı
def test_verimlilik_hesaplama():
    ornek_veri = pd.DataFrame({
        "WFH_Days_Per_Week": [0, 2, 5],
        "Productivity_Score": [60, 80, 100]
    })

    sonuc = verimlilik_hesapla(ornek_veri)

    assert sonuc["Ofisten"] == 60
    assert sonuc["Hibrit"] == 80
    assert sonuc["Uzaktan"] == 100
