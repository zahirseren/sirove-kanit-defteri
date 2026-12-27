import unittest

from kanit import KanitDefteri, risk_siniflandir


class TestKanit(unittest.TestCase):
    def test_kayit_ve_zincir(self):
        d = KanitDefteri()
        d.kaydet("a", "eylem1")
        d.kaydet("a", "eylem2")
        self.assertEqual(d.kayitlar[1]["onceki_hash"], d.kayitlar[0]["hash"])
        self.assertTrue(d.dogrula()[0])

    def test_kurcalama_yakalanir(self):
        d = KanitDefteri()
        d.kaydet("a", "eylem1")
        d.kayitlar[0]["eylem"] = "degistirildi"
        self.assertFalse(d.dogrula()[0])

    def test_imza(self):
        d = KanitDefteri(anahtar=b"gizli")
        d.kaydet("a", "eylem")
        self.assertIn("imza", d.kayitlar[0])
        self.assertTrue(d.dogrula()[0])

    def test_yanlis_anahtar(self):
        d = KanitDefteri(anahtar=b"gizli")
        d.kaydet("a", "eylem")
        d2 = KanitDefteri.ice_aktar(d.disa_aktar(), anahtar=b"baska")
        self.assertFalse(d2.dogrula()[0])

    def test_yuksek_risk_onay_ister(self):
        d = KanitDefteri()
        with self.assertRaises(ValueError):
            d.kaydet("a", "ise alim", "yuksek")

    def test_yuksek_risk_onayli(self):
        d = KanitDefteri()
        k = d.kaydet("a", "ise alim", "yuksek", insan_onayi="Zahir Seren")
        self.assertEqual(k["insan_onayi"], "Zahir Seren")

    def test_yasak_reddedilir(self):
        d = KanitDefteri()
        with self.assertRaises(ValueError):
            d.kaydet("a", "sosyal puanlama", "yasak")

    def test_gecersiz_sinif(self):
        d = KanitDefteri()
        with self.assertRaises(ValueError):
            d.kaydet("a", "x", "bilinmeyen")

    def test_siniflandirici(self):
        self.assertEqual(risk_siniflandir("ise alim CV tarama"), "yuksek")
        self.assertEqual(risk_siniflandir("musteri chatbot"), "sinirli")
        self.assertEqual(risk_siniflandir("sosyal puanlama sistemi"), "yasak")
        self.assertEqual(risk_siniflandir("ihale arama"), "minimal")

    def test_rapor(self):
        d = KanitDefteri()
        d.kaydet("a", "x")
        d.kaydet("a", "y", "yuksek", insan_onayi="Zahir Seren")
        r = d.rapor()
        self.assertEqual(r["kayit_sayisi"], 2)
        self.assertEqual(r["insan_onayli"], 1)
        self.assertTrue(r["zincir_gecerli"])

    def test_disa_ice_aktar(self):
        d = KanitDefteri()
        d.kaydet("a", "x")
        d2 = KanitDefteri.ice_aktar(d.disa_aktar())
        self.assertTrue(d2.dogrula()[0])
        self.assertEqual(len(d2.kayitlar), 1)

    def test_sahip_zahir_seren(self):
        d = KanitDefteri()
        k = d.kaydet("a", "x")
        self.assertEqual(k["sahip"], "Zahir Seren")


if __name__ == "__main__":
    unittest.main()
