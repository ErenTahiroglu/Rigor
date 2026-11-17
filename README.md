# Rigor

**AI'a yaptırdığın matematikten emin olmak için bir doğrulama motoru.**
Python kütüphanesi, komut satırı aracı ve MCP sunucusu (Claude Code ve diğer kodlama ajanları için).

> **Durum:** Tasarım aşaması; henüz kod yok. Bu README planlanan v1'i anlatır. Ayrıntılar
> [mimari belgesinde](docs/design/2026-11-11-rigor-mimari.md), sıra [faz planında](docs/plans/2026-11-11-rigor-faz-plani.md).
> Sıradaki iş F0: v1 kabul envanteri ve uygulama sözleşmesi belgesi.

---

## Neden?

Bir LLM'e matematik yaptırdığında iki tür hata olur:

| | Hata | Örnek | Rigor'un cevabı |
| --- | --- | --- | --- |
| **Tip-1** | Hesap hatası | `17 × 23`'ü yanlış çarpmak | Hesabı LLM yapmaz; kesin aritmetik ve matematik motorları yapar (SymPy, Z3, Arb) |
| **Tip-2** | Formülasyon hatası | "En fazla" yerine `>=` yazmak, birimi karıştırmak, eksik bir değeri uydurmak | Kaynak kaydı, eksik değerde durma; v1'den sonra bağımsız modellerin çapraz formülasyonu ve insan onayı |

Tip-2 daha tehlikelidir: çözücü **yanlış sorunun kusursuz cevabını** verir. Bu hatayı matematiksel olarak sıfırlayan
bir yöntem yok. Rigor bu yüzden "her zaman doğru" demez; **neyi, ne kadar güçlü doğruladığını** söyler.

## Vaat (v1)

> Rigor'un döndürdüğü her sonuç, yanında yazan matematiksel iddiaya göre doğrulanmıştır ve doğrulamanın gücü
> etiketle yazar. Formülü kimin yazdığı ve kimin onayladığı sonuçla birlikte gösterilir. Rigor doğrulayamadığı
> sonucu vermez ve nedenini söyler. Etiketsiz bir sayı asla dönmez.

| Etiket | Anlamı |
| --- | --- |
| **MATEMATİKSEL SERTİFİKA DOĞRULANDI** (`CERTIFIED`) | Gösterilen iddianın istenen bütün özellikleri (geçerlilik, gerekiyorsa tamlık ya da teklik) çözücüden bağımsız, küçük bir denetleyicide kesin aritmetikle doğrulandı. |
| **ÇAPRAZ DOĞRULANDI** (`CROSS_VALIDATED`) | Sertifika yok; farklı motor ve farklı derleyici kullanan iki bağımsız yol aynı sonucu verdi ve sınır testleri geçti (ör. diferansiyel denklem simülasyonu). |
| **REDDEDİLDİ** (`REFUSED`) | Eksik değer, birim hatası, çelişki, motorlar uyuşmadı ya da yeterli kanıt yok. Ne gerektiği söylenir. |

**KANITLANDI** (`PROVEN`) etiketi v1'de yoktur. Bağımsız modellerden oluşan ölçülmüş bir heyet ve doğrudan insan
onayı gerektirir; v1'den sonra gelir.

**Sınırlar** (her raporda da yazar):

- Etiket, gösterilen denklemin doğru çözüldüğünü söyler; denklemin senin kastettiğin problem olduğunu söylemez.
- Aynı bilgisayarda, aynı kullanıcı hesabında kabuk erişimi olan bir ajan Rigor'un dosyalarını ve çıktılarını
  değiştirebilir. Rigor bu ajana karşı garanti vermez.
- v1 hiçbir ağ çağrısı yapmaz, hiçbir dil modelini çağırmaz, hiçbir şey harcamaz.
- Desteklenen platformlar: macOS ve Linux. Python 3.12, 3.14, 3.15.

Eksik bir değer varsa Rigor **tahmin etmez, ister**. Her sonuçla dört alanlı bir özet kutusu (sonuç, doğrulanan
iddia, kaynak, doğrulanmayan) ve yeniden denetlenebilir bir **kanıt raporu** gelir.

## Nasıl çalışır? (v1)

