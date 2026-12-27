"""Senaryo 2: Ise alim on eleme (yuksek risk) — insan onayi zorunlu.

Onaysiz kayit SDK tarafindan reddedilir; onayli kayit imzali saklanir.
Calistir: python3 02_ise_alim_yuksek_risk.py
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", ".."))
from kanit import KanitDefteri, risk_siniflandir  # noqa: E402

def main():
    defter = KanitDefteri(sahip="Ornek Sirket", anahtar=b"ornek-anahtar-degistir")
    sinif = risk_siniflandir("hiring CV screening")
    print(f"Siniflandirici tahmini: {sinif} (yasal tavsiye degil)")

    # 1) Onaysiz deneme -> reddedilir
    try:
        defter.kaydet("cv-modeli", "aday on eleme onerisi", "yuksek")
        print("HATA: onaysiz kayit kabul edildi")
    except ValueError as e:
        print(f"Onaysiz kayit reddedildi: {e}")

    # 2) Yasak sinif -> reddedilir
    try:
        defter.kaydet("cv-modeli", "social scoring", "yasak",
                      insan_onayi="IK Muduru")
        print("HATA: yasak kayit kabul edildi")
    except ValueError as e:
        print(f"Yasak sinif reddedildi: {e}")

    # 3) Insan onayli kayit -> kabul
    kayit = defter.kaydet("cv-modeli", "aday on eleme onerisi (taslak)",
                          "yuksek", insan_onayi="IK Muduru (ornek)")
    print(f"Onayli kayit: sira={kayit['sira']} onay={kayit['insan_onayi']}")
    print(defter.rapor())

if __name__ == "__main__":
    main()
