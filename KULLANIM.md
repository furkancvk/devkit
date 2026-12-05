# devkit: kullanım kılavuzu

Bu kılavuz, kitin takılı olduğu bir repoda Claude Code ile çalışan geliştirici içindir. Kiti kuran ve güncelleyen kişi için ayrıntı [README.md](README.md) dosyasındadır.

## Kit nedir

Kit, Claude Code'a nasıl çalışacağını öğreten bir skill takımıdır. Skill'ler bu repoda durur; ürün reposunda yalnız `.claude/settings.json` içinde kite işaret eden iki ayar vardır. Bir repoda kit takılıysa o repoda açtığın her Claude oturumu skill'leri görür.

Dört paket vardır; ilk ikisi varsayılan olarak takılır:

| Paket | Ne getirir | Hangi repolarda |
| --- | --- | --- |
| `superpowers` | Süreç: tasarım, plan, test önce, hata ayıklama, bitirmeden doğrulama | hepsinde |
| `core` | Sorgulama, devir, alt ajan politikası ve bunu uygulatan hook'lar, mimari ve spec belgeleri, repo kurulumu | hepsinde |
| `ui` | Arayüz tasarımı ve tarayıcıda sınama | arayüzü olan repolarda |
| `caveman` | Claude'un yanıtlarını kısaltan üslup: önce cevap, tören yok, cümle başına en çok 20 kelime; kod, commit ve belge düz yazıda kalır. İsteğe bağlı, varsayılan olarak kapalı | daha kısa yanıt isteyen ekiplerde |

## İlk kurulum (kişi başına, repo başına bir kez)

Kitin kendisi bir çalışma zamanı istemez: Markdown dosyaları, üç ajan ve kabuk yerleşikleriyle yazılmış üç hook'tur. Bu yüzden hangi dilde olursa olsun her repoda çalışır. İki yol var.

**Yalnız Claude Code ile** (başka hiçbir şey gerekmez). En kısası: projende `claude` aç ve "şu repoyu bu projede kur: https://github.com/furkancvk/devkit" de. Claude README'deki ajan bölümünü izler: komutları çalıştırır (her biri için izin ister), `.gitignore` ayarını denetler, farkı gösterir ve oturumu yeniden açmanı söyler. Paketler ancak yeni oturumda yüklenir; kurulum orada teklif edilir. Komutları kendin çalıştırmak istersen, reponun içinde:

```bash
claude plugin marketplace add furkancvk/devkit --scope project
claude plugin install core@devkit --scope project
```

