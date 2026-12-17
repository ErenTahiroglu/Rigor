# Rigor — F0 karar kaydı, Ek 01

**Tarih:** 2026-12-17 · **Kayıt:** F0-D01 / REV.03 · **Durum:** açık
**Önceki tasarım tabanı:** `5d79cea079cc5f4747dfa613590c1af4320fc195`

Bu ek, [önceki karar kaydını](2026-11-10-karar-kaydi.md) değiştirmeden yeni sahip kararını belgeler. Mimari, faz planı ve uygulama sözleşmesi bu kayıtla değişmez. Yerel çalışma diziniyle uzlaştırılmadan eski dosyalar üzerine yazılmaz.

## F0-D01 — Yanlışlığın sertifikalandırılması

**Sahip kararı:** D — Daha detaylı analiz edelim (17 Aralık 2026).
**Durum:** RESEARCH_REQUIRED / PENDING_OWNER_DECISION.
A (ayrı hüküm ve kanıt etiketi), B (sertifikasız karşı örnek) veya C (ayrı etiketler) seçeneklerinden hiçbiri kabul edilmedi. D bir uygulama onayı değildir.

**Araştırma görevi:** Bağımsız bilimsel inceleme (ChatGPT Science oturumuna aktarılacak). Bir iddiayı doğrulama ile iddia hakkında verilen hükmü doğrulama ayrımı; kesin ve yaklaşık tanıklar; niceleyiciler; tanım yükümlülükleri; sertifika denetleyicisinin güven tabanı; etiketlerin yanlış yorumlanması; karşı örnek ve olumsuz sonuç için kabul/ret koşulları. T01–T02 ve ilişkili negatif vakalar, sahte tanıklar, desteklenmeyen işlem ve eksik kanıt dahil. Kaynak, teorem/varsayım, çalıştırılmış deney ve öneri ayrımı korunacak. Science raporu sahip kararı yerine geçmez; uygulama ve mimari değişikliği yetkisi yoktur.

## F0-D02 — Tanım kümesi ve eşdeğerlik

**Durum:** OPEN_FOR_REVIEW / PENDING_OWNER_DECISION.
Öneri (onaylı değil): İstenen alan S ve ifadelerin S içindeki tanımlılık kümeleri D_f, D_g açık biçimde kaydedilsin. Ortak tanım kümesinde değer eşitliği; aynı kısmi fonksiyon; S'nin tamamında tanımlı ve eşit olma ayrı ilişkiler olsun. Boş alan veya boş kesişimde mantıksal boş-doğruluk ile pratik eşdeğerlik ayrı raporlansın; tanımlılık farkı değer farkı olarak gösterilmesin. Karar sonuç üzerinde etkili bir belirsizlik varsa kullanıcıdan açıklama istenmesi önerilir. Tamlık, alan ve tanımlılık kanıtlanmadan güçlü etiket verilmez. Nihai D02 kararı bekleniyor.

## Kapılar

- F0-D03 (isteğe bağlama) ve F0-D04 (zaman aşımı) açık; F0 kabulü ve F1 uygulaması HOLD.
- Ortak çekirdek ve bağımsız yarışma adaptörleri önceki sahip kararına göre onaylı stratejidir; uygulama yetkisi değildir.
- Yarışma yönetimi, kayıt, bütçe, kod ve GitHub işlemleri ana oturumda kalır. Bilimsel araştırma çıktısı bağımsız değerlendirilir.
- Takip: [#1](https://github.com/ErenTahiroglu/Rigor/issues/1), [#2](https://github.com/ErenTahiroglu/Rigor/issues/2), [#3](https://github.com/ErenTahiroglu/Rigor/issues/3). Bu ek kod, lisans veya sürüm kabulü içermez.
