"""SIROVE Kanit Defteri — AI karar/eylem kanit kaydi SDK (MVP).

Her AI karari/eylemi: imzali (hash zinciri), zaman damgali, risk sinifi
ve insan onayi kaydiyla saklanir. Dogrulama zinciri yeniden hesaplar.
Para Zahir Seren adina; tahsilat 0 EUR, garanti yok.
"""
import hashlib
import hmac
import json
import time

RISK_SINIFLARI = ("minimal", "sinirli", "yuksek", "yasak")

# AI Act risk siniflandirici: anahtar kelime -> sinif (ucretsiz CLI icin)
_YASAK = ("sosyal puanlama", "social scoring", "bilincalti manipülasyon",
          "subliminal", "gercek zamanli biyometrik")
_YUKSEK = ("ise alim", "hiring", "kredi", "credit scoring", "egitim erisimi",
           "biyometrik", "biometric", "kritik altyapi", "saglik tanisi",
           "medical diagnosis", "kolluk", "law enforcement")
_SINIRLI = ("chatbot", "sohbet botu", "deepfake", "duygu tanima",
            "emotion recognition", "icerik uretimi", "content generation")


def risk_siniflandir(aciklama):
    """Aciklamaya gore AI Act risk sinifi tahmini (yasal tavsiye degil)."""
    metin = aciklama.lower()
    if any(k in metin for k in _YASAK):
        return "yasak"
    if any(k in metin for k in _YUKSEK):
        return "yuksek"
    if any(k in metin for k in _SINIRLI):
        return "sinirli"
    return "minimal"


def _hash(kayit):
    govde = json.dumps(kayit, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(govde.encode("utf-8")).hexdigest()


class KanitDefteri:
    """Hash zincirli, imzali AI karar defteri."""

    def __init__(self, sahip="Zahir Seren", anahtar=None):
        self.sahip = sahip
        self.anahtar = anahtar  # HMAC anahtari (bytes) veya None
        self.kayitlar = []

    def kaydet(self, ajan, eylem, risk_sinifi="minimal",
               insan_onayi=None, zaman=None):
        if risk_sinifi not in RISK_SINIFLARI:
            raise ValueError(f"gecersiz risk sinifi: {risk_sinifi}")
        if risk_sinifi == "yasak":
            raise ValueError("yasak sinif kaydedilemez, eylem durdurulmali")
        if risk_sinifi == "yuksek" and not insan_onayi:
            raise ValueError("yuksek risk insan onayi gerektirir")
        onceki = self.kayitlar[-1]["hash"] if self.kayitlar else "0" * 64
        kayit = {
            "sira": len(self.kayitlar),
            "sahip": self.sahip,
            "ajan": ajan,
            "eylem": eylem,
            "risk_sinifi": risk_sinifi,
            "insan_onayi": insan_onayi,
            "zaman": zaman if zaman is not None else time.time(),
            "onceki_hash": onceki,
        }
        kayit["hash"] = _hash(kayit)
        if self.anahtar:
            kayit["imza"] = hmac.new(
                self.anahtar, kayit["hash"].encode(), hashlib.sha256
            ).hexdigest()
        self.kayitlar.append(kayit)
        return kayit

    def dogrula(self):
        """Zinciri ve imzalari dogrula; (gecerli_mi, hata) dondur."""
        onceki = "0" * 64
        for i, k in enumerate(self.kayitlar):
            if k["sira"] != i:
                return False, f"sira bozuk: {i}"
            if k["onceki_hash"] != onceki:
                return False, f"zincir kopuk: {i}"
            govde = {a: b for a, b in k.items() if a not in ("hash", "imza")}
            if _hash(govde) != k["hash"]:
                return False, f"hash uyusmuyor: {i}"
            if self.anahtar:
                beklenen = hmac.new(
                    self.anahtar, k["hash"].encode(), hashlib.sha256
                ).hexdigest()
                if not hmac.compare_digest(beklenen, k.get("imza", "")):
                    return False, f"imza gecersiz: {i}"
            onceki = k["hash"]
        return True, None

    def rapor(self):
        sayim = {s: 0 for s in RISK_SINIFLARI}
        onayli = 0
        for k in self.kayitlar:
            sayim[k["risk_sinifi"]] += 1
            if k["insan_onayi"]:
                onayli += 1
        gecerli, hata = self.dogrula()
        return {
            "sahip": self.sahip,
            "kayit_sayisi": len(self.kayitlar),
            "risk_dagilimi": sayim,
            "insan_onayli": onayli,
            "zincir_gecerli": gecerli,
            "hata": hata,
        }

    def disa_aktar(self):
        return json.dumps(self.kayitlar, ensure_ascii=False, indent=2)

    @classmethod
    def ice_aktar(cls, metin, sahip="Zahir Seren", anahtar=None):
        d = cls(sahip=sahip, anahtar=anahtar)
        d.kayitlar = json.loads(metin)
        return d
