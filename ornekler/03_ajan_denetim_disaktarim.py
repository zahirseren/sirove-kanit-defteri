"""Senaryo 3: Ajan eylem denetimi + disa aktarim + kurcalama tespiti.

Defter JSON'a aktarilir, geri yuklenir, bir kayit degistirilirse
dogrulama zincir kopuklugunu yakalar.
Calistir: python3 03_ajan_denetim_disaktarim.py
"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", ".."))
from kanit import KanitDefteri  # noqa: E402

def main():
    anahtar = b"ornek-anahtar-degistir"
    defter = KanitDefteri(sahip="Ornek Sirket", anahtar=anahtar)
    defter.kaydet("ajan-ihale", "BOAMP duyurusu arama", "minimal")
    defter.kaydet("ajan-ihale", "uygun duyuru listesi uretildi", "minimal")
    defter.kaydet("ajan-rapor", "yonetici ozeti taslagi", "sinirli")

    metin = defter.disa_aktar()
    geri = KanitDefteri.ice_aktar(metin, sahip="Ornek Sirket", anahtar=anahtar)
    print("Geri yuklenen:", geri.rapor())

    # Kurcalama: ikinci kaydin eylemini degistir
    kayitlar = json.loads(metin)
    kayitlar[1]["eylem"] = "degistirilmis eylem"
    kurcalanmis = KanitDefteri.ice_aktar(
        json.dumps(kayitlar), sahip="Ornek Sirket", anahtar=anahtar)
    gecerli, hata = kurcalanmis.dogrula()
    print(f"Kurcalama sonrasi gecerli mi: {gecerli} (hata: {hata})")
    assert not gecerli
    print("Kurcalama tespit edildi: evet")

if __name__ == "__main__":
    main()
