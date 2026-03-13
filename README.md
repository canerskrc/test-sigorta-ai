# Sprint Report Generator

Agile sprint süreçleri için JSON verisinden otomatik olarak yapılandırılmış e-posta raporu üreten Python aracı.

---

## Özellikler

- Sprint özeti: planlanan/tamamlanan velocity karşılaştırması
- Görev durumu dökümü: tamamlanan, devam eden, engellenmiş, başlanmamış
- Hata (bug) durumu: çözülen ve açık hatalar, önem seviyesiyle birlikte
- Kalite metrikleri: kod kapsama oranı, deploy sayısı, ekip memnuniyet skoru
- Sonraki sprint hedefleri
- Çıktı: düz metin e-posta taslağı (`email_draft.txt`)

---

## Kurulum

Python 3.8 veya üzeri yeterlidir. Harici bağımlılık yoktur.

```bash
git clone https://github.com/canerskrc/test-sigorta-ai.git
cd test-sigorta-ai
```

---

## Kullanım

```bash
python generate_report.py
```

Betik, aynı dizindeki `sprint_data.json` dosyasını okur ve `email_draft.txt` dosyasını oluşturur.

---

## Veri Formatı

`sprint_data.json` aşağıdaki alanları içermelidir:

| Alan | Açıklama |
|---|---|
| `company` | Şirket adı |
| `sprint` | Sprint meta bilgileri (id, isim, tarihler, velocity) |
| `tasks` | Görev listesi (status: `done`, `in_progress`, `blocked`, `not_started`) |
| `bugs` | Hata listesi (status: `fixed`, `open`; severity: `critical`, `high`, `medium`, `low`) |
| `metrics` | Kalite metrikleri (kapsama, deploy, memnuniyet) |
| `next_sprint_goals` | Sonraki sprint hedefleri (string dizisi) |

---

## Örnek Çıktı

```
Konu: Q1 Dijital Dönüşüm Sprint 4 - Haftalık Durum Raporu
Tarih: 14.03.2026
Ekip: Dijital Ürünler Ekibi

───────────────────────────────────────────────────────
SPRINT ÖZETİ
───────────────────────────────────────────────────────
  Planlanan Velocity  : 48 puan
  Tamamlanan Velocity : 41 puan  (%85)
  Görev Tamamlanma    : 7/10 görev  (%70)
...
```

---

## Proje Yapısı

```
test-sigorta-ai/
├── generate_report.py   # Rapor oluşturma betiği
├── sprint_data.json     # Sprint veri girişi
└── email_draft.txt      # Oluşturulan rapor çıktısı
```

---

## Lisans

MIT License — Serbestçe kullanabilir, değiştirebilir ve dağıtabilirsiniz.
