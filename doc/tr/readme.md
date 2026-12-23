# Lattes2Orcid — Kullanıcı Kılavuzu

**Sürüm 1.0.0** · Yazar: **Melhym Quemel** — <mpquemel@gmail.com> · [Proje sayfası](https://github.com/mpquemel/lattes2orcid)

## 1. Açıklama

**Lattes2Orcid** (`lattes2orcid`), bir **Lattes Curriculum** (CNPq, Brezilya) XML dosyasını, araştırmacının verilerini **ORCID** platformuna aktarmaya yardımcı olan üç dosyaya dönüştürür:

1. **Yayınları içeren BibTeX (`.bib`)** — ORCID **Works** bölümüne içe aktarmak için (Works → Add → Add BibTeX). Bu dosyaya yalnızca bibliyografik üretimler dahil edilir.
2. **ORCID 3.0 XML**, akademik eğitim ve mesleki çalışma bilgileriyle — ORCID API ile kullanım veya yapılandırılmış bir referans için.
3. **Erişilebilir HTML kılavuzu** — Education ve Employment verilerini ORCID üzerinde manuel olarak doldurmaya hazır biçimde ve NVDA'nın **H**, **K** ve yön tuşlarıyla okuyabileceği bir başlık yapısında sunar.

Temel amaç, **yayınları** **kurumsal bağlantılardan** ayırarak Lattes kayıtlarının ORCID'de "diğer çalışmalar" olarak görünmesi gibi yaygın bir sorunu önlemektir.

## 2. Gereksinimler

- **NVDA 2026.1 veya üzeri** (Python 3.13, 64-bit).
- **Windows 10 veya üzeri**.
- **Lattes Curriculum XML dışa aktarımınız** (CNPq Lattes platformundan indirilmiş).
- XML dosyasının bulunduğu klasörde yazma izni (üç dosya bu dosyanın yanına oluşturulur).
- **İnternet bağlantısı gerekmez.**

## 3. Kurulum

1. `lattes2orcid-1.0.0.nvda-addon` paketini indirin.
2. Dosyayı doğrudan açın veya **NVDA menüsü → Araçlar → Eklenti Mağazası → Harici kaynaktan yükle** yolunu izleyip indirdiğiniz dosyayı seçin.
3. Kurulum onayını kabul edin ve istendiğinde NVDA'yı yeniden başlatın.
4. Başlatmak için **NVDA+Shift+Alt+L** tuşlarına basın.

Daha sonra kaldırmak için: **NVDA menüsü → Araçlar → Eklenti Mağazası → Yüklü eklentiler → Lattes2Orcid → Kaldır**.

## 4. Komutlar ve Klavye Kısayolları

| Kısayol | Kategori | Eylem |
|---|---|---|
| **NVDA+Shift+Alt+L** | Lattes2Orcid | Lattes XML dosyasını seçmek için dosya seçiciyi açar. |

> **Not.** Eski sürümlerde kısayol **NVDA+L** idi; ancak bu kısayol NVDA *Laptop* klavye düzeninde geçerli satırı okuma yerleşik komutudur. Bu çakışmayı önlemek için kısayol **NVDA+Shift+Alt+L** olarak değiştirildi. **NVDA menüsü → Tercihler → Girdi Hareketleri → Lattes2Orcid** yolundan başka bir hareket atayabilirsiniz.

## 5. Adım adım kullanım

1. CNPq Lattes platformundan Lattes Curriculum XML dosyanızı dışa aktarın ve bilgisayarınıza kaydedin (örneğin `4629884576807167.xml`).
2. **NVDA+Shift+Alt+L** tuşlarına basın. Dosya seçim iletişim kutusu açılır.
3. XML dosyasını seçin ve **Enter** tuşuna basın.
4. Eklenti `Lattes, ORCID'e dönüştürülüyor...` duyurusunu yapar ve arka planda çalışır.
5. İşlem tamamlandığında, **XML ile aynı klasörde** üç dosya oluşturulur:

| Dosya | İçerik |
|---|---|
| `<ad>_publicacoes.bib` | Yayınları içeren BibTeX (ORCID Works bölümüne içe aktarılır) |
| `<ad>_orcid_afiliacoes.xml` | Education ve Employment bilgilerini içeren ORCID 3.0 XML |
| `<ad>_guia_orcid.html` | Manuel doldurma için erişilebilir HTML kılavuzu |

6. NVDA `Tamamlandı: N yayın, M kurumsal bağlantı.` duyurusunu yapar, kayıt sayısını ve her dosyanın yolunu içeren bir rapor göstererek klasörü açmak isteyip istemediğinizi sorar. Windows Gezgini'nde açmak için **Evet** seçeneğini seçin.

### 5.1 Gerçek bir özgeçmiş örneği

`4629884576807167.xml` dosyasıyla (7 yayın, 6 eğitim kaydı ve 8 çalışma kaydı) eklenti şu dosyaları oluşturur:

- `4629884576807167_publicacoes.bib` — 7 BibTeX kaydı (`@article`, `@inproceedings`, `@incollection`, `@mastersthesis`...);
- `4629884576807167_orcid_afiliacoes.xml` — 6 eğitim kaydı ve 8 çalışma kaydı;
- `4629884576807167_guia_orcid.html` — aynı verileri içeren kılavuz.

> **İpucu.** HTML kılavuzunda `.bib` dosyasının adı doğrudan belirtilir (örneğin `4629884576807167_publicacoes.bib`), böylece ORCID'de hangi dosyayı seçeceğiniz konusunda tereddüt yaşamazsınız.

### 5.2 BibTeX'e neler dönüştürülür

| Lattes üretimi | BibTeX türü |
|---|---|
| Dergide makale | `@article` |
| Etkinlik bildirisi (bildiri kitabı) | `@inproceedings` |
| Kitap bölümü | `@incollection` |
| Kitap | `@book` |
| Gazete/dergi yazısı | `@article` |
| Doktora / yüksek lisans tezi | `@phdthesis` / `@mastersthesis` |

Her kayıt başlık, yıl, yazarlar (`Soyad, Ad` biçimine dönüştürülür), dergi/kitap adı, cilt, sayı (fasikül veya seri), sayfalar, ISSN, DOI, URL ve not (varsa ISBN, tarih veya tür) bilgilerini içerir.

> **Not.** Yalnızca bibliyografik üretimler dönüştürülür. Teknik üretimler (yazılım, patent, ürünler) bu sürümde yer almaz.

### 5.3 ORCID XML ve HTML kılavuzuna neler dahil edilir

- **Education:** lisans, uzmanlık, yüksek lisans, doktora, doktora sonrası, mesleki yüksek lisans — kurum, bölüm/program, başlangıç ve bitiş yılıyla birlikte (devam ediyorsa bitiş yılı boş bırakılır).
- **Employment:** kurum ve görev (Lattes doldurma alanları olan `OUTRO-ENQUADRAMENTO-FUNCIONAL-INFORMADO`, `ENQUADRAMENTO-FUNCIONAL`, `OUTRO-VINCULO-INFORMADO`, `TIPO-DE-VINCULO` bu sırayla kullanılır; `LIVRE` gibi Lattes yer tutucu değerleri yok sayılır).

> **Not.** ORCID **web arayüzü**, Education ve Employment için XML içe aktarımını desteklemez. Bunları manuel olarak doldurmak için **HTML kılavuzunu** kullanın — kılavuz her kaydı kopyalayıp yapıştırmaya hazır biçimde Organization, Department, Degree/Role, Start ve End alanlarıyla listeler. XML dosyası ise ORCID API için ve yapılandırılmış bir referans olarak kullanılır.

## 6. Yapılandırma

Ayarlar paneli yoktur: eklentinin yapılandırılacak bir seçeneği bulunmaz. Kısayol, **NVDA menüsü → Tercihler → Girdi Hareketleri → Lattes2Orcid** yolundan değiştirilebilir.

## 7. Gizlilik

Eklenti çevrimdışı çalışır: yalnızca seçtiğiniz XML dosyasını okur ve üç dosyayı onun yanına yazar. İnternete bağlanmaz ve hiçbir yere veri göndermez.

## 8. Sorun Giderme

- **"Lattes XML dosyasını seçin"** — iletişim kutusu boş açılmıştır; XML dosyasının diske kaydedildiğinden emin olun.
- **"XML dosyasında kayıt bulunamadı."** — dosya bir Lattes Curriculum XML dosyası değildir veya bibliyografik üretim/kurumsal bağlantı içermemektedir; Lattes platformundaki dışa aktarımı doğrulayın.
- **"Dönüştürme hatası. Günlüğü kontrol edin."** — XML dosyası bozuktur veya klasörde yazma izni yoktur; ayrıntılar için NVDA günlüğüne bakın (**NVDA menüsü → Araçlar → Günlüğü görüntüle**).
- **"Bu modda diske yazılamıyor."** — NVDA güvenli moddadır veya geçerli yapılandırmayla yazma yapamıyordur; işlemi normal oturumda gerçekleştirin.
- **Kısayol yanıt vermiyor** — **Girdi Hareketleri** bölümünden hareketi ve eklentinin etkin olduğunu doğrulayın.
- **ORCID'de kayıtlar "diğer çalışmalar" olarak görünüyor** — eklentinin amacı zaten budur: `.bib` dosyasını yalnızca **Works** bölümüne içe aktarın ve Education/Employment bilgilerini HTML kılavuzuyla manuel olarak doldurun.

## 9. Sürüm Geçmişi

### 1.0.0

- İlk sürüm.
- Lattes XML dosyasını BibTeX (yayınlar), ORCID 3.0 XML (eğitim/çalışma) ve erişilebilir HTML kılavuzuna dönüştürür.
- ISSN ve DOI işleme, Lattes yer tutucu değerlerini filtreleme, doktora sonrası ve mesleki yüksek lisans desteği.
- Arayüz ve kullanıcı kılavuzu 17 dile çevrildi.

## 10. Lisans

GPL v2 — NVDA ile aynı lisans.

## 11. Emeği Geçenler

- Yazar: Melhym Quemel — <mpquemel@gmail.com>