```text
 Girdi: kurucu API · katı ifade metni · .eng / xlsx / CSV dosyaları
   │
   ├─ 1. Ön süzgeç ve katı ayrıştırıcı   kod çalıştırmaz; uzunluk, derinlik, basamak sınırları
   ├─ 2. Tipli IR                         her değerde birim ve kaynak (kullanıcı, ajan, dosya)
   ├─ 3. Statik kapılar                   birim · eksik/fazla tanım · tanımlılık      → eksikse DUR ve İSTE
   ├─ 4. Çözüm                            SymPy · Z3 · Arb · ODE; kaynak sınırlı alt süreçte
   ├─ 5. Sertifika                        bağımsız denetleyici (yalnızca kesin aritmetik)
   ├─ 6. Etiket                           tek karar tablosu; şüphede REDDEDİLDİ
   └─ 7. Rapor                            sonuç + etiket + özet kutusu + kanıt
```

v1'den sonra gelenler: doğal dilden denklem çıkarma, Doğru / Yanlış / Bilmiyorum onayı, bağımsız modellerle Red Team,
`KANITLANDI`, belge okuma, optimizasyon, Lean 4, Windows. Sırası faz planında.

## Ne için?

Rigor'un çekirdeği hiçbir alanı bilmez; alan bilgisi ayrı modüllerde durur. v1 iki alanla gelir:

- **Roket:** TEKNOFEST Roket Yarışması (A2 Orta İrtifa) hesapları R1–R10: birim dönüşümleri, kütle bütçesi,
  statik marjin, motor itkisi, rampadan çıkış hızı, tepe irtifası, paraşüt iniş hızları, ayırma sistemi, eksen
  dönüşümleri, haberleşme paketi. Sonuçlar **OpenRocket** simülasyon çıktısıyla karşılaştırılabilir.
