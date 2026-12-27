"""Ucretsiz AI Act risk siniflandirici + kanit defteri CLI.

Kullanim:
  python3 cli.py siniflandir "ise alim icin CV tarama"
  python3 cli.py demo
"""
import sys

from kanit import KanitDefteri, risk_siniflandir


def main(argv):
    if len(argv) >= 3 and argv[1] == "siniflandir":
        aciklama = " ".join(argv[2:])
        sinif = risk_siniflandir(aciklama)
        print(f"Risk sinifi: {sinif}")
        print("Not: tahmin, yasal tavsiye degil.")
        return 0
    if len(argv) >= 2 and argv[1] == "demo":
        d = KanitDefteri(anahtar=b"demo-anahtar")
        d.kaydet("ajan-1", "ihale duyurusu arama", "minimal")
        d.kaydet("ajan-2", "musteri chatbot cevabi", "sinirli")
        d.kaydet("ajan-3", "CV on eleme onerisi", "yuksek",
                 insan_onayi="Zahir Seren")
        r = d.rapor()
        print(f"Sahip: {r['sahip']}")
        print(f"Kayit: {r['kayit_sayisi']}  Insan onayli: {r['insan_onayli']}")
        print(f"Risk: {r['risk_dagilimi']}")
        print(f"Zincir gecerli: {r['zincir_gecerli']}")
        return 0
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
