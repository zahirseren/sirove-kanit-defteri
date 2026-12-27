"""Senaryo 1: Musteri chatbotu (sinirli risk) — her cevap kayda gecer.

Calistir: python3 01_chatbot_sinirli_risk.py
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", ".."))
from kanit import KanitDefteri, risk_siniflandir  # noqa: E402

def main():
    defter = KanitDefteri(sahip="Ornek Sirket", anahtar=b"ornek-anahtar-degistir")
    sorular = [
        "Kargo durumum nedir?",
        "Iade suresi kac gun?",
        "Fiyat teklifi alabilir miyim?",
    ]
    for i, soru in enumerate(sorular, 1):
        sinif = risk_siniflandir("chatbot musteri cevabi")
        kayit = defter.kaydet(f"chatbot-v1", f"cevap #{i}: {soru}", sinif)
        print(f"#{kayit['sira']} [{kayit['risk_sinifi']}] {soru} "
              f"hash={kayit['hash'][:12]}...")
    print(defter.rapor())
    gecerli, hata = defter.dogrula()
    assert gecerli, hata
    print("Zincir gecerli: evet")

if __name__ == "__main__":
    main()
