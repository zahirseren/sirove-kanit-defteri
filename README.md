# SIROVE Kanıt Defteri — AI Act Evidence Ledger

Sahip / Owner: **Zahir Seren**. Tahsilat 0€, garanti yok / Revenue €0, no guarantee.

## Türkçe
AB'de AI kullanan şirketler için her AI kararını/eylemini imzalayıp
zaman damgasıyla saklayan, risk sınıfı ve insan onayı kanıtı üreten
self-servis kanıt defteri SDK'sı. Ajan güven kaydı da aynı defterde:
ajan kimliği, eylem, risk, onay, hash zinciri.

- `kanit.py` — SDK: `kaydet`, `dogrula`, `rapor`, dışa/içe aktar,
  HMAC imza, yüksek riskte insan onayı zorunlu, yasak sınıf reddedilir.
- `cli.py` — ücretsiz risk sınıflandırıcı + demo.
- `test_kanit.py` — 12 test, hepsi geçti.

Milyon matematiği (varsayım): 500€/şirket/ay × 2.000 şirket = 1M€/ay brüt.
Kill: 90 günde 50 ödeyen şirket + 5.000€ MRR yoksa ölçekleme durur.

## English
Self-service AI Act evidence ledger SDK for EU companies: every AI
decision/action is signed (hash chain + optional HMAC), timestamped,
risk-classified, with human-approval records. Agent trust log included.

```python
from kanit import KanitDefteri
d = KanitDefteri(anahtar=b"secret")
d.kaydet("agent-1", "tender search", "minimal")
d.kaydet("agent-2", "CV screening", "yuksek", insan_onayi="Zahir Seren")
print(d.rapor())
```

Free risk classifier: `python3 cli.py siniflandir "hiring CV screening"`
(estimate only, not legal advice).