**`devkit` komutuyla** (git ve Python 3.9+ ister; Windows'ta Git for Windows da). Bu yol paketleri sorarak seçtirir, `.gitignore` ayarını düzeltir, durumu gösterir ve ekip kurallarını güncel tutar. Aşağısı bu yolu anlatır.

Aşağıdaki komutlar macOS ve Linux içindir. Windows'ta `devkit link` yerine kitin `bin` klasörünü PATH'e ekle; komut yine `devkit` olur.

1. Kit reposunu klonla ve `devkit` komutunu PATH'e koy:

   ```bash
   git clone https://github.com/furkancvk/devkit ~/.devkit
   ~/.devkit/bin/devkit link
   ```

   Bundan sonra her komut bulunduğun repoda çalışır; repoyu ayrıca yazmana gerek yoktur.
2. Repoya gir ve tak:

   ```bash
   cd ~/code/my-app
   devkit plug
   ```

   `plug` kitin zaten karar verdiği şeyleri sormaz: `core` ve `superpowers` açıktır, `ui` repoda arayüz varsa kendiliğinden açılır; her biri ne işe yaradığını söyleyen bir satırla listelenir. Yalnız zevk meselesi olan paket sorulur (bugün `caveman`); sorunun altında ne yaptığı ve bedeli yazar. Sonra plugin'leri bu makineye indirmeyi teklif eder. Aynı komutu yeniden çalıştırmak o paketi kapatmanın yoludur. Repo zaten bir ekip arkadaşın tarafından takılmışsa yalnız `devkit install` yeter.

3. O repoda `claude` aç ve klasöre güven sorusunu onayla. Güvenilmeyen klasörde repodaki ayarlar yüklenmez.

   **Hatırlaman gereken komut yok.** Repo henüz kurulmamışsa Claude ilk oturumun başında bunu fark eder ve kurmayı teklif eder. Kabul edersen kitin kuralı olan her şeyi tek tek sormadan kurar: `AGENTS.md`, doğrulama komutu ve CI denetimi, gizli dosya koruması, proje hafızası (`memory/`), yapı belgeleri (mimari, karar kayıtları, spec klasörü, arayüz varsa tasarım belgesi), riskli alanlar için kurallar. Yalnız bilemeyeceği şeyi sorar: yeni projede ne yapıldığını ve gerçekten sana ait birkaç kararı, bir de `caveman` isteyip istemediğini. Her sorunun altında o şeyin ne işe yaradığı ve bedeli yazar. Sonunda ne kurduğunu ve her birinin nasıl geri alınacağını listeler, farkı gösterir, commit atmaz. İstemiyorsan "hiç sorma" de; bir daha sormaz.
4. Kontrol et:

   ```bash
   devkit status
   ```

   Claude Code içinde `/plugin` yazınca `core` ve `superpowers` açık görünmelidir.

`install` repoda dosya değiştirmez. Çalıştırdıktan sonra `git status` bir fark gösteriyorsa commit etme, haber ver.

## Sıfırdan yeni proje

Boş bir repoda sıra şöyledir:

1. `git init`, ardından repo içinde `devkit plug`.
2. Repoda `claude` aç. Claude kurulumu teklif eder; kabul et. Claude önce seni sorgular (kim kullanacak, ilk işe yarar dilim ne), sonra yalnız gerçekten sana ait kararları önüne koyar; gerisine kendi karar verir ve raporda "benim kararım" diye listeler. Yazdıkları: `docs/product.md` (ne yapılıyor, kimin için, yol haritası: şimdi, sırada, sonra), `docs/architecture.md` (parçalar, modüller, sınırlar ve her sınırı hangi aracın denetlediği), geri alması pahalı her karar için `docs/adr/` altında bir kayıt, ve `docs/specs/README.md` (davranışın nasıl yazılacağı). Uygulama kodu yazmaz.
3. Aynı akış devam eder: `AGENTS.md`, `CLAUDE.md` ve `docs/PROGRESS.md` dosyalarını mimari belgesindeki kararlardan kurar, proje hafızasını (`memory/`) başlatır.
4. İlk iş "yürüyen iskelet"tir: bütün katmanlardan geçen tek ince dilim, doğrulama komutu, bu komutu çalıştıran CI ve mimari sınır denetimleri ile birlikte. Bunu olağan akışla yaptırırsın (tasarım, plan, önce test).

Var olan bir repoda `/core:architecture` kodu okur ve niyet edileni değil, gerçekte var olan yapıyı yazar; ihlalleri düzeltmez, listeler.

## Günlük kullanım

Çoğu skill kendiliğinden devreye girer; sen işi anlatırsın, Claude uygun skill'i seçer ve "şu skill'i şunun için kullanıyorum" diye söyler. Üç skill yalnız sen çağırınca çalışır (aşağıda "Elle çağrılanlar").

### Yeni özellik ya da davranış değişikliği

1. **Tasarım.** Claude koda girmeden önce ne istediğini sorar, iki üç yaklaşım sunar, seçtiğini kısa bir tasarım belgesine yazar: `docs/superpowers/specs/YYYY-AA-GG-<konu>-design.md`. Sen onaylamadan devam etmez.
2. **Plan.** Onaylı tasarımı küçük görevlere böler: `docs/superpowers/plans/YYYY-AA-GG-<özellik>.md`. Her görevde dosya yolları, test ve doğrulama adımı yazar.
3. **Uygulama.** "Başla" dediğinde planı görev görev yürütür. Önce başarısız testi yazar, sonra kodu. Görev aralarında kendi işini gözden geçirir.
4. **Bitirme.** Testleri çalıştırır ve ne yapacağını sana sorar: yerelde birleştirmek ya da push edip PR açmak gibi seçenekler sunar.

Claude ayrı bir çalışma kopyası (worktree) açmak isterse önce sorar. İstemiyorsan hayır de; çalıştığın dalda devam eder.

### Spec: davranışın yazılı hali

Tasarım ve plan belgeleri geçicidir; kalıcı olan `docs/specs/` klasörüdür. Orada yetenek başına bir dosya vardır ve sistemin bugün ne yaptığını numaralı gereksinimlerle söyler (ajanların okuduğu her dosya gibi İngilizce yazılır):

```markdown
### AUTH-1: Sign in

The system SHALL sign a user in with an email address and a password.

- WHEN the password is correct THEN a session starts
- WHEN the password is wrong five times in a row THEN the account is locked for 15 minutes

Tests: `tests/auth/login.test.ts`
```

Döngü üç adımdır:

1. Davranışı değiştiren işin tasarım belgesinde "Spec changes" bölümü olur: eklenen, değişen ve kaldırılan gereksinimler, numaralarıyla. Tasarımı onaylamak bu değişiklikleri onaylamaktır.
2. Testler önce yazılır ve gereksinim numarasını taşır; `grep AUTH-1` hem spec'i hem testi bulur.
3. Davranışı değiştiren PR spec dosyasını da değiştirir. Birleşince tasarım ve plan silinir; spec doğru kalır.

Davranışı değiştirmeyen küçük iş (yeniden düzenleme, yazım hatası, bağımlılık güncellemesi) spec'e dokunmaz. Kod ile spec çelişiyorsa Claude birini sessizce seçmez; hangisinin yanlış olduğunu söyler.

Spec ile kodun zamanla ayrışıp ayrışmadığını görmek için `/core:spec-audit` çağır.

### Hata

"Şu bozuk" dediğinde Claude düzeltme önermeden önce nedeni arar: hatayı tekrarlar, kanıt toplar, kök nedeni bulur, sonra düzeltir. Tahminle yama atmaz.

### Küçük iş

Tek dosyalık düzeltme, yazım hatası, yorum ya da ad değişikliği için tasarım ve plan aşaması atlanır. Bu, her reponun `AGENTS.md` dosyasındaki ekip kuralıdır. Claude yine de süreci başlatırsa "bu küçük iş, doğrudan yap" demen yeter.

### "Bitti" demeden önce

Claude işi bitmiş saymadan önce reponun doğrulama komutunu çalıştırır ve çıktısını gösterir. Komut her reponun `AGENTS.md` dosyasında "Verify" satırında yazar (örneğin `npm run verify`); Windows, macOS ve Linux'ta aynı biçimde çalışır.

Çıktıyı görmeden "geçti" diyorsa ya da komutu çalıştırmadıysa, çalıştırmasını iste. Komut kırmızıysa iş bitmemiştir.

### İşi bırakırken

Anlamlı bir iş bitince Claude `docs/PROGRESS.md` dosyasını günceller: ne yapıldı, ne açık kaldı, sıradaki adım. Bu dosyanın başı her yeni oturumun başında Claude'a kendiliğinden gösterilir; yani dün nerede kaldığınızı anlatmana gerek kalmaz. Dosyayı kısa tut, en önemli durum en üstte dursun. Oturumu başka birine ya da yeni bir oturuma devredeceksen `/core:handoff` çağır.

## Proje hafızası: `memory/`

`memory/` klasörü `devkit plug` anında değil, ilk oturumdaki kurulumda oluşur: `plug` yalnız ayar dosyasına iki satır yazar, klasörü Claude kurar çünkü ilk konunun içeriğini (proje neden var, şimdiye dek ne oldu) repoyu okuyarak yazması gerekir. Kurulum bunu sormadan yapar. Klasör reponun kökünde durur; bu, projenin ilk gününden bugüne hikâyesidir ve kitin içinde değil, projenin kendisindedir. Kiti çıkarsan da (`devkit unplug`) klasör yerinde kalır.

```text
memory/
  README.md          klasörün nasıl çalıştığı; her ajan ve insan için
  INDEX.md           her konu tek satır, en son hareket eden en üstte
  threads/
    project.md       projenin bütününün hikâyesi
    <konu>.md        konu başına bir dosya: bir özellik, bir alt sistem, yinelenen bir sorun
```

Her konu dosyasının başında bugünkü durumu söyleyen kısa bir özet, altında yalnızca eklenen tarihli bir günlük vardır. Bir iş bitince ya da yarıda kalınca Claude ilgili konuya bir kayıt ekler: ne kararlaştırıldı, **ne denendi ve neden bırakıldı**, kodun göstermediği ne öğrenildi, ne açık kaldı. Bir konuda işe başlamadan önce de o konunun dosyasını okur.

- Konular birbirine `[[dosya-adı]]` ile bağlanır. Klasörü Obsidian'da açarsan bağlantılar grafik olur.
- Kopyalamaz, bağlar: kayıt commit'e, PR'a, spec numarasına ya da karar kaydına işaret eder.
- Eski kayıt silinmez ve değiştirilmez; yanlış çıktıysa bunu söyleyen yeni bir kayıt eklenir.
- Kit takılı olmayan bir ajan (Codex, Cursor, başka bir araç) `AGENTS.md` içindeki işaretten klasörü bulur; `memory/README.md` ona ne yapacağını anlatır.

Hangi bilgi nereye gider:

| Bilgi | Yeri |
| --- | --- |
| Ne oldu, ne denendi, ne öğrenildi, yön neden değişti | `memory/` içinde bir konu |
| Şu an neredeyiz, sıradaki adım | `docs/PROGRESS.md` |
| Sistem ne yapıyor | `docs/specs/` |
| Nasıl kurulu | `docs/architecture.md` |
| Geri alması pahalı karar ve gerekçesi | `docs/adr/` |

## Elle çağrılanlar

Günlük kullanımda bunları yazman gerekmez: kurulum kendiliğinden teklif edilir. İstediğinde elle de çağırabilirsin.

| Komut | Ne zaman | Ne yapar |
| --- | --- | --- |
| `/core:grill-me` | Bir planı ya da kararı uygulamadan önce sınamak istediğinde | Seni tur tur sorgular. Her turda numaralı sorular sorar ve her soruya kendi önerdiği cevabı yazar. Sen "anlaştık" diyene kadar koda başlamaz |
| `/core:handoff <sonraki oturum ne için>` | Oturumu devrederken | Konuşmayı bir devir belgesine çevirir. Belgeyi işletim sisteminin geçici klasörüne yazar, repoya değil. Parola ve kişisel veriyi çıkarır |
| `/core:repo-setup` | Kit bir repoya ilk takıldığında, bir kez (Claude kendisi teklif eder); sonradan bir seçeneği açmak istediğinde | `AGENTS.md`, `CLAUDE.md` ve `docs/PROGRESS.md` dosyalarını şablondan kurar, reponun doğrulama komutunu tanımlar ve bu komutu CI'a koymayı önerir, gizli dosyaları (`.env` gibi) Claude'un okumasına kapatır ve riskli kod alanları için yola bağlı kural önerir. Var olan notları İngilizceye çevirerek taşır. Commit atmaz, farkı gösterir |
| `/core:architecture` | Kurulum içinde kendiliğinden çalışır; sonradan her kalıcı kararda | `docs/architecture.md`, `docs/adr/` kayıtları ve `docs/specs/README.md` dosyasını yazar ya da günceller. Yeni projede seni sorgulayarak, var olan projede kodu okuyarak çalışır |
| `/core:spec-audit [yetenek ya da klasör]` | Sürüm öncesi ya da spec'in eskidiğinden şüphelendiğinde | Spec, test, kod, mimari sınırlar ve karar kayıtları hâlâ birbirini tutuyor mu bakar; tutmayan her yeri dosya ve satırıyla raporlar. Hiçbir şeyi değiştirmez |

## Kendiliğinden çalışanlar

### superpowers

| Skill | Ne zaman devreye girer |
| --- | --- |
| `brainstorming` | Yeni bir şey yapılacakken, koddan önce |
| `writing-plans` | Onaylı tasarım varken, koddan önce |
| `subagent-driven-development` | Plan, her görev için ayrı alt ajanla yürütülürken |
| `executing-plans` | Plan aynı oturumda, alt ajansız yürütülürken |
| `test-driven-development` | Özellik ya da hata düzeltmesi yazılırken |
| `systematic-debugging` | Hata, kırmızı test ya da beklenmeyen davranışta |
| `verification-before-completion` | "Bitti", "düzeldi", "geçti" demeden önce |
| `requesting-code-review` | Görev ya da özellik tamamlanınca |
| `receiving-code-review` | İnceleme geri bildirimi geldiğinde |
| `using-git-worktrees` | İş ayrı bir çalışma kopyası gerektirdiğinde (önce sorar) |
| `finishing-a-development-branch` | Uygulama bitip testler geçtiğinde |
| `dispatching-parallel-agents` | Birbirinden bağımsız iki ya da daha çok iş olduğunda |
| `writing-skills` | Yeni skill yazılırken (kit bakımı) |
| `diagnosing-superpowers` | Bir oturum kötü gittiğinde nedenini ararken |
| `using-superpowers` | Her oturumun başında; diğerlerini devreye sokan kural budur |

### core

| Skill | Ne zaman devreye girer |
| --- | --- |
| `fable-orchestration` | Claude alt ajan açarken. Ana oturum (hangi modeldeysen o) planı ve kararı yapar; zor işi `core:senior` (Opus ailesi), basit işi `core:worker` (Sonnet ailesi), toplu veri temizliğini `core:bulk` (Haiku ailesi) ajanına verir. Aile adları her zaman o ailenin en yeni modeline gider; yeni model çıktığında kit değişmez |
| `grilling` | `/core:grill-me` bunu çağırır; "beni sorgula" dediğinde de devreye girer |
| `baseline` | Girdi alan, kimlik ya da yetki denetleyen, veri saklayan, uç nokta açan ya da form gösteren kod yazılırken ve böyle bir iş "bitti" denmeden önce. Altı kısa kontrol listesi taşır; yalnız işin dokunduğu alanınki yüklenir |

### ui

| Skill | Ne zaman devreye girer |
| --- | --- |
| `frontend-design` | Yeni arayüz kurulurken ya da var olan yeniden biçimlenirken |
| `webapp-testing` | Yerelde çalışan web uygulaması tarayıcıda sınanırken (Playwright; ekran görüntüsü, konsol kaydı) |

Reponun kendi tasarım belgesi varsa (`docs/design/`) o belge `frontend-design`'ın genel önerilerinden önce gelir.

## Ekip kuralları

Kit takılı her repoda `AGENTS.md` içinde aynı kısa kural listesi bulunur; Claude her oturumda bunları okur. Özeti:

- Yalnız isteneni yapar; fazladan özellik, seçenek ve soyutlama eklemez.
- Yalnız gereken satırları değiştirir; komşu kodu yeniden biçimlendirmez ya da "iyileştirmez".
- Değişikliği küçük tutar: dal ve PR başına tek konu.
- "Bitti" demeden önce doğrulama komutunu çalıştırır; testi geçirmek için testi zayıflatmaz.
- Girdi, kimlik, yetki, veri, uç nokta ya da form içeren işi bitirmeden önce `core:baseline` listelerinden ilgili olanlara bakar ve neye baktığını alan başına bir satırla söyler.
- İşi gören en az kodu yazar: dilin, çatının ve bu kod tabanının zaten sunduğunu kullanır; çalışınca farkı yeniden okuyup gereksizi atar.
- Meşgul bir okur için yazar: önce cevap ya da sonuç, sonra yalnız harekete geçmek için gereken. İsteği tekrarlamaz, adımlarını anlatmaz, sonunda özet geçmez.
- Geri alınması zor işten önce durup sorar: yıkıcı migration, veri ya da dal silme, geçmişi yeniden yazma, yetki modelini değiştirme, dış sözleşmeyi bozma.
- Yeni bağımlılık eklerken ne için olduğunu söyler, bakımına ve lisansına bakar.
- Sen istemedikçe worktree açmaz; iş birleşince tasarımı ve planı siler.
- Repodaki her şey İngilizcedir: kod, adlar, yorumlar, commit iletileri, günlük iletileri. Kullanıcıya görünen metin ürünün dillerindedir ve koddaki dizgilerden değil çeviri dosyalarından gelir. Seninle yazdığın dilde konuşur.
- Varsayılan olarak yorum satırı yazmaz. Yalnız nedeni koddan okunamayan yere kısa bir yorum koyar: dışarıdan gelen bir kısıt, bir geçici çözüm, yanlış görünen ama doğru olan bir seçim. Satırın ne yaptığını anlatan yorum yazmaz; var olan yorumlara dokunmaz.
- Repoda `memory/` varsa bir konuda işe başlamadan o konunun dosyasını okur, bitirince ya da bırakınca tarihli bir kayıt ekler.
- Repoda `docs/specs/` varsa davranışı değiştiren PR spec'i de değiştirir, testler gereksinim numarasını taşır.
- Repoda `docs/architecture.md` varsa modül, modüller arası bağımlılık ya da dış bağımlılık eklemeden önce onu okur; bir sınırın değişmesi gerekiyorsa durur ve önce karar kaydı (ADR) önerir.
- Parola, anahtar ve kişisel veriyi depoya ya da ayar dosyasına yazmaz.

Bir kurala uymadığını görürsen hatırlat; aynı şey tekrarlanıyorsa "Geri besleme" bölümüne bak.

Bu liste kitten her repoya kopyalanan tek parçadır (plugin her oturumda yüklenen metin taşıyamaz, `AGENTS.md` taşır). Kit kuralları değiştirince repodaki kopya eskir. `devkit status` kopyanın durumunu söyler (`current`, `outdated`, `edited in this repository`); `devkit sync` yalnız `kit:team-rules` işaretleri arasındaki bloğu kitin güncel haliyle değiştirir. Bloğu repoda elle düzenleme; değişiklik kitte yapılır.

## Temel kurallar: `baseline`

Model temel kuralları bilir ama iş "çalışıyor" olunca durur: form kaydediyorsa boş adla denemez, uç nokta kaydı döndürüyorsa kaydın kimin olduğunu sormaz. `baseline` bunun için on yedi kısa liste taşır:

| Liste | Ne sorar (örnek) | Dayandığı kaynak |
| --- | --- | --- |
| `input` | Girdi sunucuda, atlanamayan bir katmanda denetleniyor mu; boşluklar kırpılıyor, yalnız boşluktan oluşan değer reddediliyor mu; uzunluk sınırı var mı | OWASP ASVS 5.0.0, OWASP Cheat Sheets, CWE Top 25 |
| `auth` | Parola Argon2id ile mi saklanıyor; her kayıt erişiminde "bu kullanıcı bu kayda dokunabilir mi" diye bakılıyor mu; deneme sınırı var mı | ASVS, NIST SP 800-63B, OWASP Top 10:2025 |
| `data` | Çok adımlı yazma transaction içinde mi; aynı işlem iki kez gelirse zarar veriyor mu; yedekten geri dönüş deneniyor mu | PostgreSQL belgeleri, AWS Well-Architected, ASVS |
| `api` | Hata tek biçimde mi dönüyor; liste sayfalanıyor mu; değişiklik mevcut çağıranları bozuyor mu | RFC 9110, 9111, 9457; Google AIP; OWASP API Top 10 |
| `reliability` | Her dış çağrıda zaman aşımı var mı; yeniden deneme tek katmanda ve sınırlı mı; bir bağımlılık çökünce çekirdek işlev ayakta mı | Google SRE kitabı, Amazon Builders' Library, Azure tasarım kalıpları |
| `performance` | Tutturulacak bir sayı var mı; süreçler durumsuz mu; önbellek ne zaman geçersizleşiyor; sayfa 2,5 saniyede boyanıyor mu | SRE kitabı, Twelve-Factor, Core Web Vitals |
| `operations` | Ayar ortamdan mı okunuyor; günlükte parola var mı; gecikme, trafik, hata ve doygunluk ölçülüyor mu | Twelve-Factor, SRE kitabı, OpenTelemetry, ASVS |
| `dependencies` | Bağımlılık kilit dosyasıyla sabit mi; bakımı sürüyor mu; CI eylemleri sabitlenmiş mi | OpenSSF Scorecard, SLSA, OWASP Top 10 A03 |
| `ui` | Her girdinin etiketi var mı; hata alanın yanında metinle söyleniyor mu; her şey klavyeyle yapılabiliyor mu | WCAG 2.2 |
| `ux` | Kullanıcı her an ne olduğunu görebiliyor mu; geri dönüp vazgeçebiliyor mu; ekrandaki seçenek az, ana eylem belirgin mi; 320 piksel genişlikte çalışıyor mu | Nielsen Norman Group (10 sezgisel kural), GOV.UK Design System, Laws of UX, WCAG 2.2 |
| `design` | Her görsel değer tek tema dosyasından mı geliyor; bileşenlerde ham renk ya da ölçü var mı; görünüm konudan mı türetilmiş, yoksa her yerde görülen kalıp mı | W3C Design Tokens (2025.10), Adobe Spectrum, Atomic Design, Refactoring UI, Anthropic frontend-design |
| `ai` | Modelin okuduğu dış metin talimat gibi mi işleniyor; model çıktısı doğrulanmadan sorguya ya da sayfaya giriyor mu; geri alınamaz işlemi insan onaylıyor mu; kullanıcı başına sınır var mı | OWASP Top 10 for LLM Applications (2025), Anthropic belgeleri, AB Yapay Zekâ Yasası m. 50 |
| `i18n` | Kullanıcıya görünen metin kodda mı duruyor; cümle parçalardan mı birleştiriliyor; çoğullar dilin kurallarıyla mı seçiliyor; büyük-küçük harf dönüşümü dile duyarlı mı; sağdan sola dillerde düzen bozuluyor mu | W3C uluslararasılaştırma notları, Unicode CLDR 49, MessageFormat 2, WCAG 2.2 |
| `mobile` | Hassas veri güvenli depoda mı; uygulamanın içinde anahtar var mı; çevrimdışı okuma çalışıyor mu; hesap uygulama içinden silinebiliyor mu; çökme oranı mağaza eşiğinin altında mı | OWASP MASVS 2.1.0, Mobile Top 10 (2024), App Store ve Google Play kuralları, Android belgeleri |
| `tests` | Test davranışı mı sınıyor, yöntemi mi; her seferinde aynı sonucu veriyor mu; hata yolu sınanıyor mu | Software Engineering at Google, Fowler, Kent Beck |
| `code` | Aynı işi yapan kod zaten var mıydı; iş kuralları SQL ya da ekran koduyla karışmış mı; fark yarı uzunlukta yazılabilir miydi | Fowler (Refactoring, YAGNI), Robert C. Martin (SOLID), Google kod inceleme rehberi |
| `architecture` | Bağımlılıklar içe mi bakıyor; süreçler durumsuz mu; her niteliğin bir sayısı ve onu ölçen bir denetimi var mı | Clean Architecture, Twelve-Factor, ISO/IEC 25010, SRE kitabı |

Bu maddeler kitin görüşü değildir. Her maddenin sonunda köşeli parantez içinde dayandığı gereksinim yazar (örneğin `[ASVS 8.2.2]`); kaynakların tam listesi, sürümleri ve adresleri `baseline/references/sources.md` dosyasındadır. Standardın bir karşılığı olmayan birkaç yaygın uygulama `[practice]` diye işaretlidir. Bir kaynak yeni sürüm çıkarınca liste ona göre gözden geçirilir.

Nasıl çalışır:

- Listeler her oturuma yüklenmez. Claude yalnız işin dokunduğu alanınkini okur; her biri 150 ile 550 kelimedir.
- Her madde bir sorudur, kod ekleme emri değildir. "Bu değer kendi enum'umuzdan geliyor, uygulanmaz" tam bir cevaptır. Olmayacak durum için denetim eklenmez.
- Girdi sisteme girdiği yerde bir kez denetlenir, içeride ona güvenilir. Her katmanda aynı denetimi yinelemek tam da önlenmek istenen uzun koddur.
- Reponun kendi belgeleri (`AGENTS.md`, `docs/architecture.md`, yola bağlı kurallar) listelerden önce gelir.
- Claude bir maddeyi atlıyorsa "baseline'a bak" demen yeter. Aynı eksik üçüncü kez çıkıyorsa onu lint kuralına ya da teste çevir.

SOLID ve temiz kod bu listelerde ad olarak değil, kaynağındaki belirtisiyle durur ("iş kuralları SQL ya da ekran koduyla karışmış mı, buradaki değişiklik ilgisiz bir yeri bozuyor mu" `[Martin SOLID: single responsibility]`). Modele ilke adı saymak davranışı değiştirmez; neye bakacağını söylemek değiştirir.

`/core:architecture` yeni projede `architecture` listesindeki on iki yapı kuralını ve ISO/IEC 25010 nitelik listesini seninle tek tek geçer: her kural ya tutulur (onu neyin denetlediği yazılır) ya da bu sistemde tutulmaz (nedeni yazılır); önemli olan her nitelik bir sayı ve onu ölçen bir denetim alır.

## Arayüz: tek tema, modüler bileşen, kalıp olmayan görünüm

Arayüzü olan repoda kurulum `docs/design.md` dosyasını yazar. Üç şeyi sabitler:

- **Yön.** Görünüm konudan çıkar, hazır kalıptan değil. Claude konunun kendi dünyasından (bir ürün, bir basılı form, bir alet) iki üç yön önerir, birini tavsiye eder ve bir kez sorar; bu senin kararındır. Seçilen yön, bilerek kaçınılan kalıplarla birlikte yazılır (aynı yuvarlak kartlar ve yumuşak gölge, degrade zeminler, her başlığın üstünde büyük harfli etiket gibi).
- **Tek tema dosyası.** Her renk, ölçü, yazı tipi, köşe, gölge ve süre tek dosyada durur, üç katmanda: ham değerler (`blue-600`), roller (`accent`, `text-muted`; her rolün açık ve koyu değeri), yalnız gerektiğinde bileşene özel değerler. Bileşenler rolleri kullanır, ham değer yazmaz. Görünümü değiştirmek (koyu tema, başka marka) yalnız bu dosyayı değiştirmektir.
- **Bileşenler.** Ekran bileşenlerden kurulur, kendi stilini taşımaz. Bileşen görünümünü temadan, içeriğini çağırandan alır; bütün durumlarını (üzerine gelme, odak, devre dışı, yükleniyor, hata) kendisi tanımlar; erişilebilirliği kendi içindedir. Biraz farklı bir şey gerekiyorsa kopya değil varyant eklenir.

Ham değerleri bileşenlerin dışında tutan bir lint denetimi doğrulama komutuna girer (CSS için stylelint, Tailwind ve React Native için ESLint kuralı). Ekip kuralı da Claude'a arayüz işinden önce bu belgeyi okumasını ve içinde kalmasını söyler.

Tasarımcı gözünü `ui` paketindeki `frontend-design` skill'i getirir; arayüz varsa paket kendiliğinden açılır. Kitin eklediği şey kalıcılıktır: karar bir kez verilir, yazılır ve her oturum aynı ürünü yapmaya devam eder.

## Süreci ayarlamak

Öncelik sırası şöyledir: senin o anki isteğin ve reponun `AGENTS.md` dosyası, skill'lerin önüne geçer. Bu superpowers'ın kendi kuralıdır.

- **Tek seferlik:** Sohbette söyle. "Plan yazma, doğrudan yap", "bu iş için test önce kuralını atla".
- **Repo için kalıcı:** `AGENTS.md` dosyasının repo bölümüne yaz. Örnek: "Bu repoda worktree açma."
- **Bütün repolar için:** `AGENTS.md` içindeki "Ekip kuralları" bölümü kit şablonundan gelir. Onu repoda değiştirme; kit bakımcısına söyle.

## Dil

Ajanın okuduğu dosyalar İngilizcedir: `AGENTS.md`, `docs/PROGRESS.md`, tasarım ve plan belgeleri, skill'ler. Sen Claude ile Türkçe konuşursun, o da sana Türkçe cevap verir. Ürün kullanıcısına görünen metin ürünün dilinde kalır.

Alan terimleri çevrilmez. Ürüne ya da sektöre özgü, İngilizce olmayan sözcüklerin kodda hangi ada karşılık geldiği `AGENTS.md` içindeki "Domain terms" bölümünde yazar. Yeni bir terim çıktığında oraya ekle; yoksa her oturum onu başka türlü çevirir.

## Güncelleme

Kit kendiliğinden yeni sürüme geçmez, ama güncellemek tek adımdır ve eskidiğini kendisi söyler.

```bash
devkit update
```

Bu komut sırayla kiti çeker, bu makinedeki plugin'leri günceller ve repodaki kite ait metinleri (ekip kuralları, `memory/README.md`, `docs/specs/README.md`) yeniler. Commit atmaz; farka bakıp sen atarsın.

Komutu kullanmıyorsan plugin'i Claude Code ile güncelle. Sonraki oturumun başında kit, repodaki kopyaların kendisindekinden eski olduğunu görür ve Claude güncellemeyi teklif eder; kabul edersen yalnız kite ait blokları değiştirir, yeni gelen parçaları (örneğin `docs/product.md`) ekler, gerisine dokunmaz.

Repoda kite ait olan yerler işaretlidir: `AGENTS.md` içinde iki `kit:team-rules` satırı arası, diğer iki dosyada `kit:file` satırı. Bunları repoda elle düzenleme; `devkit status` "edited" der ve `sync` kitin halini geri yazar.

## Geri besleme

Kit, kullanıldıkça düzeltilirse iyileşir. Kural basit:

- Claude aynı hatayı **ikinci kez** yaparsa: reponun `AGENTS.md` dosyasına bir satırlık kural yaz. Hata bütün repolarda olabilecek türdense kit bakımcısına söyle; ekip kurallarına girer.
- **Üçüncü kez** yaparsa yazılı kural yetmiyor demektir: lint kuralına, teste ya da CI adımına çevrilir.
- Bir oturum kötü gittiyse (iş tekrarlandı, plan yok sayıldı, çok uzun sürdü) kapatmadan önce Claude'a "superpowers bu oturumda neyi yanlış yaptı, incele" de ve çıkan sonucu kit bakımcısına ilet.
- Bir skill sana sürekli ayak bağı oluyorsa kendi makinende kapatıp geçme; söyle. Sende sorun olan başkasında da oluyordur.

Kitte yapılan her değişiklik `CHANGELOG.md` dosyasına yazılır.

## Daha kısa yanıtlar: `caveman` paketi

Ekip kurallarındaki "meşgul okur için yaz" satırı çoğu durumda yeter. Daha fazlasını istersen `caveman` paketini tak:

```bash
devkit plug          # caveman sorusuna "y" de; kapatmak için yeniden çalıştırıp "n" de
```

Sürümü kitte sabittir (5.1.0, tek bir commit); kendiliğinden güncellenmez. Yalnız kendi makinende kapatmak istersen `.claude/settings.local.json` içine `{ "enabledPlugins": { "caveman@devkit": false } }` yaz.

Güncel sürümü (5.1.0) kırık dil bilgisiyle konuşmaz; kendi tanımıyla "bir üslup, bozuk gramer değil". Kuralları: önce cevap, selamlama ve özet yok, kısa kelime, cümle başına tek fikir ve en çok 20 kelime, kod ve hata iletileri harfi harfine. Güvenlik uyarısında, geri alınamaz işlemde, sana soru sorarken ve sohbet dışında kalan her şeyde (kod, commit, belge, PR) düz yazıya döner. Yanıt dilini değiştirmez; Türkçe yazarsan Türkçe kısaltır.

Bedeli: kendi dört hook'unu getirir (Node gerekir), 23 skill ve 3 ajanla her oturuma yaklaşık 2.000 token ekler; kitin geri kalanının tamamı kadar. Ajanları (`cavecrew-*`) kitin `core:` ajanlarıyla aynı işe taliptir. Bu yüzden varsayılan olarak kapalıdır.

## Kapatmak

Yalnız kendi makinende, yalnız bu repoda kapatmak için repoya dokunma. `.claude/settings.local.json` dosyasına yaz (bu dosya depoya girmez):

```json
{ "enabledPlugins": { "superpowers@devkit": false } }
```

Bir paketi repodan herkes için çıkarmak ekip kararıdır:

```bash
devkit unplug --packages ui
```

## Token kullanımı

Limiti dolduran şey yazılan kod değil, her adımda bütün konuşmanın yeniden okunmasıdır. Konuşma ne kadar uzun ve kalabalıksa her adım o kadar pahalıdır. Bu kitin çıktığı ekipte ölçülen bir haftada harcamanın yaklaşık beşte dördü bağlamı 200 bin token'ı aşmış adımlardan, benzer bir pay da repo yerine bir üst klasörde açılan oturumlardan geldi. Kendi durumunu `bin/usage.py` ile ölçebilirsin.

### Oturumu reponun içinde aç

```bash
cd ~/code/my-app
claude
```

Bir üst klasörde açma. Orada açılan oturum birkaç repoyu birden gezer, reponun `AGENTS.md` dosyasını ve kitini görmez, bağlamı gereksiz büyür. İki repoda birden iş yapacaksan iki ayrı oturum aç.

### `/clear`: bir iş, bir oturum

`/clear` konuşmayı sıfırlar. Kendiliğinden çalışmaz, sen yazarsın.

Ne zaman:

- Bir iş bitti ve ilgisiz başka bir işe geçiyorsun.
- Aynı oturumda saatlerdir çalışıyorsun ve Claude eski şeyleri karıştırmaya başladı.
- `/context` yazdığında bağlamın büyük kısmı dolmuş görünüyor.

Nasıl:

1. İş yarımsa önce "ilerlemeyi `docs/PROGRESS.md` dosyasına yaz" de. Değişiklikleri commit et ya da en azından kaydedildiğinden emin ol.
2. `/clear` yaz.
3. Yeni işi anlat. Claude nerede kaldığını bilir: `docs/PROGRESS.md` dosyasının başı temizlikten sonra da kendiliğinden yeniden gösterilir.

Ne zaman yapma: bir işin ortasındaysan ve Claude'un aklındaki ayrıntı henüz hiçbir dosyaya yazılmadıysa. O durumda `/compact <neye odaklansın>` kullan; konuşmayı özetleyerek küçültür, işi bırakmaz. Örnek: `/compact ödeme dışa aktarma hatası ve denenen çözümler`.

### Claude'un kendiliğinden yaptıkları

Bunlar ekip kurallarında ve `fable-orchestration` içinde yazılı; senin bir şey yapman gerekmez, ama uymadığını görürsen hatırlat:

- **Alt ajana tek iş.** Ana oturum her alt ajana tek bir iş verir. Alt ajan işi bitince rapor edip kapanır; iş büyürse ya da yaklaşık 100 araç çağrısını geçerse durup rapor eder, kalan iş yeni bir alt ajana verilir.
- **Model seçimi.** Arama, okuma ve özet işleri Sonnet'e, toplu veri temizliği Haiku'ya, zor işler Opus'a gider.
- **Kısa çıktı.** Test ve derleme komutları başarıda birkaç satır, hatada ayrıntı basar. Claude bütün bir günlüğü ya da dosyayı ekrana dökmez, gereken kısmı okur.

### Kuralı kim uygulatıyor

Yukarıdaki iki kural artık yalnız yazılı değil; Claude Code'un kendisi uygulatıyor:

- **Modelsiz alt ajan çağrısı reddedilir.** Genel amaçlı bir alt ajan model belirtilmeden çağrılırsa ana oturumun modelinde, yani en pahalısında çalışır. Kitin hook'u bu çağrıyı durdurur ve Claude'a bir kit ajanı ya da açık bir model seçmesini söyler. Ekranda "This Agent call would run on the session model" görürsen olan budur; Claude kendisi düzeltip yeniden çağırır.
- **Her alt ajan dur koşulunu baştan bilir.** "Tek iş, iş büyürse ya da 100 araç çağrısını geçersen dur ve rapor et" metni her alt ajana açılırken verilir; ana oturumun bunu yazmayı unutması bir şey değiştirmez.
- **Kit ajanlarının tavanı vardır.** `core:senior` ve `core:worker` bağlamları 200 bin token'a gelince kendiliğinden özetlenir (`core:bulk` için 100 bin), 150 turda da kesilir. Kesilen ajan rapor yerine bir not döndürür; Claude ona ne bitti ne kaldı diye sorar ve kalan işi yeni bir ajana verir.
- **Ana oturumun özetleme eşiğine kit dokunmaz.** O senin kendi ayarındır; `/autocompact` ile değiştirirsin. Büyük işlerde ana oturumun geniş bağlama ihtiyacı olur; tavan yalnız alt ajanlar içindir.

Neden 200 bin, neden daha yüksek değil: 200 binin üstünde fiyat artmıyor (Haiku hariç, o 100 binin üstünde pahalanır). Pahalı olan, her adımda bütün bağlamın yeniden okunmasıdır; bu yüzden bir koşunun maliyeti uzunluğunun karesiyle büyür. Bir makinede ölçülen: alt ajan yaklaşık 30 binle başlıyor ve adım başına 2 bin büyüyor; 200 binde duran koşuda adım başına ortalama 115 bin, 300 bine çıkan koşuda 165 bin token okunuyor. Yani tavanı 300 bine çekmek aynı işi yaklaşık yüzde 40 pahalı yapar. Büyük repoda çözüm tavanı yükseltmek değil, alt ajana daha iyi bir iş tarifi vermektir: dosya adları ve `docs/architecture.md`, yolunu ararken bağlam harcamasın diye.

### Ölçmek

```bash
bin/usage.py --days 7
```

Son günlerin kullanımını modele, ana oturum ve alt ajan ayrımına, bağlam büyüklüğüne ve projeye göre gösterir. Yalnız kendi makinendeki kayıtları okur, hiçbir yere göndermez. Dolar rakamı liste fiyatıyla bir tahmindir; payları karşılaştırmak ve bir değişikliğin öncesi ile sonrasına bakmak içindir.

### Kitin kendi maliyeti

Kit takılıyken her oturuma yaklaşık 2.200 token eklenir (skill ve ajan adları ile açıklamaları; `claude plugin details` tahmini, bunun yaklaşık 1.200'ü `core`; ayrıca `AGENTS.md` içindeki ekip kuralları yaklaşık 1.400 token). Hook'lar bağlama bir şey eklemez; yalnız alt ajanlara giden dur koşulu yaklaşık 100 token'dır. Buna `docs/PROGRESS.md` dosyasının başı da eklenir (en çok 80 satır ya da 4.000 karakter). Bir skill çalıştığında kendi metni yüklenir: `brainstorming` yaklaşık 5.400, `subagent-driven-development` yaklaşık 7.000 token. Asıl maliyet sürecin kendisidir: tasarım, plan ve alt ajanlı uygulama küçük bir işte gereksiz uzun sürer. Küçük işte süreci atlatmanın nedeni budur.

## Sorun giderme

| Belirti | Bak |
| --- | --- |
| Claude her oturumda kurulumu soruyor | Kurmak istemiyorsan "hiç sorma" de; `.claude/kit-setup-declined` dosyasını oluşturur. Kurduysan `devkit status` içinde "team rules" satırına bak; eski bir kit kurduysa `devkit sync` |
| Skill'ler oturumda görünmüyor | `devkit status`. Paket "not plugged" görünüyorsa repo kite bağlanmamıştır. "on" görünüyorsa `devkit install` çalıştır, klasöre güvendiğinden emin ol, oturumu yeniden aç |
| `Plugin ... not found in marketplace` | Kit bu makinede kayıtlı değil ya da eski. `devkit install`, olmazsa `claude plugin marketplace update devkit` |
| Kit güncellendi ama eski skill çalışıyor | Repoda `devkit update`, sonra yeni oturum aç. Komut yoksa: `claude plugin marketplace update devkit`, ardından `claude plugin update core@devkit --scope project` |
| Claude her küçük işte plan yazıyor | "Bu küçük iş, doğrudan yap" de. Sürekli oluyorsa reponun `AGENTS.md` dosyasında ekip kuralları bölümü var mı bak |
| "This Agent call would run on the session model" | Hata değil; kitin hook'u modelsiz bir alt ajan çağrısını durdurdu. Claude kendisi yeniden çağırır |
| `status` "team rules ... outdated" diyor | `devkit sync`, sonra farka bakıp commit et |
| `devkit: command not found` | `~/.devkit/bin/devkit link` çalıştır; `~/.local/bin` PATH'te değilse kabuk ayarına ekle. Windows'ta kitin `bin` klasörünü PATH'e ekle |
| Bir alt ajan "stopped at its 150-turn limit" notuyla döndü | İş tek ajan için büyüktü. Claude ajana ne bitti ne kaldı diye sorar ve kalanı böler; yapmıyorsa söyle |
| Claude doğrulamadan "bitti" diyor | Reponun `AGENTS.md` dosyasında "Verify" satırı dolu mu bak. Yoksa `/core:repo-setup` çağır |
| Bir oturum saçmaladı, neden bilmek istiyorsun | Claude'a "superpowers bu oturumda neyi yanlış yaptı, incele" de |

## Bilinen sınırlar

- Kit yalnız Claude Code'da çalışır. Codex bu paketleri görmez; Codex yalnız `AGENTS.md` dosyasını okur.
- Skill'lerin devreye girmesi kesin değildir. Model seçer; superpowers bu seçimi güçlü biçimde zorlar ama garanti etmez. Kesin olması gereken kontrol CI'da durur.
- Kit kendiliğinden güncellenmez. Yeni sürümü sen çekersin.
- Kit Windows, macOS ve Linux için yazıldı. Betiğin ve hook'ların testleri üç sistemde de CI'da geçiyor; Claude Code ile uçtan uca oturum yalnız Linux'ta denendi. Windows'ta hook'lar Git for Windows ile gelen `bash`'i kullanır (superpowers ile aynı sarmalayıcı); `bash` bulunamazsa sessizce atlanırlar: kitin geri kalanı çalışır, ama modelsiz alt ajan çağrısı reddedilmez ve dur koşulu yalnız kit ajanlarında kalır.
- Spec ile kodun uyumu bir komutla değil, Claude'un okumasıyla denetlenir (`/core:spec-audit`). Kesin tutması gereken sınır `docs/architecture.md` içinde bir denetim aracına bağlanır ve doğrulama komutuna girer.
- Alt ajan tavanları Claude Code 2.1.296 ve sonrasını ister; eski sürüm bu ayarları yok sayar.