- **Finans:** Bir kripto alım-satım botunun ve [Sentinax](https://github.com/ErenTahiroglu/Sentinax) yatırım karar
  destek platformunun matematiği. Formüller literatürdeki tanımlarla karşılaştırılır (B1); üretilen sayılar
  bağımsız olarak yeniden hesaplanır (B2). Kod denetlenmez; yalnızca matematik kontrol edilir.

Başka alanlar (termodinamik, akışkanlar mekaniği …) ve alan uyarlama araçları v1'den sonra gelir.

### Örnek: şartnamede bulunan bir hata

Tasarım aşamasında Rigor'un yöntemiyle (SymPy ile sembolik denklik + karşı örnek) TEKNOFEST 2026 şartnamesi
**Ek-1'deki kuaterniyon çarpım formülünün yanlış** olduğu gösterildi. Ek-1, vektör kısmını
`s_a·v_a + s_b·v_b + v_a × v_b` olarak veriyor; doğrusu `s_a·v_b + s_b·v_a + v_a × v_b`.
Karşı örnek: `a = (1, 0, 0, 0)`, `b = (0, 1, 0, 0)` için Ek-1 `(0, 0, 0)` verir, doğru sonuç `(1, 0, 0)`'dır.
Kanıt betiği: [`docs/research/evidence/ek1_kuaterniyon_dcm_kontrol.py`](docs/research/evidence/ek1_kuaterniyon_dcm_kontrol.py).

## Kullanım (planlanan v1)

Adlar ve imzalar uygulama sözleşmesi belgesinde (F0) kesinleşir.

```python
import rigor

x = rigor.unknown("x")
result = rigor.solve(x**2 - 5*x + 6 == 0, domain="R")   # çözüm kümesi, alanıyla
print(result.label, result.value)                        # etiket ve çözüm kümesi; etiketi denetleyicinin
                                                         # yeteneği belirler (F0 envanteri)
result.report.write("rapor.md")
```

Komut satırı: `rigor doctor | solve | audit | reconcile | report | verify`.

MCP araçları: `rigor_solve`, `rigor_audit_formula`, `rigor_reconcile`, `rigor_report`. MCP üzerinden gelen her ifade
ve değer "ajan aktardı" diye kaydedilir.

## Yapım sırası

Takvim yoktur; sıra bağımlılıktan gelir. Kalite kapıları yalnızca dört kritik geçiştedir.

| Faz | Kapsam |
| --- | --- |
| F0 | Hazırlık: v1 kabul envanteri, uygulama sözleşmesi, geliştirme ortamı, test altyapısı |
| F1 | Çekirdek güven tabanı: IR, ayrıştırıcı, kapılar, motorlar, bağımsız denetleyici, karar tablosu, rapor |
| F2 | Arayüzler: SDK, CLI, MCP |
| F3 | Roket (R1–R10) |
| F4 | Finans (B1, B2) |
| F5 | Sağlamlaştırma ve `v1.0.0` (gerçek takım verileriyle kabulden sonra) |
| F6–F14 | Doğal dil ve onay, Red Team, yeterlik ve `KANITLANDI`, belge okuma, şablonlar ve hakem, optimizasyon, Lean 4, alan uyarlama, platform ve erişim |

## Geliştirme araçları

Zorunlu araçlar yereldir ve ağ istemez: `uv`, `pytest`, `hypothesis`, `ruff`, `import-linter`, `mypy`, `mutmut`,
`gitleaks`. Depo hiçbir eklentiyi, kancayı ya da MCP sunucusunu proje ayarıyla otomatik açmaz. İsteğe bağlı araçların
listesi ve gerekçesi mimari belgenin §5'inde.

## Dallar

| Dal | Ne için |
| --- | --- |
| `main` | Kararlı son sürüm. Yalnızca `development`'tan gelen pull request'lerle güncellenir; her birleştirme bir sürüm etiketi (`vX.Y.Z`) alır. |
| `development` | Geliştirme. Yeni işler buraya gelir. |

## Belgeler

Belgeler amaçlarına göre ayrı klasörlerde durur:

| Klasör | Ne var |
| --- | --- |
| `docs/design/` | Tasarım belgeleri (mimari, bağlayıcı kararlar, hedefler, anti-hedefler) |
| `docs/plans/` | Yol haritası ve faz planları |
| `docs/decisions/` | Karar kaydı: sahip kararları, öneriler, açık noktalar, Red Team bulguları |
| `docs/research/` | Araştırma notları, kanıt betikleri (`evidence/`) ve dış araçla üretilmiş raporlar (`external-reports/`) |
| `docs/history/` | Geçmiş belgeler (ilk devir) |

| Belge | İçerik |
| --- | --- |
| [Mimari ve v1 sınırları](docs/design/2026-11-11-rigor-mimari.md) | Güncel mimari, etiketler, araç zinciri, Red Team kararları, v1 sınırları |
| [Faz planı](docs/plans/2026-11-11-rigor-faz-plani.md) | Takvimsiz fazlar (F0–F14), kalite kapıları, kabul ölçütleri |
| [Karar kaydı](docs/decisions/2026-11-10-karar-kaydi.md) | Bütün sahip kararları (S-1 … S-36), Red Team bulguları, öneriler, açık noktalar |
| [Araştırma notları](docs/research/2026-11-07-arastirma-notlari.md) | Kaynaklı bulgular, araç durumu, sürümler, Red Team incelemeleri |
| [Araç uygunluk raporu](docs/research/2026-11-11-atm-arac-uygunluk-raporu.md) | AI-Toolchain-Manager kataloğundaki 23 aracın Rigor'a uygunluğu |
| [Kanıt betikleri](docs/research/evidence/) | Kuaterniyon formülü hatası; ayrıştırıcı ön süzgecinin çökme sınamaları |
| [Dış araştırma raporları](docs/research/external-reports/) | Dış araçla üretilmiş raporlar ve hesap ekleri. Doğrulanmış sonuç değildir; denetimi karar kaydındadır |
| [Tasarım belgesi (eski)](docs/design/2026-11-07-rigor-design.md) | İlk tasarım; yerini mimari belgesi aldı, atıf yapılan bölümleri geçerli |
| [Yol haritası (eski)](docs/plans/2026-11-07-rigor-yol-haritasi.md) | Yerini faz planı aldı |
| [Faz 1 planı (eskidi)](docs/plans/2026-11-07-faz-1-cekirdek.md) | F0'da yeniden yazılacak; bu haliyle kod yazılmaz |
| [İlk devir](docs/history/2026-11-07-ilk-devir.md) | Projenin başlangıç devri (Handoff) |

## Lisans

[PolyForm Noncommercial 1.0.0](LICENSE). Kişisel kullanım, araştırma, eğitim, öğrenci takımları ve kâr amacı
gütmeyen kuruluşlar serbestçe kullanabilir, değiştirebilir ve dağıtabilir. **Ticari kullanım bu lisansla izinli
değildir**; ticari lisans için sahibiyle iletişime geçin.

Lisans notu: `python-flint` bağımlılığı LGPL-3.0-or-later lisanslı FLINT kütüphanesini içerir. Rigor onu dağıtmaz;
kurulumda bağımlılık olarak indirilir.

Required Notice: Copyright (c) 2026 Eren Tahiroğlu (https://github.com/ErenTahiroglu)
