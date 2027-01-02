# freeAudio — NVDA Eklentisi

freeAudio, ekran okuyucu NVDA için geliştirilmiş, tüm özellikleriyle donanımlı bir internet radyo, podcast, sesli kitap ve yerel müzik kutusu eklentisidir. İnternet radyo istasyonlarını dinlemenin basit bir yolu olarak başlayan bu proje, zamanla eksiksiz ve tam erişilebilir bir dinleme merkezine dönüştü — her ekran, iletişim kutusu ve denetim, hiçbir noktada fare gerektirmeyecek şekilde, en baştan klavye ve ekran okuyucu kullanımı gözetilerek tasarlanmıştır.

## freeAudio Neler Yapabilir

- **İnternet radyosu** — [Radio Browser](https://www.radio-browser.info/) dizinindeki 50.000'i aşkın istasyona göz atın ve arama yapın; sonuçlar TuneIn ve iHeartRadio ile desteklenir. İstasyonları favorilere ekleyin, yeniden sıralayın ve Windows'ta herhangi bir yerden genel bir klavye kısayoluyla doğrudan çalmaya başlayın — bkz. [Radio Browser Dizini](#radio-browser-dizini) ve [Favoriler](#favoriler).
- **Podcastler** — Herhangi bir RSS/Atom akışına abone olun veya Apple'ın podcast dizininde arama yaparak abone olmadan önce bölümleri önizleyin. Oynatma konumu otomatik olarak kaydedilir ve kaldığınız yerden devam eder — bkz. [Podcastler](#podcastler).
- **Sesli kitaplar** — Dört kaynaktan kitap arayın, akış üzerinden dinleyin veya indirin: Boğaziçi Üniversitesi'nin görme engelliler için dijital kütüphanesi [GETEM](https://getem.boun.edu.tr/), gönüllülerin seslendirdiği kamu malı sesli kitap projesi [LibriVox](https://librivox.org/); Project Gutenberg Açık Sesli Kitap Koleksiyonu ve diğer dillerdeki birçok kitabı da içeren [Internet Archive](https://archive.org/) üzerindeki sesli kitaplar. Yalnızca GETEM hesap gerektirir. Çok bölümlü eserlerde otomatik devam etme özelliği vardır — bkz. [Sesli Kitaplar (GETEM, LibriVox, Project Gutenberg ve Internet Archive)](#sesli-kitaplar-getem-librivox-project-gutenberg-ve-internet-archive).
- **Yerel Müzik Kutusu** — Bilgisayarınıza bağlı herhangi bir sürücüdeki ses dosyalarını dosya adına göre arayın veya dosya ve klasörlerden kişisel bir kitaplık oluşturun; çalınan parçalar podcastler ve sesli kitaplarla aynı devam etme, atlama, hız ve perde araçlarına sahip olur — bkz. [Yerel Müzik Kutusu](#yerel-müzik-kutusu).
- **Yer imleri** — Herhangi bir sesli kitap bölümünün, podcast bölümünün veya müzik kutusu parçasının geçerli konumuna yer imi koyun, sonra istediğiniz zaman oraya geri dönün. Bir yer imine metin notu veya kaydedilmiş bir ses notu eklenebilir; oynatma o noktaya geldiğinde not çalınır. İki yer imi arasındaki bölümü tekrar etmek veya ses alıntısı olarak kaydetmek de mümkündür — bkz. [Yer İmleri](#yer-i̇mleri).
- **Kayıt** — Çalan içeriği anında, tek bir şarkıyı başından sonuna kadar, bir istasyondaki her şarkıyı siz durdurana kadar ayrı bir dosyaya kaydedin veya tek seferlik ve tekrarlanan kayıtlar planlayın — tüm bunlar oynatmayı kesintiye uğratmadan yapılır — bkz. [Kayıt](#kayıt).
- **Zaman kaydırma (canlı radyoyu geri sarma)** — Canlı bir istasyonu bir DVR gibi duraklatın ve geri sarın, ardından istediğinizde canlıya tekrar yetişin — bkz. [Zaman Kaydırma (Canlı Radyoyu Geri Sarma)](#zaman-kaydırma-canlı-radyoyu-geri-sarma). Tamponu, istasyon değiştirirken veya durdururken isteğe bağlı olarak kayıt olarak saklayabilirsiniz.
- **Müzik tanıma ve beğenilen şarkılar** — istasyonun hakkında bilgi yayınlamadığı parçaları Shazam tabanlı tanıma ile belirleyin, beğendiğiniz şarkıları bir metin dosyasına kaydedin ve sözlerini bulun — bkz. [Müzik Tanıma](#müzik-tanıma) ve [Beğenilen Şarkılar](#beğenilen-şarkılar).
- **Ses profilleri ve efektler** — Her bir istasyon, podcast, sesli kitap veya müzik kutusu parçası için ayrı ses seviyesi, efekt, EQ ve oynatma hızı ayarları kaydedin; BASS arka ucu üzerinden gerçek zamanlı efektler (Koro, Yankı, EQ güçlendirmeleri ve daha fazlası) uygulayın — bkz. [İstasyon Ses Profili](#i̇stasyon-ses-profili).
- **Perde değişimi (transpose)** — Podcast, sesli kitap ve müzik kutusu parçalarının perdesini, hızını değiştirmeden yukarı veya aşağı kaydırın; eklentiyle birlikte gelen `bass_fx` bileşenini kullanır — bkz. [Perde Değişimi](#perde-değişimi-transpose).
- **Ses yansıtma** — Aynı akışı, hoparlör ve kulaklık gibi iki ses çıkış aygıtına eş zamanlı olarak gönderin — bkz. [Ses Yansıtma](#ses-yansıtma).
- **Sürekli fon modu (Obligato)** — Seçtiğiniz bir favori istasyonu, kendi çıkış aygıtında ve kendi ses seviyesinde, ana medyada ne çalıyor olursa olsun fonda çalın — bkz. [Sürekli Fon Modu](#sürekli-fon-modu-obligato).
- **Zamanlayıcılar** — Favori bir istasyonun belirli bir saatte çalmaya başlamasını veya oynatmanın durmasını planlayın — bkz. [Zamanlayıcı](#zamanlayıcı).
- **Komut katmanı** — Windows'ta her yerden freeAudio'yu, ek tuş basılmadan tek tuşlarla denetleyen isteğe bağlı bir klavye kipi; Winamp tarzı bir oynatma denetimi (`Z` `X` `C` `V` `B`) sunar ve pencereyi açmadan tüm pencere kısayollarını kullanmanızı sağlar — bkz. [Komut Katmanı](#komut-katmanı).
- **Derinlemesine klavye ve braille erişimi** — Her özelliğe tamamen klavyeden ulaşılabilir; Windows'ta her yerden çalışan genel kısayollar (pencereyi açmadan istasyon, bölüm, kitap ve parçalar arasında geçmek için `Ctrl+Win+F3` / `Ctrl+Win+F4` dahil), tek tek favori istasyonlar, müzik kutusu öğeleri ve sesli kitaplar için doğrudan kısayollar ve freeAudio'nun tüm sesli bildirimleri için isteğe bağlı braille çıkışı bulunur.

## Radio Browser Dizini

freeAudio, istasyon kataloğu için [Radio Browser](https://www.radio-browser.info/) açık veritabanını kullanır. Radio Browser; dünya genelinde 50.000'i aşkın internet radyo istasyonunu barındıran, topluluk tarafından yönetilen ücretsiz bir dizindir. Kayıt veya hesap gerektirmez ve API'si herkese açıktır. Her istasyon için adres, ülke, tür, dil ve bit hızı bilgileri mevcuttur; istasyonlar kullanıcı oylarıyla sıralanır. freeAudio bu API'ye Almanya, Hollanda ve Avusturya'da bulunan yansı sunucuları üzerinden bağlanır; bir sunucuya ulaşılamazsa otomatik olarak bir sonrakine geçer.

Tarayıcının hızlı kalması ve her arama veya ülke değişiminde API'ye yük bindirilmemesi için freeAudio, istasyon kataloğunun yerel bir önbelleğini diskte tutar. Bu önbellek arka planda belirli aralıklarla otomatik olarak yenilenir; bu sayede gördüğünüz liste sizin herhangi bir işlem yapmanıza gerek kalmadan genellikle zaten güncel olur. Ayrıca istediğiniz an **İstasyon Listesini Güncelle** düğmesiyle anında yeniden eşitleme başlatabilirsiniz — aşağıdaki [İstasyon Tarayıcısı](#i̇stasyon-tarayıcısı) bölümüne bakın.

## Radio Browser'a İstasyon Ekleme

Aradığınız istasyon Radio Browser dizininde yoksa [https://www.radio-browser.info/add](https://www.radio-browser.info/add) adresinden kendiniz ekleyebilirsiniz. Hesap veya kayıt gerekmez.

Sayfadaki formu doldurun:

- **Akış adresi (Stream URL)** *(zorunlu)* — `.mp3`, `.aac`, `.ogg` gibi bir uzantıyla biten doğrudan ses akışı adresi. Bu, istasyonun web sitesi adresi değil; bir medya oynatıcısına yapıştıracağınız ham akış adresidir. Çoğu istasyon akış adresini web sitesinde veya "Canlı Dinle" bölümünde yayınlar.
- **İstasyon adı** *(zorunlu)* — istasyonun dizinde görünmesini istediğiniz adı.
- **Ana sayfa** — istasyonun web sitesi adresi.
- **Ülke ve dil** — açılır listelerden yayın ülkesini ve dilini seçin.
- **Etiketler** — virgülle ayrılmış tür veya konu etiketleri; örneğin `haber`, `caz`, `klasik`. Arama ve filtreleme için kullanılır.
- **Logo adresi** — varsa istasyon logosunun doğrudan bağlantısı.

Gönderildikten sonra istasyon incelenerek dizine eklenir. Kabul edildikten sonra freeAudio'nun arama sonuçlarında ve ülke listelerinde otomatik olarak görünür; dizin her zaman canlı API'den yenilenir.

## Gereksinimler

- NVDA 2025.1	 veya üzeri
- Windows 10 veya üzeri
- İnternet bağlantısı

## Kurulum

`.nvda-addon` dosyasını indirin, üzerine Enter'a basın ve istendiğinde NVDA'yı yeniden başlatın.

## Klavye Kısayolları

Tüm kısayollar NVDA Menüsü → Tercihler → Girdi Hareketleri → freeAudio bölümünden yeniden atanabilir. Bu kısayollar, odak hangi pencerede olursa olsun her yerden çalışır.

Bu kısayolların bazıları Windows'un kendi kullandığı kısayollarla çakışır. freeAudio'nun kısayolunu yeniden atamadan Windows'un kendi kısayolunu kullanmayı tercih ediyorsanız, tuş kombinasyonundan hemen önce `NVDA+F2` (Sonraki tuşa geç) tuşlarına basın — NVDA bu tek tuş kombinasyonunu freeAudio için yakalamak yerine doğrudan Windows'a gönderir.

| Kısayol | İşlev | Açıklama |
|---|---|---|
| `Ctrl+Win+R` | İstasyon tarayıcısını aç | Tarayıcı penceresi kapalıysa açar, açıksa öne getirir. |
| `Ctrl+Win+F` | Favoriler sekmesini aç | İstasyon Tarayıcısı'nı açar veya geri yükler, Favoriler'i seçer ve istasyon listesine odaklanır. |
| `Ctrl+Win+O` | Podcastler sekmesini aç | İstasyon tarayıcısını (kapalıysa) açar veya öne getirir ve doğrudan **Podcastler** sekmesine geçer. |
| `Ctrl+Win+L` | Sesli Kitaplar sekmesini aç | İstasyon tarayıcısını (kapalıysa) açar veya öne getirir ve doğrudan **Sesli Kitaplar** sekmesine geçer. |
| `Ctrl+Win+U` | Müzik Kutusu sekmesini aç | İstasyon tarayıcısını (kapalıysa) açar veya öne getirir ve doğrudan **Müzik Kutusu** sekmesine, disk arama kutusu odaklanmış olarak geçer. |
| `Ctrl+Win+P` | Duraklat / devam et | Çalan istasyon varsa duraklatır; duraklatılmışsa devam ettirir. Hiçbir şey çalmıyorsa ayarınıza bağlı olarak son istasyonu başlatır veya favoriler listesini açar. Hızlıca iki kez basıldığında seçtiğiniz bir sekmeye doğrudan atlar. Üç kez basıldığında ayarınıza bağlı olarak ayrı bir işlemi tetikleyebilir. Müzik kutusundan kaldırdığınız bir müzik kutusu dosyası ya da klasörü artık devam ettirmek üzere önerilmez. |
| `Ctrl+Win+S` | Durdur | Çalan istasyonu tamamen durdurur ve oynatıcıyı sıfırlar. Ayarlar'daki tampon kaydetme seçeneği açıksa (bkz. [İstasyon Değiştirirken veya Durdururken Tamponu Kaydetme](#i̇stasyon-değiştirirken-veya-durdururken-tamponu-kaydetme)) istasyonun tamponu önce kayıt klasörüne kaydedilir. |
| `Ctrl+Win+→` | Sonraki favori | Favoriler listesindeki bir sonraki istasyona geçer. Liste sonuna gelindiğinde başa döner. |
| `Ctrl+Win+←` | Önceki favori | Favoriler listesindeki bir önceki istasyona geçer. Listenin başındayken sona atlar. |
| `Ctrl+Win+F3` | Önceki öğe | İstasyon Tarayıcısı'ndaki `F3` tuşu, pencere kapalıyken de kullanılabilir. Ne yaptığı, o an çalan şeye bağlıdır: **radyo** — önceki istasyon; **podcast** — önceki bölüm; **sesli kitap** — kitabın önceki bölümü; **müzik kutusu** — klasördeki önceki parça. Bir listenin başındayken başta olduğunuzu bildirir. Hiçbir şey çalmıyorsa tuş değiştirilmeden Windows'a iletilir. Bkz. [Tarayıcı Kapalıyken Öğeleri Atlama](#tarayıcı-kapalıyken-öğeleri-atlama). |
| `Ctrl+Win+F4` | Sonraki öğe | İstasyon Tarayıcısı'ndaki `F4` tuşu, pencere kapalıyken de kullanılabilir: o an çalana göre sonraki istasyon, podcast bölümü, sesli kitap bölümü veya müzik kutusu parçası. |
| `Ctrl+Win+Shift+F3` | Önceki akış / kitap / öğe | İstasyon Tarayıcısı'ndaki `Shift+F3` tuşu, pencere kapalıyken de kullanılabilir: **radyo** — önceki istasyon (`Ctrl+Win+F3` ile aynı); **podcast** — abone olunan önceki podcast; **sesli kitap** — önceki kitap; **müzik kutusu** — önceki müzik kutusu öğesi (dosya ya da klasör). |
| `Ctrl+Win+Shift+F4` | Sonraki akış / kitap / öğe | İstasyon Tarayıcısı'ndaki `Shift+F4` tuşu, pencere kapalıyken de kullanılabilir: o an çalana göre sonraki istasyon, abone olunan podcast, sesli kitap veya müzik kutusu öğesi. |
| `Ctrl+Win+↑` | Ses artır | Ses seviyesini 5 birim artırır; azami 200. |
| `Ctrl+Win+↓` | Ses azalt | Ses seviyesini 5 birim düşürür; asgari 0. |
| `Ctrl+Win+V` | Favorilere ekle / Medyayı İndir | O an çalan istasyonu favoriler listesine ekler veya çalan podcast bölümünü ya da sesli kitabı indirir. İstasyon zaten listedeyse veya medya zaten indirilmişse bildirir. Bir müzik kutusu parçası çalarken uygulanamaz; freeAudio, bu kısayolun yalnızca istasyonlar, podcastler veya sesli kitaplar için olduğunu bildirir. |
| `Ctrl+Win+Shift+K` | Oynatma hızını artır | Bir podcast bölümünün, sesli kitabın veya müzik kutusu parçasının oynatma hızını 0.1x artırır (perde korunarak). Aralık: 0.5x ila 2.0x. |
| `Ctrl+Win+Shift+J` | Oynatma hızını azalt | Bir podcast bölümünün, sesli kitabın veya müzik kutusu parçasının oynatma hızını 0.1x azaltır. |
| `Shift+Win+K` | Perdeyi yükselt | Bir podcast bölümünün, sesli kitabın veya müzik kutusu parçasının perdesini, hızını değiştirmeden bir tam sesin sekizde biri (0.25 yarım ton) adımlarla yükseltir. Aralık: −12.00 ile +12.00 yarım ton. Bkz. [Perde Değişimi](#perde-değişimi-transpose). |
| `Shift+Win+J` | Perdeyi düşür | Perdeyi, hızı değiştirmeden 1/8 tam ses adımlarıyla düşürür. |
| `Ctrl+Win+F12` | Yer imi ekle | Bir sesli kitap bölümünün, podcast bölümünün veya müzik kutusu parçasının geçerli oynatma konumuna yer imi ekler. Canlı radyo istasyonlarında kullanılamaz. Bkz. [Yer İmleri](#yer-i̇mleri). |
| `Ctrl+Win+İ` | İstasyon bilgisi | O an çalan istasyon adını, podcast bölümünü, sesli kitabı veya müzik kutusu parçasını seslendirir. İki kez basıldığında ülke, tür, bit hızı gibi ayrıntıları bir iletişim kutusunda gösterir. Üç kez basıldığında çalan parça bilgisi (ICY meta verisi) varsa panoya kopyalar; yoksa Shazam ile müzik tanıma başlatır. Dört kez basıldığında çalan parça bilgisi (ICY meta verisi) yanlışsa müzik tanıma servisini başlatmaya zorlar. Bir kayıt sürerken adı da duyurulur; her-şarkı kaydı sırasında bu, o anda kaydedilen şarkıdır. |
| `Ctrl+Win+M` | Ses yansıtma | O an çalan akışı veya medyayı eş zamanlı olarak ek bir ses çıkış aygıtına yansıtır. Yansıtmayı durdurmak için tekrar basın. |
| `Ctrl+Win+Shift+M` | Sürekli fon modu (Obligato) | Seçtiğiniz bir favori istasyonu, ana medyada ne çalarsa çalsın, kendi çıkış aygıtında ve kendi ses seviyesinde fonda çalar. İlk basışta istasyon, çıkış aygıtı ve göreli ses seviyesini seçebileceğiniz bir iletişim kutusu açılır. Durdurmak için tekrar basın. |
| `Ctrl+Win+E` | Kayıt (anlık / şarkı / her şarkı) | Geçerli istasyonu kaydetmeye başlamak için bir kez basın; durdurmak için tekrar basın. **İki kez** basarak **geçerli şarkıyı** kaydedin: dosya parçanın adını alır ve parça değiştiğinde kayıt kendiliğinden durur. **Üç kez** basarak siz durdurana kadar **her şarkıyı** kaydedin: her şarkı kendi dosyasına kaydedilir. Bir şarkı veya her-şarkı kaydı sürerken durdurmak için iki kez basın. Oynatma tüm kayıt kiplerinde kesintisiz sürer. Şarkı ve her-şarkı kaydı yalnızca akışın içinde parça başlıkları (ICY meta verisi) gönderen istasyonlarda çalışır; her-şarkı kaydı HLS (`.m3u8`) istasyonlarında çalışmaz. Bkz. [Kayıt](#kayıt). |
| `Ctrl+Win+W` | Kayıt klasörünü aç | Kaydedilen dosyaların bulunduğu klasörü Dosya Gezgini'nde açar. |
| `Ctrl+Win+J` | Zaman kaydırma geri sarma / podcast, sesli kitap ve müzik kutusu'nda geri atlama | Canlı radyoda: 15 saniye geri sarar. İlk basış zaman kaydırma moduna girer; her ek basış freeAudio ayarlarında belirlenen tampon sınırına kadar 15 saniye daha geri gider. Zaman kaydırma tamponunun Ayarlar'dan etkinleştirilmesi gerekir. Podcast, sesli kitap veya müzik kutusu parçasında ise bu tuş dosya içinde atlama yapar ve basış şekline göre ölçeklenir: **basılı tutmak** öncekiyle aynı şekilde tekrar başına 5 saniye geri gider; **tek bir dokunuş** 12 saniye geri sarar; hızlıca **iki dokunuş** 1 dakika geri sarar; **üç veya daha fazla dokunuş** 5 dakika geri sarar. Bir dokunuş dizisinde yalnızca bir atlama gerçekleşir ve bu, ulaşılan dokunuş sayısına göre boyutlandırılır — dokunuşlar toplanmaz. Zaman kaydırma ayarından bağımsız çalışır. |
| `Ctrl+Win+K` | Zaman kaydırma ileri sarma / podcast, sesli kitap ve müzik kutusu'nda ileri atlama | Canlı radyoda: zaman kaydırma modundayken 15 saniye ileri sarar. Canlı yayın kenarına ulaşıldığında oynatma otomatik olarak canlıya döner ve yeniden geri sarılana kadar bu komut işlevsiz kalır. Podcast, sesli kitap veya müzik kutusu parçasında ise bu tuş yukarıdaki `Ctrl+Win+J` ile aynı dokunuş/basılı-tutma ölçeklemesini kullanarak dosya içinde ileri atlar (basılı tutma = tekrar başına 5 saniye; 1 dokunuş = 12 saniye; 2 dokunuş = 1 dakika; 3+ dokunuş = 5 dakika). Zaman kaydırma ayarından bağımsız çalışır. |
| `Ctrl+Win+Alt+J` | Hassas geri sarma (1 saniye) | Küçük düzeltmeler için tam olarak 1 saniye geri sarar. Bir podcast, sesli kitap veya müzik kutusu parçasında dosyada 1 saniye geri gider; canlı radyoda zaman kaydırma tamponunda 1 saniye geri gider (zaman kaydırma tamponu etkin olmalıdır ve ilk basış `Ctrl+Win+J` gibi zaman kaydırma kipine geçirir). Bkz. [Hassas Sarma (1 Saniye)](#hassas-sarma-1-saniye). |
| `Ctrl+Win+Alt+K` | Hassas ileri sarma (1 saniye) | Tam olarak 1 saniye ileri gider. Bir podcast, sesli kitap veya müzik kutusu parçasında dosyada 1 saniye ileri gider; canlı radyoda zaman kaydırma sırasında 1 saniye ileri gider. Bkz. [Hassas Sarma (1 Saniye)](#hassas-sarma-1-saniye). |
| `Ctrl+Win+G` | Zamana git | Bir podcast bölümünde, sesli kitap bölümünde veya müzik kutusu parçasında, gidilecek zamanı yazabileceğiniz küçük bir pencere açar: saat:dakika:saniye (`1:02:03`), dakika:saniye (`23:45`) veya yalnızca saniye (`90`). Alan geçerli konum seçili olarak gelir, böylece doğrudan yazarak yerine yeni zamanı koyabilirsiniz; dosyanın uzunluğu biliniyorsa gösterilir. **Başa git** düğmesi doğrudan dosyanın başına atlar. Atlamak için `Enter` tuşuna basın; NVDA yeni geçen ve kalan süreyi bildirir. Anlaşılamayan ya da dosyanın sonuna eşit veya sonrasında olan bir zaman pencerede açıklanır ve yeniden yazmadan düzeltilebilir. Canlı radyoda kullanılamaz. Bkz. [Belirli Bir Zamana Gitme](#belirli-bir-zamana-gitme). |
| `Ctrl+Win+T` | Zaman kaydırma tamponunu aç/kapat | Zaman kaydırma tamponunu anında etkinleştirir veya devre dışı bırakır; Ayarlar'daki onay kutusunu yansıtır. Devre dışı bırakıldığında zaman kaydırma modundaysa hemen canlıya döner ve arka plan yakalamayı durdurur. Podcast, sesli kitap veya müzik kutusu oynatmasında etkisi yoktur. |
| *(atanmamış)* | Çıkış aygıtı seç | Kullanılabilir ana çıkış aygıtlarının bir listesini isteğe bağlı olarak açar. Liste yalnızca BASS birden fazla fiziksel çıkış aygıtı algıladığında gösterilir. NVDA Menüsü → Tercihler → Girdi Hareketleri → freeAudio bölümünden bir tuş kombinasyonu atanabilir. |
| *(atanmamış)* | Komut katmanını aç / kapat | [Komut Katmanı](#komut-katmanı) kipini açar veya kapatır. Katmanda `Z`, `X`, `C`, `V` ve `B` gibi tek tuşlar oynatmayı denetler. NVDA Menüsü → Tercihler → Girdi Hareketleri → freeAudio bölümünden bir tuş kombinasyonu atanabilir. |
| *(atanmamış)* | Bildirimleri sessize al / aç | Bildirim sessize alma ayarını anlık olarak değiştirir. NVDA Menüsü → Tercihler → Girdi Hareketleri → freeAudio bölümünden bir tuş kombinasyonu atanabilir. |
| *(atanmamış)* | Favori istasyonu doğrudan çal | Favoriler listenizdeki her istasyon, NVDA Menüsü → Tercihler → Girdi Hareketleri → **freeAudio İstasyonları** kategorisinde ayrı bir girdi olarak görünür. Bir istasyona klavye kısayolu atayarak tarayıcıyı açmadan her yerden doğrudan çalmaya başlayabilirsiniz. |
| *(atanmamış)* | Müzik kutusu öğesini doğrudan çal | Müzik Kutusu listenizdeki her dosya veya klasör, NVDA Menüsü → Tercihler → Girdi Hareketleri → **freeAudio Müzik Kutusu** kategorisinde ayrı bir girdi olarak görünür. Bkz. [Müzik Kutusu Öğeleri İçin Doğrudan Klavye Kısayolları](#müzik-kutusu-öğeleri-i̇çin-doğrudan-klavye-kısayolları). |
| *(atanmamış)* | Sesli kitabı doğrudan çal | Sesli Kitaplar kitaplığınızdaki her kitap — GETEM, LibriVox, Project Gutenberg veya Internet Archive'den olsun — NVDA Menüsü → Tercihler → Girdi Hareketleri → **freeAudio Sesli Kitaplar** kategorisinde ayrı bir girdi olarak görünür. Bir kitaba klavye kısayolu atayarak tarayıcıyı açmadan her yerden kaldığınız yerden devam ettirebilirsiniz. Bkz. [Sesli Kitaplar İçin Doğrudan Klavye Kısayolları](#sesli-kitaplar-i̇çin-doğrudan-klavye-kısayolları). |

`Ctrl+Win+→` / `Ctrl+Win+←` yalnızca favoriler listesinde dolaşır; tüm istasyonlar listesinde çalışmaz — o an çalan istasyonun başlatıldığı listede gezinmek için aşağıda anlatılan `Ctrl+Win+F4` / `Ctrl+Win+F3` kullanılır. Tarayıcı penceresinde listeler odaklanmışken sol ve sağ ok tuşları da aynı işlevi görür: bkz. Diyalog İçi Kısayollar.

### Tarayıcı Kapalıyken Öğeleri Atlama

İstasyon Tarayıcısı'nın içinde `F3`, `F4`, `Shift+F3` ve `Shift+F4` tuşları, hangi sekmenin etkin olduğuna göre farklı işler yapar. Bunların genel karşılıkları — `Ctrl+Win+F3`, `Ctrl+Win+F4`, `Ctrl+Win+Shift+F3` ve `Ctrl+Win+Shift+F4` — pencere açık ya da kapalı olsun, Windows'ta her yerden çalışır. Bakılacak bir sekme olmadığından freeAudio, **o an ne çaldığına** göre karar verir:

| Çalan | `Ctrl+Win+F3` / `Ctrl+Win+F4` | `Ctrl+Win+Shift+F3` / `Ctrl+Win+Shift+F4` |
|---|---|---|
| Radyo istasyonu | İstasyonun en son başlatıldığı listede (Tüm İstasyonlar sonuçları veya Favoriler) önceki / sonraki istasyon; uçlarda başa veya sona döner. İstasyon o listede yoksa favoriler listesi kullanılır. | `Shift` olmadan ile aynı. |
| Podcast bölümü | Aynı akışın önceki / sonraki bölümü. | Abone olunan önceki / sonraki podcast. Bir akışı vurgulayacak liste olmadığından, akışın listedeki ilk bölümü çalınır. |
| Sesli kitap | Çalan kitabın önceki / sonraki bölümü (tek dosyalık kitaplarda [30 dakikalık bölümler](#bölümler-ve-kitaplar-arasında-geçiş) hâlinde). | Kitaplığınızdaki önceki / sonraki kitap; en son dinlediğiniz bölümden devam eder. |
| Müzik Kutusu parçası | Çalan klasörün önceki / sonraki parçası. | Müzik Kutusu listesindeki önceki / sonraki öğe; bir klasör en son kaldığı yerden devam eder. |

Bilmeniz gerekenler:

- Hiçbir şey çalmıyorsa tuş kombinasyonu, `Ctrl+Win+→` / `Ctrl+Win+←` gibi, değiştirilmeden Windows'a iletilir.
- Bir listenin başında veya sonunda (başa sarmayan radyo dışında) NVDA başta ya da sonda olduğunuzu bildirir ve hiçbir şey değişmez. Klasörün parçası olarak başlatılmamış bir müzik kutusu parçasının komşusu yoktur, bu yüzden aynısını bildirir.
- **Otomatik geçiş kesintiye uğramaz.** Bir müzik kutusu klasöründe ya da sesli kitapta elle atladıktan sonra da, mevcut parça veya bölüm bittiğinde sonraki kendiliğinden başlar; İstasyon Tarayıcısı açık da olsa kapalı da olsa. Bir klasörün son parçasında "sonraki"ne basmak klasörün kayıtlı konumunu sıfırlamaz.
- **Bir atlama tuşuna art arda birkaç kez basmak adım adım çalışır.** Her basış, önceki basışın vardığı yerden bir öğe daha ileri gider; o öğe henüz çalmaya başlamamış olsa bile. Yalnızca sonuncusu çalınır. Bu, bir komutu tekrarlayan sesli komut veya makro için de geçerlidir; örneğin "sonraki istasyon" komutunun dört kez verilmesi.
- Bir podcast'in bölüm listesi yalnızca geçerli NVDA oturumu boyunca bellekte tutulur. Henüz yüklenmemişse — örneğin NVDA yeni başladıktan hemen sonra — NVDA, İstasyon Tarayıcısı'nı açıp o podcast'i bir kez seçmenizi ister; ondan sonra tuşlar pencere kapalıyken de çalışır.
- İstasyon Tarayıcısı açıksa, klavyeden atlanan bir sesli kitap pencerenin "şu an çalan" kitap ve bölüm bilgisini de günceller; böylece pencerenin kendi otomatik geçişi doğru yerden devam eder.

Diğer tüm freeAudio komutları gibi bunlar da NVDA Menüsü → Tercihler → Girdi Hareketleri → freeAudio bölümünden yeniden atanabilir.

## Komut Katmanı

Komut katmanı, `Ctrl+Win` öneki olmadan düz tuşların Windows'ta her yerden freeAudio'yu denetlediği bir klavye kipidir. Oturup dinlemek için tasarlanmıştır: bir kez açın, işiniz bitene kadar tek tuşları kullanın.

Katmanın varsayılan bir tuş kombinasyonu yoktur. NVDA Menüsü → Tercihler → Girdi Hareketleri → freeAudio bölümünde **freeAudio komut katmanını aç / kapat** komutuna bir kombinasyon atayın. Katman başladığında yükselen, bittiğinde alçalan bir bip sesi duyulur. “Komut katmanı açık/kapalı” bildirimleri **Bildirimleri Sessize Alma** ayarına uyar.

### Katmanın Davranışı

- **Katman açık kalır:** `Z`, `X`, `C`, `V`, ok tuşları veya ses tuşları gibi oynatma komutlarını kullandığınız sürece açık kalır; bunlara istediğiniz kadar basabilirsiniz.
- **Katman kendini kapatır:** bir komut yeni bir pencere, seçici veya klasör açtığında, yeni pencere klavyeyi normal şekilde alsın diye kapanır. Bunlar `R`, `F`, `L`, `O`, `U`, `W`, `G`, `Enter`, `F1`, `F9`, `F11`, `Ctrl+P`, `Ctrl+M` ve `Shift+M` tuşlarıdır. `Esc` de katmanı kapatır.
- **Katmanın kullanmadığı her tuş** katmanı kapatır ve ardından normal işlevini yapar: bir harf yazılır, `Alt+Tab` pencere değiştirir, bir NVDA komutu çalışır vb. Katman hiçbir tuşu yutmaz.
- **Üç şey katmanı açık bırakır:** tek başına basılan değiştirici tuşlar (böylece `Shift+V` gibi kombinasyonlar çalışır), her zamanki gibi çalışan sistem ses ve medya tuşları (sesi artır, sesi azalt, sessiz, oynat/duraklat, durdur, sonraki ve önceki) ve `NVDA+F12`; böylece katmandan çıkmadan saati ve tarihi duyabilirsiniz (tarih için iki kez basın).
- **Katmana atadığınız tuş** düz bir tuş olsa bile her zaman çalışır; böylece katmanı kapatmak için de onu kullanabilirsiniz.
- NVDA'nın Girdi Yardımı açıkken katman devre dışı kalır, böylece tuşları normal şekilde keşfedebilirsiniz.
- Komut katmanındaki tüm `Numpad` kısayolları NumLock açık da olsa kapalı da olsa aynı çalışır. NumLock kapalıyken sayı tuş takımı `Home`, `End`, `Insert` veya `Page Up` gibi gezinme tuşları gönderse bile bu tuşlar kendi komutlarını korur. Tek istisna, [Numara ile Öğe Oynatma](#numara-ile-öğe-oynatma) bölümünde anlatılan, `NumLock` ile başlatılan sayı girişidir.

### Oynatma Tuşları (Winamp Tarzı)

| Tuş | İşlev |
|---|---|
| `Z` veya `Numpad4` | Önceki öğe (`Ctrl+Win+F3` ile aynı) |
| `X` | Baştan oynat: podcast bölümü, sesli kitap bölümü veya müzik kutusu parçası çalıyor, duraklatılmış ya da durdurulmuş olsun baştan başlar. Başlangıcı olmayan radyoda ise duraklatılmışsa devam eder, durdurulmuşsa son istasyonu başlatır, aksi halde “Zaten çalınıyor” der. |
| `C`, `Boşluk` veya `Numpad0` | Duraklat / devam et (`Ctrl+Win+P` ile aynı) |
| `V` | Yalnızca çalan öğeyi durdur: kayıtlar sürer, soru sorulmaz, hiçbir şey duyurulmaz ve çaldığınız liste korunur. Bkz. [V ile Durdurduktan Sonra](#v-ile-durdurduktan-sonra). |
| `Shift+V` | `V` gibi, sesi kısarak durdur: ses yaklaşık iki saniyede sessizliğe iner, oynatma durur ve ses eski düzeyine döner |
| `B` veya `Numpad6` | Sonraki öğe (`Ctrl+Win+F4` ile aynı) |
| `Numpad1` / `Numpad3` | Çalmakta olan listede (istasyonlar, podcast bölümleri, sesli kitap bölümleri veya müzik kutusu parçaları) 10 öğe geri / ileri atlar. Atlama ilk ya da son öğede durur ve bunu söyler. |
| `←` / `→` | Geri / ileri sar (`Ctrl+Win+J` / `Ctrl+Win+K` ile aynı) |
| `Alt+←` / `Alt+→` veya `Numpad/` / `Numpad*` | Geri / ileri ince sarma, 1 saniye |
| `Ctrl+←` / `Ctrl+→` | Önceki / sonraki öğe (`F3` / `F4` ile aynı) |
| `Shift+←` / `Shift+→` | Perdeyi azalt / artır (`Shift+Win+J` / `K` ile aynı) |
| `Page Up` / `Page Down` | Oynatma hızını artır / azalt (`Ctrl+Win+Shift+K` / `J` ile aynı) |
| `↑` / `↓` veya `Numpad8` / `Numpad2` | Sesi artır / azalt |

### V ile Durdurduktan Sonra

`V` ve `Shift+V` yalnızca çalanı durdurur. freeAudio'yu tamamen durduran, etkin kayıtlar için ne yapılacağını soran ve çaldığınız listeyi unutan `F8` (ve `Ctrl+Win+S`) tuşundan farklı olarak diğer her şeyi olduğu gibi bırakırlar. Durdurulan öğe geçerli öğe olarak kalır; bu yüzden sonraki `X` basışı onu baştan çalar ve `Z`, `B`, `S`, `D`, `Numpad4` / `Numpad6`, `Numpad7` / `Numpad9`, `F3` / `F4`, `Shift+F3` / `Shift+F4`, yazılan numaralar, `Home` / `End` ve `Alt+1` - `Alt+5` ondan itibaren çalışır: önceki veya sonraki bölüm, kitap, kitap bölümü, parça, akış ya da istasyon başlatılır. Bu durum başka bir şey çalınana kadar sürer.

Durdurulmuş bir öğede sarma yapılamaz. Duraklatma ve sürdürme, öğenin kaldığı yerden devam eden `C`, `Boşluk` ve `Numpad0` tuşlarındadır.

### Numara ile Öğe Oynatma

Rakam tuşlarıyla (`1` ile `0`; harflerin üstündeki sıra, sayı tuş takımı değil) bir numara yazın. NVDA yazdığınız her rakamı söyler; kısa bir beklemeden sonra bu numaralı öğe çalınır, sayım 1'den başlar. Numaranın hangi listede sayıldığı, `Numpad1` / `Numpad3` gibi, çalmakta olana bağlıdır: **radyo** — başlatıldığı istasyon listesi; **podcast** — akışta numaralandırıldığı şekliyle bu numaralı bölüm (bölümleri numaralandırılmamış bir akışta listedeki sıra); **sesli kitap** — çalan kitabın bölümleri (bkz. [Bölümler ve Kitaplar Arasında Geçiş](#bölümler-ve-kitaplar-arasında-geçiş)); **müzik kutusu** — klasörün parçaları. Örneğin bir podcast çalarken `1` `2` yazmak 12. bölümü çalar. Olmayan bir numara duyurulur (“12 öğesi yok” ya da podcast için “12 nolu bölüm yok”) ve hiçbir şey değişmez. Bunun yerine grup düzeyinde bir öğe seçmek için sayı satırındaki bir rakamı yazarken `Shift` tuşunu basılı tutun veya aşağıda anlatıldığı gibi `Shift` tuşuna dokunun: bir **podcast** çalarken abone olunan podcast'in numarası (ilk listelenen bölümü çalınır); **müzik kutusunda** ana müzik kutusu listesindeki bir girişin numarası (klasör en son kaldığınız yerden devam eder); bir **sesli kitapta** kitaplığınızdaki bir kitabın numarası. Radyoda grup olmadığından `Shift` orada fark yaratmaz. En fazla beş rakam yazılabilir; bekleme bitmeden katmanı kapatmak numarayı iptal eder.

**Sayı tuş takımıyla yazma:** `NumLock` tuşuna basın, NVDA “Sayı girişi” der. Ardından `Numpad0` - `Numpad9` rakamları (NumLock kapalıyken `Insert` 0 sayılır), numara çalınana kadar sayı satırı gibi numara yazar. `NumLock` tuşuna yeniden basmak, `Esc` veya katmanı kapatmak girişi çalmadan bitirir; yaklaşık dört saniye rakam yazılmazsa da kendiliğinden biter, böylece sayı tuşları rakam modunda takılı kalmaz. `NumLock` tuşu katmandayken Windows'a ulaşmaz; bu yüzden gerçek NumLock durumu değişmez ve NVDA'nın “NumLock açık / kapalı” duyurusu burada bastırılır.

**Shift'e dokunarak grup numarası:** sayı tuş takımında veya sayı satırında numara yazılırken `Shift` tuşunu tek başına basıp bırakmak, öğe numarası ile grup numarası arasında geçiş yapar; kısa bir bip (grup için tiz, öğe için pes) ve “Grup numarası” ya da “Öğe numarası” duyulur. `Shift+4` gibi başka bir tuşla birlikte kullanılan `Shift` yalnızca değiştiricidir ve hiçbir şeyi değiştirmez.

### Home ve End ya da Numpad Eksi ve Artı ile Öğe Türünü Değiştirme

`End` / `Numpad+` ve `Home` / `Numpad-` freeAudio'nun çaldığı öğe türleri arasında ileri ve geri gider: **Tüm İstasyonlar**, **Favoriler**, **Podcastler**, **Sesli Kitaplar** ve **Müzik Kutusu**; uçlarda başa veya sona sarar. Her adım, o listedeki öğe sayısıyla duyurulur; örneğin “Podcastler, 8 öğe” (tek öğe için “Podcastler, 1 öğe”). Bir türün üzerinden geçmek hiçbir şey çalmaz: son basıştan yaklaşık bir saniye sonra, üzerinde durduğunuz tür başlar. `Alt+1` - `Alt+5` aynı sırayla bu türlerden birine doğrudan gider: `Alt+1` Tüm İstasyonlar, `Alt+2` Favoriler, `Alt+3` Podcastler, `Alt+4` Sesli Kitaplar ve `Alt+5` Müzik Kutusu. Zaten çalmakta olan türün tuşuna basmak yalnızca öğe sayısını duyurur. Böylece İstasyon Tarayıcısı'nı açmadan radyodan bir podcast'e veya sesli kitaba geçebilirsiniz; diğer tüm katman tuşları (`Z`, `B`, `S`, `D`, numaralar, `Numpad1` / `Numpad3`) da yeni türde çalışır.

- **Ne başlar:** bu NVDA oturumunda o türden en son çaldığınız öğe. Yoksa listesinin ilk öğesi: İstasyon Tarayıcısı'nın istasyon listesindeki ilk istasyon (liste boşsa önce pencerede arama yapın), geçerli kategorideki ilk favori, abone olunan ilk podcast'in listelenen ilk bölümü, kitaplığınızdaki ilk sesli kitap veya ilk müzik kutusu girişi. Podcast bölümleri, sesli kitaplar ve müzik kutusu klasörleri her yerde olduğu gibi kaldığınız yerden devam eder. Abone olunan bir podcast'in bölümleri ancak bu oturumda getirildikten sonra bulunur (pencere bunu Podcastler sekmesi açılırken yapar); bu yüzden henüz bölümü yoksa freeAudio önce onu arka planda yeniler (“Akış yenileniyor: …”) ve ardından çalar. Aynı durum podcast'ler için `Shift` ile yazılan numaralar için de geçerlidir.
- **Adımlama çalmakta olan öğeden başlar:** bir favori çalıyorsa `End` Podcastler'e gider. Hiçbir şey çalmıyorsa `End` Tüm İstasyonlar'a, `Home` Müzik Kutusu'na gider.
- İkinci saniye dolmadan katmanı kapatmak geçişi iptal eder.

### İstasyon Tarayıcısı Penceresindeki Tuşlar

Bunlar, İstasyon Tarayıcısı kısayollarının komut katmanındaki karşılıklarıdır. Etkin bir liste olmadan çalmakta olan öğe üzerinde işlem yaparlar; podcast'lerde `Shift+F3` / `Shift+F4` ve `Numpad7` / `Numpad9` akışları değiştirip ilk bölümü başlatır, yüklenmemiş bir akışı gerekirse yeniler. Pencere bu oturumda hiç açılmadıysa freeAudio onu göstermeden arka planda hazırlar.

| Tuş | İşlev |
|---|---|
| `F1` | Yardımı açar |
| `F2` | Çalmakta olanı duyurur |
| `F3` / `F4` | Önceki / sonraki öğe |
| `Shift+F3` / `Shift+F4` | Önceki / sonraki akış, kitap veya giriş. Podcast'lerde yeni akışın ilk bölümünü başlatır; bölüm listesi yüklenmemişse önce yeniler. |
| `F5` / `F6` | Sesi azalt / artır |
| `F7` | Duraklat / devam et |
| `F8` | freeAudio'yu `Ctrl+Win+S` gibi tamamen durdur (yalnızca çalan öğeyi durdurmak için `V` kullanın) |
| `Enter` veya `Numpad Enter` | İstasyon Tarayıcısı'nı etkin listenin sekmesinde aç: `Home` / `End` veya `Alt+1` - `Alt+5` ile seçilen tür, yoksa çalmakta olan tür, o da yoksa Tüm İstasyonlar. Çalan öğe o listedeyse klavye odağı onun üzerine gelir. |
| `F9` | Favoriler sekmesini açar (bir favorinin yeniden adlandırılması pencerede yapılır) |
| `F11` | Çıkış aygıtını seçer |
| `F12` | Yer imi ekler |
| `Ctrl+E` | Ekolayzeri açar veya kapatır |
| `Ctrl+P` | Bir ekolayzer hazır ayarı seçer |
| `Ctrl+1` ile `Ctrl+0` | On ses efektini açıp kapatır; bkz. [Efekt Kısayolları](#efekt-kısayolları) |

### Ctrl+Win Kısayollarından Gelen Tuşlar

| Tuş | Şununla aynı | İşlev |
|---|---|---|
| `R` | `Ctrl+Win+R` | İstasyon tarayıcısını açar |
| `F` | `Ctrl+Win+F` | Favoriler sekmesini açar |
| `O` | `Ctrl+Win+O` | Podcastler sekmesini açar |
| `L` | `Ctrl+Win+L` | Sesli Kitaplar sekmesini açar |
| `U` | `Ctrl+Win+U` | Müzik Kutusu sekmesini açar |
| `W` | `Ctrl+Win+W` | Kayıtlar klasörünü açar |
| `E` | `Ctrl+Win+E` | Kayıt |
| `T` | `Ctrl+Win+T` | Zaman kaydırma arabelleğini açar / kapatır |
| `I` veya `Numpad5` | `Ctrl+Win+I` | İstasyon bilgisi; art arda basışlar aynı ayrıntıları, kopyalama ve tanıma eylemlerini verir |
| `P` | `Ctrl+Win+P` | Duraklat / devam et |
| `G` | `Ctrl+Win+G` | Zamana git |
| `J` / `K` | `Ctrl+Win+J` / `K` | Geri / ileri sar |
| `Alt+J` / `Alt+K` | `Ctrl+Win+Alt+J` / `K` | İnce geri / ileri sarma (1 saniye) |
| `Shift+J` / `Shift+K` | `Ctrl+Win+Shift+J` / `K` | Oynatma hızını azalt / artır |
| `Ctrl+J` / `Ctrl+K` | `Shift+Win+J` / `K` | Perdeyi azalt / artır |
| `S` / `D` veya `Numpad7` / `Numpad9` | `Ctrl+Win+Shift+F3` / `F4` | Önceki / sonraki akış, kitap veya giriş; penceredeki `Shift+F3` / `Shift+F4` gibi |
| `Ctrl+Page Up` / `Ctrl+Page Down` | `Ctrl+Win+Page Up` / `Page Down` | Önceki / sonraki favori kategorisi |

`F2`, `I` / `Numpad5` veya `P` tuşuna art arda iki kez basmak, normal kısayolda çift basışın yaptığını yapar ve katman ikinci basışta kendini kapatır. Kısa süre içinde gelen üçüncü bir basış yine aynı çoklu basışın parçası sayılır (örneğin `Ctrl+Win+P` üç kez basıldığında).

### Ek Tuşlar

| Tuş | İşlev |
|---|---|
| `M` | Sesi kapatır / açar. Kayıtlı ses ayarı değişmez. |
| `N` | freeAudio bildirimlerini sessize alır / açar (bkz. [Bildirimleri Sessize Alma](#bildirimleri-sessize-alma)) |
| `A` | Favorilere ekler ya da çalan podcast bölümünü veya sesli kitabı indirir (`Ctrl+Win+V` ile aynı) |
| `Q` | İstasyon parça bilgisi gönderse bile Shazam müzik tanımasını hemen başlatır (`Ctrl+Win+I` tuşuna dört kez basmakla aynı); bkz. [Müzik Tanıma](#müzik-tanıma) |
| `Ctrl+M` | Ses yansıtma (`Ctrl+Win+M` ile aynı) |
| `Shift+M` | Sürekli fon modu (`Ctrl+Win+Shift+M` ile aynı) |

## İstasyon Tarayıcısı

freeAudio ayrıca NVDA Araçlar menüsüne **freeAudio** adlı bir alt menü ekler. Bu alt menüden İstasyon Tarayıcısı'nı ve freeAudio Ayarları'nı doğrudan açabilirsiniz.

`Ctrl+Win+R` ile açılan pencerede dokuz sekme bulunur: Tüm İstasyonlar, Favoriler, Kayıt, Zamanlayıcı, Beğenilen Şarkılar, Podcastler, Sesli Kitaplar, Müzik Kutusu ve Ekolayzer. Sekmeler arasında `Ctrl+Tab` ile veya `Alt+1` ile `Alt+9` arasındaki tuşlarla dolaşılabilir; kısayollar Ekolayzer dahil her sekmede çalışır. Podcastler, Sesli Kitaplar ve Müzik Kutusu sekmeleri **Modüller** ayarıyla kapatılabilir (bkz. [Ayarlar](#ayarlar)); kapatılan sekmeler gösterilmez ve onlardan sonraki sekmelerin numarası bir azalır.

Tüm İstasyonlar sekmesi açıldığında Radio Browser'dan en çok oylanan 1000 istasyon otomatik olarak yüklenir. Ülke açılır listesinden bir ülke seçildiğinde liste o ülkenin istasyonlarıyla güncellenir. Arama alanına harf girilmesi anlık olarak Radio Browser'ın tamamında ad, ülke ve tür üzerinden eş zamanlı arama yapar.

Arama yapıldığında, Radio Browser sonuçlarına TuneIn ve iHeartRadio'dan (mevcut olduklarında) istasyonlar da eklenir. Bu harici kaynaklar arka planda taranır ve sonuçları listeye otomatik olarak eklenir; böylece herhangi bir ek işlem yapmadan daha fazla istasyona erişebilirsiniz.

Filtrelerin yanındaki **Sırala** listesi üç sıralama sunar: alfabetik, puana (oya) göre ve **En iyi eşleşme**. En iyi eşleşme, adı arama metnine eşit olan istasyonları, ardından arama metniyle başlayan adları, sonra arama metniyle başlayan bir sözcük içeren adları ve geri kalanı alfabetik sırayla en başa koyar. freeAudio, seçtiğiniz sıralamayı pencereyi bir sonraki açışınız için hatırlar. Aramadan sonra ilk istasyon zaten seçilidir; böylece arama alanından `Tab`, ardından `Enter` tuşuna basarak onu çalabilirsiniz. Durum satırı kaç istasyon bulunduğunu duyurur.

Tarayıcı penceresinin alt kısmında sekmelerin dışında yer alan **Çıkış Cihazı** açılır listesi, o an BASS tarafından tanınan ses çıkış aygıtlarını listeler. Listeden bir aygıt seçildiğinde ses çıkışı anında o aygıta yönlendirilir ve seçim kalıcı olarak kaydedilir; bir sonraki oturumda aynı aygıt otomatik olarak kullanılır. Seçili aygıt sisteme bağlı değilse otomatik olarak sistem varsayılanına dönülür. İstasyon Tarayıcısı içindeyken herhangi bir yerden `F11` tuşuna basarak daha basit, isteğe bağlı bir aygıt seçicisi açabilirsiniz. Bu seçici otomatik olarak gösterilmez; yalnızca BASS birden fazla fiziksel çıkış aygıtı algıladığında açılır. Yalnızca bir aygıt varsa seçim yapmaya gerek yoktur ve freeAudio sistem varsayılan çıkışını kullanır.

Aynı bölümde yer alan **Ses Seviyesi** (0–200) ve **Efektler** denetimleri, pencere açıkken anlık olarak ayarlanabilir. Efektler listesinden Koro, Kompresör, Distorsiyon, Eko, Flanger, Gargara, Yankı, Tuhaf ile EQ: Bas Güçlendirme, EQ: Tiz Güçlendirme ve EQ: Vokal Güçlendirme seçenekleri aynı anda birden fazla seçilerek etkinleştirilebilir; değişiklikler çalan akışa anında uygulanır. Her efekt, klavyeden elinizi kaldırmadan `Ctrl+1` ile `Ctrl+0` arasındaki kısayollarla da anında açılıp kapatılabilir — aşağıdaki [Efekt Kısayolları](#efekt-kısayolları) bölümüne bakın.

EQ efektlerinden biri veya birkaçı etkinleştirildiğinde, her aktif band için bir **kazanç denetimi** otomatik olarak görünür. Kazanç −15 dB ile +15 dB arasında ayarlanabilir; varsayılan değerler Bas +9 dB, Tiz +9 dB ve Vokal +6 dB'dir. Kazanç denetimleri yalnızca işaretli EQ bandları için gösterilir, efekt kapatıldığında otomatik olarak gizlenir. Kazanç değerleri genel olarak kaydedilir ve bir sonraki oturumda geri yüklenir.

Pencerenin alt kısmında ayrıca **Çal/Duraklat** düğmesi bulunur. Herhangi bir istasyon çalmıyorsa seçili istasyonu başlatır; bir istasyon çalıyorsa oynatmayı duraklatır.

**İstasyon Listesini Güncelle** düğmesi, periyodik arka plan güncellemesini beklemek yerine yerel istasyon kataloğunu Radio Browser API'siyle anında yeniden eşitler. Güncelleme sürerken düğme devre dışı kalır ve NVDA bir güncellemenin sürmekte olduğunu bildirir; mevcut güncelleme tamamlanmadan düğmeye tekrar basarsanız NVDA zaten bir güncellemenin sürmekte olduğunu söyler. Güncelleme tamamlandığında NVDA istasyon listesinin güncellendiğini bildirir ve o an ekranda gösterilen arama sonuçları veya ülke listesi, yeni verileri yansıtacak şekilde otomatik olarak yenilenir.

Listede bir istasyon üzerinde `Alt+Enter` tuşuna basmak (ya da içerik menüsünden **İstasyon Ayrıntıları**'nı seçmek) o istasyona ait ülke, dil, tür, format, bit hızı, web sitesi ve akış adresi gibi bilgileri ayrı bir iletişim kutusunda gösterir. İletişim kutusunda her alan ayrı bir salt-okunur metin kutusunda yer alır; Tab tuşuyla alanlar arasında gezinilebilir ve **Tümünü panoya kopyala** düğmesiyle tüm bilgiler tek seferde panoya alınabilir. Bu, hem Tüm İstasyonlar hem de Favoriler sekmesinde bulunur. Pencerede ayrıca istasyonun o anda yayınladığı parçayı gösteren bir **Şimdi çalıyor** alanı bulunur; istasyon çalmıyorsa freeAudio yayınını arka planda kısaca denetler ve yanıtı alınca alanı doldurur.

### İstasyon Bağlam Menüsü

Tüm İstasyonlar veya Favoriler listesinde bir istasyona sağ tıklayarak ya da istasyonu seçip Uygulamalar tuşuna veya `Shift+F10`'a basarak hızlı eylemler içeren bir bağlam menüsü açabilirsiniz:

- **İstasyon Ayrıntıları** — yukarıda açıklanan istasyon listesindeki `Alt+Enter` ile aynıdır.
- **Favorilere Ekle** *(Tüm İstasyonlar sekmesi)* / **İstasyonu Sil** *(Favoriler sekmesi)*.
- **İstasyonu Yeniden Adlandır** *(Favoriler sekmesi)* — `F9` ile aynıdır.
- **Ses Profilini bu İstasyon için Kaydet** / **Ses Profilini sil** *(Favoriler sekmesi)* — bkz. [İstasyon Ses Profili](#i̇stasyon-ses-profili).
- **URL'yi Test Et** — seçili istasyonun akışının, oynatmayı başlatmadan şu an erişilebilir olup olmadığını denetler ve sonucu (erişilebilir ya da HTTP hatası veya ağ zaman aşımı gibi başarısızlık nedeni) seslendirir.

Yalnızca geçerli sekme ve seçim için geçerli olan öğeler gösterilir; geçerli olmayan girişler (örneğin favori olmayan bir istasyonda İstasyonu Sil) menüde yer almaz.

### Diyalog İçi Kısayollar

Aşağıdaki tuşlar yalnızca İstasyon Tarayıcısı penceresi etkinken çalışır.

#### F Tuşları

| Kısayol | İşlev | Açıklama |
|---|---|---|
| `F1` | Yardım kılavuzu | Eklentinin yardım dosyasını varsayılan tarayıcıda açar. Önce etkin NVDA diline ait kılavuz aranır; yoksa varsayılan kılavuz açılır. |
| `F2` | Ne çalıyor | Çalan istasyonu ve parça adını seslendirir. İki kez basıldığında ülke, tür, bit hızı gibi ayrıntıları bir iletişim kutusunda gösterir. Üç kez basıldığında çalan parça bilgisi (ICY meta verisi) varsa panoya kopyalar; yoksa Shazam ile müzik tanıma başlatır. Dört kez basıldığında çalan parça bilgisi (ICY meta verisi) yanlışsa müzik tanıma servisini başlatmaya zorlar. Bir kayıt sürerken adı da duyurulur. |
| `F3` | Önceki öğe | Tüm İstasyonlar veya Favoriler sekmesinde bir önceki istasyona geçer ve hemen çalmaya başlar. Podcastler sekmesinde bölüm listesindeki bir önceki bölüme geçer ve çalar. Sesli Kitaplar sekmesinde kitabın bir önceki bölümüne geçer ve çalar. Müzik Kutusu sekmesinde seçili müzik kutusu öğesindeki bir önceki parçaya geçer ve çalar; bir klasörde sonraki parçalar kendiliğinden başlamaya devam eder. Genel karşılığı `Ctrl+Win+F3`'tür — bkz. [Tarayıcı Kapalıyken Öğeleri Atlama](#tarayıcı-kapalıyken-öğeleri-atlama). |
| `F4` | Sonraki öğe | Tüm İstasyonlar veya Favoriler sekmesinde bir sonraki istasyona geçer ve hemen çalmaya başlar. Podcastler sekmesinde bir sonraki bölüme geçer ve çalar. Sesli Kitaplar sekmesinde kitabın bir sonraki bölümüne geçer ve çalar. Müzik Kutusu sekmesinde bir sonraki parçaya geçer ve çalar; bir klasörde sonraki parçalar kendiliğinden başlamaya devam eder. Genel karşılığı `Ctrl+Win+F4`'tür. |
| `Shift+F3` | Önceki akış / kitap / öğe | Podcastler sekmesinde: abonelikler listesinde bir üst akışa geçer. Sesli Kitaplar sekmesinde: bir önceki kitaba geçer ve çalar. Müzik Kutusu sekmesinde: ana listede bir üst müzik kutusu öğesine (dosya ya da klasör) geçer. Genel karşılığı `Ctrl+Win+Shift+F3`'tür ve öğeyi ayrıca çalar. |
| `Shift+F4` | Sonraki akış / kitap / öğe | Podcastler sekmesinde: abonelikler listesinde bir alt akışa geçer. Sesli Kitaplar sekmesinde: bir sonraki kitaba geçer ve çalar. Müzik Kutusu sekmesinde: ana listede bir alt müzik kutusu öğesine geçer. Genel karşılığı `Ctrl+Win+Shift+F4`'tür ve öğeyi ayrıca çalar. |
| `F5` | Ses azalt | Ses seviyesini 5 birim düşürür (asgari 0). |
| `F6` | Ses artır | Ses seviyesini 5 birim artırır (azami 200). |
| `F7` | Duraklat / devam et | Çalan istasyon varsa duraklatır; duraklatılmışsa ve medya yüklüyse oynatmayı sürdürür. |
| `F8` | Durdur | Çalan istasyonu tamamen durdurur ve oynatıcıyı sıfırlar. |
| `F9` | Yeniden adlandır | Favoriler sekmesinde odaklanan istasyonun yeniden adlandırılabilmesi için bir iletişim kutusu açar. |
| `F11` | Çıkış aygıtı seç | BASS birden fazla fiziksel çıkış aygıtı algıladığında ana çıkış aygıtı seçicisini açar. Geçerli aygıt önceden seçili gelir; Enter tuşu seçimi uygular ve kaydeder. |
| `F12` | Yer imi ekle | Bir sesli kitap bölümünün, podcast bölümünün veya müzik kutusu parçasının geçerli oynatma konumuna yer imi ekler — `Ctrl+Win+F12` komutunun pencere içindeki karşılığıdır. Bkz. [Yer İmleri](#yer-i̇mleri). |

#### Liste ve Gezinme Kısayolları

| Kısayol | İşlev | Açıklama |
|---|---|---|
| `→` | Sonraki öğe / İleri atla | Bir istasyon listesinde (Tüm İstasyonlar / Favoriler) bir sonraki istasyona geçer ve hemen çalar; liste sonunda başa döner. Podcastler, Sesli Kitaplar veya Müzik Kutusu öğe listelerinde, bir şey yüklenmiş ve çalıyorken bunun yerine ileri atlar — genel `Ctrl+Win+K` komutuyla aynıdır (yukarıdaki Kademeli atlama bölümüne bakın). Özellikle Podcastler bölüm listesinde, henüz hiçbir şey yüklenmemişse bir sonraki bölüme geçip çalmaya geri döner. Bu, bu listelerin altındaki yer imi listelerinde de geçerlidir (bkz. [Yer İmleri](#yer-i̇mleri)). |
| `←` | Önceki öğe / Geri atla | Bir istasyon listesinde bir önceki istasyona geçer ve çalar; başındayken sona atlar. Podcastler, Sesli Kitaplar veya Müzik Kutusu öğe listelerinde, bir şey yüklenmiş ve çalıyorken bunun yerine geri atlar — genel `Ctrl+Win+J` komutuyla aynıdır. Podcastler bölüm listesinde, henüz hiçbir şey yüklenmemişse bir önceki bölüme geçip çalmaya geri döner. Bu, bu listelerin altındaki yer imi listelerinde de geçerlidir (bkz. [Yer İmleri](#yer-i̇mleri)). |
| `Shift+→` | Perdeyi yükselt | Podcastler, Sesli Kitaplar veya Müzik Kutusu öğe listelerinde: çalmakta olan içeriğin perdesini bir adım (0.25 yarım ton) yükseltir; genel `Shift+Win+K` komutuyla aynıdır. Bu, bu listelerin altındaki yer imi listelerinde de geçerlidir (bkz. [Yer İmleri](#yer-i̇mleri)). |
| `Shift+←` | Perdeyi düşür | Podcastler, Sesli Kitaplar veya Müzik Kutusu öğe listelerinde: çalmakta olan içeriğin perdesini bir adım (0.25 yarım ton) düşürür; genel `Shift+Win+J` komutuyla aynıdır. Bu, bu listelerin altındaki yer imi listelerinde de geçerlidir (bkz. [Yer İmleri](#yer-i̇mleri)). |
| `Page Up` | Oynatma hızını artır | Podcastler, Sesli Kitaplar veya Müzik Kutusu öğe listelerinde: oynatma hızını artırır; genel `Ctrl+Win+Shift+K` komutuyla aynıdır. Bu, bu listelerin altındaki yer imi listelerinde de geçerlidir (bkz. [Yer İmleri](#yer-i̇mleri)). |
| `Page Down` | Oynatma hızını azalt | Podcastler, Sesli Kitaplar veya Müzik Kutusu öğe listelerinde: oynatma hızını azaltır; genel `Ctrl+Win+Shift+J` komutuyla aynıdır. Bu, bu listelerin altındaki yer imi listelerinde de geçerlidir (bkz. [Yer İmleri](#yer-i̇mleri)). |
| `Alt+→` | Hassas ileri sarma (1 saniye) | İstasyon Tarayıcısı'nın herhangi bir sekmesinde, bir şey yüklüyken: genel `Ctrl+Win+Alt+K` komutu gibi tam olarak 1 saniye ileri sarar. Bkz. [Hassas Sarma (1 Saniye)](#hassas-sarma-1-saniye). |
| `Alt+←` | Hassas geri sarma (1 saniye) | İstasyon Tarayıcısı'nın herhangi bir sekmesinde, bir şey yüklüyken: genel `Ctrl+Win+Alt+J` komutu gibi tam olarak 1 saniye geri sarar. |
| `Ctrl+→` | Sonraki bölüm / parça | Podcastler sekmesinde: bir sonraki bölüme geçer ve çalar. Sesli Kitaplar sekmesinde (kitaplık veya yer imi listesi odaklanmışken): kitabın bir sonraki bölümüne geçer. Müzik Kutusu sekmesinde (ana liste ya da parça listesi odaklanmışken): seçili müzik kutusu öğesindeki bir sonraki parçaya geçer ve çalar. |
| `Ctrl+←` | Önceki bölüm / parça | Podcastler sekmesinde: bir önceki bölüme geçer ve çalar. Sesli Kitaplar sekmesinde (kitaplık veya yer imi listesi odaklanmışken): kitabın bir önceki bölümüne geçer. Müzik Kutusu sekmesinde: seçili müzik kutusu öğesindeki bir önceki parçaya geçer ve çalar. |
| `Enter` | Çal / Ekle | Bir istasyon veya bölüm listesinde: seçili öğeyi hemen çalmaya başlar. Müzik Kutusu sekmesinin arama sonuçlarında: seçili dosyayı müzik kutusu'na ekler. Müzik Kutusu sekmesinin öğe veya parça listesinde: odaklanan öğeyi doğrudan çalar. Tüm İstasyonlar ve Favoriler listelerinde `Shift+Enter`, seçili istasyonun o anda yayınladığı parçayı çalmayı başlatmadan seslendirir. |
| `Boşluk` | Çal / Duraklat / Önizle | Çalan bir şey varsa duraklatır; yoksa seçili öğeyi çalmaya başlar. Müzik Kutusu sekmesinin arama sonuçlarında: seçili dosyanın önizlemesini açar/kapatır (çal/durdur). Müzik Kutusu sekmesinin öğe veya parça listesinde: çalıyorsa duraklatır, yoksa odaklanan öğeyi çalar. |
| `Ctrl+Tab` | Sonraki sekme | Bir sonraki sekmeye geçer (Tüm İstasyonlar → Favoriler → Kayıt → Zamanlayıcı → Beğenilen Şarkılar → Podcastler → Sesli Kitaplar → Müzik Kutusu → Ekolayzer). |
| `Ctrl+Shift+Tab` | Önceki sekme | Bir önceki sekmeye döner. |
| `Escape` | Gizle | Pencereyi gizler; eklenti arka planda çalmaya devam eder. |

#### Ses Kısayolları

| Kısayol | İşlev | Açıklama |
|---|---|---|
| `Ctrl+↑` | Ses artır | Ses seviyesini 5 birim artırır. Yalnızca tarayıcı penceresi açıkken çalışır. |
| `Ctrl+↓` | Ses azalt | Ses seviyesini 5 birim düşürür. Yalnızca tarayıcı penceresi açıkken çalışır. |

#### Efekt Kısayolları

| Kısayol | İşlev | Açıklama |
|---|---|---|
| `Ctrl+1` | Koro'yu aç/kapat | Koro efektini açar veya kapatır ve çalan akışa anında uygular. |
| `Ctrl+2` | Kompresör'ü aç/kapat | Kompresör efektini açar veya kapatır ve çalan akışa anında uygular. |
| `Ctrl+3` | Distorsiyon'u aç/kapat | Distorsiyon efektini açar veya kapatır ve çalan akışa anında uygular. |
| `Ctrl+4` | Eko'yu aç/kapat | Eko efektini açar veya kapatır ve çalan akışa anında uygular. |
| `Ctrl+5` | Flanger'ı aç/kapat | Flanger efektini açar veya kapatır ve çalan akışa anında uygular. |
| `Ctrl+6` | Gargara'yı aç/kapat | Gargara efektini açar veya kapatır ve çalan akışa anında uygular. |
| `Ctrl+7` | Yankı'yı aç/kapat | Yankı efektini açar veya kapatır ve çalan akışa anında uygular. |
| `Ctrl+8` | EQ: Bas Güçlendirme'yi aç/kapat | Bass Boost EQ bandını açar veya kapatır ve çalan akışa anında uygular. |
| `Ctrl+9` | EQ: Tiz Güçlendirme'yi aç/kapat | Treble Boost EQ bandını açar veya kapatır ve çalan akışa anında uygular. |
| `Ctrl+0` | EQ: Vokal Güçlendirme'yi aç/kapat | Vocal Boost EQ bandını açar veya kapatır ve çalan akışa anında uygular. |

Her kısayol, **Efektler** listesindeki ilgili öğeyi işaretlemek veya işaretini kaldırmakla aynı etkiyi yaratır: NVDA efektin açıldığını veya kapandığını bildirir, değişiklik otomatik olarak kaydedilir ve ilgili bandın kazanç denetimi (varsa) buna göre görünür veya gizlenir.

#### Ekolayzer Kısayolları

| Kısayol | İşlev | Açıklama |
|---|---|---|
| `Ctrl+E` | Ekolayzeri aç / kapat | Her sekmede: geçerli sekmeden ayrılmadan on bir bantlı ekolayzeri açar veya kapatır. NVDA, ekolayzerin açıldığını mı kapandığını mı duyurur. |
| `Ctrl+P` | Hazır ayar seç | Her sekmede: ekolayzer hazır ayarlarını içeren bir iletişim kutusu açar. Birini seçmek onu uygular, kapalıysa ekolayzeri açar ve adını duyurur. Bkz. [On Bir Bantlı Ekolayzer](#on-bir-bantlı-ekolayzer). |
| `Ctrl+S` | Hazır ayarı kaydet | Ekolayzer sekmesinde: kaydırıcıları seçili hazır ayara kaydeder (**Özel** seçiliyken Hazır Ayarı Farklı Kaydet gibi çalışır). |
| `Ctrl+Shift+S` | Hazır ayarı farklı kaydet | Ekolayzer sekmesinde: bir ad ister ve kaydırıcıları yeni bir hazır ayar olarak kaydeder. |

#### Alt Kısayolları

| Kısayol | İşlev | Açıklama |
|---|---|---|
| `Alt+R` | Arama alanına git | Odağı arama metin kutusuna taşır. Arama alanındaki metinle Radio Browser taranır; ad, ülke ve tür eş zamanlı aranır. |
| `Alt+V` | Favori ekle / kaldır | Seçili istasyonu favorilere ekler; zaten listedeyse kaldırır. |
| `Alt+1` | Tüm İstasyonlar | Tüm İstasyonlar sekmesine geçer. |
| `Alt+2` | Favoriler | Favoriler sekmesine geçer. |
| `Alt+3` | Kayıt | Kayıt sekmesine geçer. |
| `Alt+4` | Zamanlayıcı | Zamanlayıcı sekmesine geçer. |
| `Alt+5` | Beğenilen Şarkılar | Beğenilen Şarkılar sekmesine geçer. |
| `Alt+6` | Podcastler | Podcastler sekmesine geçer. |
| `Alt+7` | Sesli Kitaplar | Sesli Kitaplar sekmesine geçer. |
| `Alt+8` | Müzik Kutusu | Müzik Kutusu sekmesine, disk arama kutusu odaklanmış olarak geçer. |
| `Alt+9` | Ekolayzer | Ekolayzer sekmesine geçer. |
| `Alt+K` | Kapat | Pencereyi kapatır; eklenti arka planda çalmaya devam eder. |

## Favoriler

Favoriler listesi, kalıcı olarak saklanan kişisel bir istasyon koleksiyonudur. İstasyon eklemek için listeden istasyonu seçip Favorilere Ekle düğmesine basın ya da `Alt+V` kısayolunu kullanın. Seçili istasyon zaten listedeyse aynı kısayol istasyonu listeden kaldırır.

Favoriler `Ctrl+Win+→` ve `Ctrl+Win+←` ile çalınabilir; bu kısayollar tarayıcı penceresi açık olmasa da çalışır.

Favoriler listesinden bir istasyonu silmek için istasyonu seçip **İstasyonu Sil** düğmesine veya `Delete` tuşuna basın. Silme işleminin ardından odak ve seçim listedeki bir sonraki istasyona otomatik olarak taşınır. Silinen istasyon listedeki sonuncusuysa odak bir önceki istasyona geçer. Liste tamamen boşalırsa odak Çal düğmesine taşınır.

### Favori Kategorileri

**Tümü**, kalıcı ana Favoriler listesidir. Yeni favoriler yalnızca Tümü'ne eklenir. Yeni, Yeniden Adlandır, Sil, Kategoriyi yukarı taşı ve Kategoriyi aşağı taşı işlemleri için **Kategori** listesini ve bağlam menüsünü (Menü/Uygulamalar tuşu, **Shift+F10** veya sağ tıklama) kullanın. Bu işlemlerin ayrı düğmeleri yoktur. Bir kategoriyi silmek istasyonlarını asla silmez. Bir istasyon birden fazla kategoriye ait olabilir; her kategori kendi sıralamasını korur. Mevcut Grup etiketleri ayrı kalır ve dönüştürülmez.

Odak Kategori listesindeyken özel bir kategoriyi seçmek için **virgül** tuşuna basın, yeni konumunu seçmek için ok tuşlarını kullanın ve o konuma bırakmak için **virgül** tuşuna tekrar basın. Hedef seçilirken kategori ve hatırlanan istasyon imleci etkin kalır. Escape, listeden çıkmak veya aynı konuma bırakmak taşımayı iptal eder. Tümü her zaman en başta sabittir; seçilemez ve bırakma hedefi olarak kullanılamaz. Sıralama hemen kaydedilir; kategori üyeliği ve her kategorinin istasyon imleci değişmez.

İstasyon listesinde istasyonları **`.`** ile işaretleyin, ardından **Ctrl+C** tuşuna basın. Özel bir kategori seçin, istasyon listesine dönün ve **Ctrl+V** tuşuna basın. Bu işlemler istasyon kayıtlarını değil, referansları kopyalar; yinelenenler atlanır. İşaret yoksa Ctrl+C odaklanan istasyonu kopyalar. Favoriler istasyon listesinin bağlam menüsü, boş bir özel kategoride Yapıştır dahil aynı Kopyala/Yapıştır eylemlerini sunar. Bu eylemlerin ayrı düğmeleri yoktur. Dahili kopyalama belleği pencerenin gizlenmesinden etkilenmez, ancak NVDA yeniden başlatıldığında silinir. Mevcut Sol/Sağ ile oynatma, Boşluk, Enter, aralık işaretleme ve virgül ile seç/bırak yeniden sıralaması kullanılabilir kalır. İstasyon listesinde virgül yalnızca geçerli kategoriyi yeniden sıralar. Özel bir kategoride Delete, onaydan sonra üyeliği kaldırır; Tümü'nde Delete, onaydan sonra favoriyi siler ve kategori üyeliklerini kaldırır.

**Ctrl+Win+PageUp / PageDown** Tümü dahil kategoriler arasında geçiş yapar. Etkin Favoriler sayfasının içinde bu, listeyi günceller ve çalmadan imlecini geri yükler. Sayfanın dışında ilk istasyon çalmaya başlar; boş bir kategori oynatmayı değiştirmez. Bu kısayollar yalnızca kategori adını duyurur. Kategori listesinde doğrudan gezinmek adını ve istasyon sayısını bildirir. **Ctrl+Win+Sol/Sağ** ardından seçili kategori içinde gezinir. Oynatma gezinmesi, klavye odağını taşımadan Favoriler seçimini eşitler; o istasyonu gizleyen bir filtre temizlenir. Profil kaydetme iletişim kutusu seçili hedef istasyonu belirtir.

Özel bir kategoriden kaldırıldıktan sonra odak istasyon listesinde kalır ve bir sonraki kalan istasyon seçilir; sonraki yoksa bir önceki seçilir. Toplu kaldırma ve filtreler, kalan bir imleç çapasını korur. Kategori boşalırsa odak Çal düğmesine gider; bu, Tümü'ndeki davranışla aynıdır.

Her kategoride, yeniden kullanılan pencere başına ilk normal liste girişinde, kısa klavye yardımından önce NVDA'nın yerel liste/istasyon bildirimi çalışır. Normal gezinme, yenilemeler ve tekrarlanan dönüşler yardımı tekrarlamaz. Seçimi taşımadan yardımı yeniden istemek için ilk istasyonda değiştirici tuş olmadan **Yukarı** tuşuna basın. Başka yerde Yukarı yerel davranışını korur. Tümü yardımı, orada kullanılamayan Yapıştır'ı içermez. Yardım, yerel öğe odağı işlemesinden sonra normal öncelikli NVDA iletileri kullanır; sabit zamanlama gecikmesi yoktur ve istasyon duyurusunun yerini almaz.

Son kategori, her imleç ve hem kategori hem üye sıralamaları, `freeAudio_favorites.json` dosyasının yanındaki `favoriteCategories.json` dosyasına kaydedilir. Bunların geri yüklenmesi oynatmayı başlatmaz. Özgün favoriler dosyası geriye dönük uyumlu kalır. Kategoriler UUID'lere başvurur; UUID'si olmayan eski istasyonlar için bir URL karması kullanılır. Böyle bir eski URL'nin değiştirilmesi, üyeliklerin yeniden eklenmesini gerektirebilir. UUID'ler, mevcut favoriler mimarisinde olduğu gibi istasyonları benzersiz biçimde tanımlamalıdır. Eksik/silinmiş referanslar ayıklanır. Geçersiz kategori üst verisi Tümü'ne döner ve ilk değiştirme yazımından önce yedeklenir. **Her iki** dosyayı da yedekleyin: mevcut JSON/M3U dışa aktarımları Tümü'nü kategori üst verisi olmadan dışa aktarmaya devam eder. Eski eklenti sürümleri kategorileri yok sayar. Kullanıcı kategori adları çevrilmez.

### Birden Fazla Öğeyi İşaretleme ve Kaldırma

Favoriler, Beğenilen Şarkılar, Sesli Kitaplar kitaplığı ve Müzik Kutusu listesi, birden fazla öğeyi işaretleyip tek adımda kaldırma özelliğini destekler:

- Vurgulanan bir öğe üzerinde **`.`** (nokta) tuşuna basarak işaretleyin veya işareti kaldırın. Favori istasyonlar, eklenmiş bir seçim sayısı veya satırın ikinci bir yapay okunuşu olmadan, mevcut çevrilmiş "İşaretlendi: …" veya "İşaret kaldırıldı: …" iletisini bir kez kullanır. İşaretli bir öğenin satırı "(işaretli)" olarak etiketlenir; böylece listede gezinirken durumu net kalır.
- Mevcut öğeden listedeki ilk öğeye kadar olan tüm öğeleri işaretlemek veya işaretini kaldırmak için **`Shift+Home`**, son öğeye kadar olanları işaretlemek veya işaretini kaldırmak için **`Shift+End`** tuşlarına basın. Aralığın işaretlenip işaretlenmeyeceği mevcut öğenin kendi durumuna göre belirlenir; böylece tüm aralık tek işlemde aynı yönde hareket eder. Ardından odak aralığın diğer ucuna taşınır ve NVDA kaç öğenin değiştiğini bildirir.
- **`Delete`** tuşuna basarak işaretli tüm öğeleri tek seferde kaldırın. Hiçbir şey işaretli değilse, `Delete` yine de yalnızca o an seçili öğeyi kaldırır; Sesli Kitaplar kitaplığında freeAudio önce onay ister.
- Her listenin sağ tıklama bağlam menüsünde (Uygulamalar tuşu / `Shift+F10`), yalnızca en az bir öğe işaretliyken etkinleşen ve aynı işlemi yapan bir **Seçilileri Kaldır** komutu bulunur.
- Silme işleminden önce, kaç öğenin kaldırılacağını özetleyen tek bir onay iletişim kutusu açılır.

İşaretler liste başınadır ve öğeler kaldırıldığında (veya tek tek işaretleri kaldırıldığında) temizlenir; oturumlar arasında saklanmaz.

Podcastler, Sesli Kitaplar ve Müzik Kutusu sekmelerindeki yer imi listeleri de aynı `.` ile işaretlemeyi kullanır; **Seçilenleri Sil**, **İşaretli Yer İmleri Arasında Tekrarla** ve **İşaretli Yer İmleri Arasını sesli Alıntı Olarak Kaydet** komutları işaretli yer imleri üzerinde çalışır — bkz. [Yer İmleri](#yer-i̇mleri).

### Favorileri Dışa ve İçe Aktarma

Favoriler sekmesi, istasyon listenizi yedeklemenizi ve geri yüklemenizi sağlayan iki düğme içerir:

**Favorileri Dışa Aktar…** — tüm favoriler listenizi bir dosyaya kaydeder. Kaydetme iletişim kutusunda iki format arasından seçim yapabilirsiniz:

- **JSON** (`.json`) — istasyon adlarını, akış URL'lerini ve tüm meta verileri koruyan eksiksiz bir yedek. Listeyi daha sonra geri yüklemek veya başka bir bilgisayara taşımak için önerilir.
- **M3U çalma listesi** (`.m3u`) — çoğu medya oynatıcısı ve radyo uygulamasıyla uyumlu standart bir oynatma listesi formatı. M3U tüm istasyon meta verilerini saklamaz; bu nedenle M3U'dan geri yükleme, JSON yedeğine kıyasla daha az ayrıntıyla sonuçlanabilir.

**Favorileri İçe Aktar…** — daha önce dışa aktarılmış bir JSON veya M3U dosyasından istasyonları yükler. Dosyayı seçtikten sonra istasyonların nasıl ekleneceği sorulur:

- **Evet (Birleştir)** — içe aktarılan istasyonları mevcut listenize, var olan favorileri silmeden ekler. Zaten listede olan istasyonlar tekrar eklenmez.
- **Hayır (Değiştir)** — mevcut favoriler listesini tamamen temizler ve dosyadaki içerikle değiştirir.
- **İptal** — herhangi bir değişiklik yapmadan tarayıcıya döner.

Başarılı bir içe aktarmanın ardından favoriler listesi, zamanlı kayıt istasyon listesi ve zamanlayıcı istasyon listesi otomatik olarak yenilenir.

### Favorileri Gruplara Ayırma

Favoriler bir klasöre/gruba ait olabilir; bu, listede istasyon adının ardından "— Grup" sonekiyle gösterilir (örneğin, "NPR Newscast — NPR").

- **M3U'dan içe aktarma** — dosya, istasyonları klasörlere ayırmak için `group-title` etiketini (DVBViewer ve diğer çoğu M3U düzenleyicisi ile oynatıcısının kullandığı kural) kullanıyorsa, freeAudio bunu okur ve içe aktarma sırasında her istasyonun grubunu korur. Favorilerinizi tekrar M3U'ya aktarmak aynı etiketi yazar; böylece klasör yapısı freeAudio'dan geçen bir gidiş-dönüşte korunur.
- **Elle grup atama veya kaldırma** — bir veya daha fazla favoriyi `.` ile işaretleyin (yukarıdaki [Birden Fazla Öğeyi İşaretleme ve Kaldırma](#birden-fazla-öğeyi-i̇şaretleme-ve-kaldırma) bölümüne bakın), ardından bağlam menüsünden (Uygulamalar tuşu / `Shift+F10`) **Grup ata...** seçeneğini seçip bir grup adı yazın. İşaretli favorileri grubundan çıkarmak için alanı boş bırakın. Hiçbir şey işaretli değilse, komut o an seçili olan favoriye uygulanır.
- **Gruba göre filtreleme** — favoriler listesinin üzerindeki Filtre alanı grup adlarıyla da eşleşir ve her biri farklı bir alanla eşleşebilen birden fazla kelimeyi kabul eder. Örneğin, `Houston Classical` yazmak, bu tam ifade hiçbir yerde geçmese bile "Houston Public Media Classical" istasyonunu bulur — "Houston" grup adıyla, "Classical" ise istasyon adıyla eşleşir.

### Favorileri Yeniden Sıralama

Favoriler sekmesinde bir istasyon seçiliyken `virgül` tuşuna basarak taşıma moduna girin — bir bip sesi duyarsınız. Ok tuşlarıyla hedef konuma gidin, ardından `virgül` tuşuna tekrar basın. İstasyon seçilen konuma yerleştirilir ve yeni sıra anında kaydedilir. Aynı konumda tekrar `virgül` tuşuna basılması taşımayı iptal eder.

### Favori İstasyonlar İçin Doğrudan Klavye Kısayolları

Favoriler listenizdeki her istasyon, NVDA'nın Girdi Hareketleri iletişim kutusunda **freeAudio İstasyonları** kategorisinde ayrı bir script olarak kayıtlıdır. İstediğiniz istasyona herhangi bir klavye kısayolu atayabilir ve tarayıcı penceresini açmadan her yerden doğrudan çalmaya başlayabilirsiniz.

Kısayol atamak için:

1. NVDA Menüsü → Tercihler → Girdi Hareketleri'ni açın.
2. **freeAudio İstasyonları** kategorisini genişletin.
3. İstasyonu adıyla bulun, seçin ve **Ekle** düğmesine basın.
4. İstediğiniz tuş kombinasyonuna basın ve onaylayın.

Kısayola basıldığında istasyon hemen çalmaya başlar. Bir istasyon favorilerden silinirse kategorideki girişi de kaldırılır ve atanmış kısayol NVDA tarafından otomatik olarak temizlenir. Favorilere yeni bir istasyon eklendiğinde kategori hemen güncellenir — Girdi Hareketleri iletişim kutusunun yeniden açılması gerekmez.

### Özel İstasyon Ekleme

Radio Browser'da bulunmayan bir istasyon eklemek için Özel İstasyon Ekle düğmesini kullanın. Açılan iletişim kutusuna istasyon adını ve akış adresini girerek istasyonu doğrudan favorilerinize ekleyebilirsiniz. Özel istasyonlar diğer favoriler gibi çalınabilir ve yeniden sıralanabilir.

Bu iletişim kutusunda iki ek düğme daha bulunur:

- **URL'yi Test Et** — istasyonu eklemeden önce girdiğiniz akış adresini denetler ve erişilebilir olup olmadığını seslendirir. Bir yazım hatasını veya ölü bir bağlantıyı favoriler listenize eklenmeden önce yakalamak için kullanışlıdır.
- **Radio Browser dizinine ekle…** — istasyonu doğrulandıktan sonra daha geniş Radio Browser topluluğuyla paylaşabilmeniz için [Radio Browser gönderim sayfasını](https://www.radio-browser.info/add) varsayılan tarayıcınızda açar. Gönderim formunun neler beklediğini görmek için yukarıdaki [Radio Browser'a İstasyon Ekleme](#radio-browsera-i̇stasyon-ekleme) bölümüne bakın.

### İstasyon Ses Profili

**Ses Profilini bu İstasyon için Kaydet** seçili hedef istasyonu belirtir
ve birbirinden bağımsız olarak birleştirilen altı seçenek sunar:

| Seçenek | Güncellenen ayarlar |
| --- | --- |
| Yalnızca ses düzeyi | Oynatma ses seviyesi |
| Yalnızca efektler | Etkin efektler ve güçlendirme parametreleri |
| Ses düzeyi ve efektler | Yukarıdakilerin ikisi de |
| Yalnızca ekolayzer | Grafik EQ Açık/Kapalı durumu ve on bir bandın tüm kazançları |
| Ses düzeyi ve ekolayzer | Ses seviyesi ve grafik EQ |
| Ses düzeyi, ekolayzer ve efektler | Üç grubun tümü |

Seçilmeyen gruplar ve bilinmeyen eski alanlar korunur. İstasyon değişikliklerinde,
eksik gruplar önceki istasyonun geçersiz kılmalarını değil, genel yapılandırmayı
kullanır. Bir profil uygulandığında oynatıcı ve görüntülenen değerler güncellenir;
bu değerler genel yapılandırmaya yazılmaz. Bir istasyonun, Tümü ve tüm özel
kategoriler tarafından paylaşılan tek bir profili vardır. Diğer medya, hız/perde
tercihlerini korur.

Eski `volume`, `fx` ve `eq_gains` alanları yıkıcı bir geçiş yapılmadan yüklenmeye
devam eder. Eski `eq_gains`, on bir grafik bant **değil**, Bass/Treble/Vocal Boost
efekt parametreleridir; Efektler içinde kalırlar. Yeni `graphic_eq` alanı `enabled`
değerini ve sıralı on bir `gains` değerini saklar. Bu alanı içermeyen eski bir profil
genel grafik EQ'yu kullanır. İstasyona özel grafik EQ içermeyen eski eklenti sürümleri
bu alanı yok sayar, ancak özgün profil alanlarını korur. On bantlı profil okuyucuları
on bir kazançlı profilleri anlamaz ve genel EQ'ya geri döner. Eski bir sürüme dönme
ihtimaliniz varsa istasyon profillerinin üzerine yazmadan önce yedeğini alın. Mevcut
dokuz ve on kazançlı profiller yeni bantlar düz (0 dB) olacak şekilde yüklenir; kayıtlı
veriler yeniden yazılmaz.

Elle yapılan EQ denetimleri, o an görüntülenen diğer istasyon bantlarını koruyarak
ilgili genel varsayılanları eskisi gibi günceller. EQ sayfasının Kaydet düğmesi,
görüntülenen eğrinin tamamını istasyon profili olarak değil, genel yapılandırma
olarak saklar. Ses Profili Kaydet, oynatıcının mevcut ayarlarını yakalar.
**Ses Profilini sil** istasyonun profilinin tamamını kaldırır; sonraki
oynatma genel varsayılanları kullanır. Tek bir grubu ayrıca temizleyen bir komut
eklenmemiştir. Her iki profil düğmesi de seçili bir favori istasyon gerektirir.

Ana favoriler dosyası yüklenemezse kategori başvuruları korunur ve dosya o oturum
boyunca yazmaya karşı korunur. NVDA günlüğünü kontrol edin, dosyayı geri yükleyin
veya onarın ve favorileri yeniden kaydetmeden önce NVDA'yı yeniden başlatın. BOM
içeren UTF-8 favori dosyaları kabul edilir.

## On Bir Bantlı Ekolayzer

**Ekolayzer** sekmesi, İstasyon Tarayıcısı'ndaki son sekmedir (tüm modüller etkinse `Alt+9`). Etkinleştirmek veya devre dışı bırakmak için **Ekolayzer Açma/Kapama** seçeneğini kullanın. Devre dışı bırakmak bant ayarlarınızı korur. `Ctrl+E` aynı işi her sekmeden yapar.

On bir kaydırıcı **32, 64, 125, 250, 500, 1000, 2000, 4000, 8000, 12000 ve 16000 Hz** bantlarını, 1 dB adımlarla **−20 ile +20 dB** arasında denetler. Bir kaydırıcıya Tab ve Shift+Tab ile ulaşın, ardından NVDA'nın kendi ses kaydırıcıları gibi ayarlayın: `↑` ve `Page Up` değeri artırır, `↓` ve `Page Down` azaltır, `Page Up` ve `Page Down` her seferinde 3 dB değiştirir, `Home` ve `End` en yüksek ve en düşük değere atlar. NVDA, bir banda odaklanıldığında (Tab ile gezinme dahil) frekansı duyurur. Ok tuşlarıyla yapılan ayarlarda, yerel erişilebilir kaydırıcı üzerinden ikinci bir kuyruklanan ileti olmadan yalnızca dB cinsinden işaretli değer duyurulur. Değişiklikler oynatma sırasında etkili olur.

**Hazır ayar** listesi onay kutusuyla kaydırıcılar arasında yer alır. Bir hazır ayar seçmek on bir kaydırıcının tamamını onun eğrisine ayarlar ve ekolayzer kapalıysa açar. Yerleşik hazır ayarlar Düz, Klasik, Kulüp, Dans, Bas Güçlendirme, Tiz Güçlendirme, Kulaklık, Canlı, Parti, Pop, Reggae, Rock, Ska, Yumuşak, Techno ve Konuşma'dır (daha az gürültü ve daha net sesler; podcast'ler ve sesli kitaplar için kullanışlıdır); ardından kendi eklediğiniz hazır ayarlar gelir. Bunlar başlangıç noktalarıdır: yerleşik eğriler ılımlıdır ve hiçbir bant +9 dB'nin üzerine çıkmaz. **Özel**, kaydırıcıların bir hazır ayara ait olmadığı anlamına gelir; yeniden seçmek en son elle oluşturduğunuz eğriyi geri getirir. Bir hazır ayar seçiliyken kaydırıcıyı oynatmak o hazır ayarı seçili tutar ve siz onu kaydedene ya da başka birini seçene kadar “(düzenlendi)” olarak işaretler. On bir bandın hepsini yeniden 0 dB'ye almak için **Düz**'ü seçin.

Hazır ayarlar düzenlenebilir, silinebilir ve eklenebilir:

- **`Ctrl+S`**, kaydırıcıları seçili hazır ayara (yerleşik olanlar dahil) kaydeder. **Özel** seçiliyken Hazır Ayarı Farklı Kaydet gibi çalışır.
- **`Ctrl+Shift+S`** bir ad ister ve kaydırıcıları yeni bir hazır ayar olarak kaydeder. Ad zaten kullanılıyorsa, değiştirilmeden önce size sorulur.
- Hazır ayar listesinin bağlam menüsü (Uygulamalar tuşu, `Shift+F10` veya sağ tık) **Hazır Ayarı Kaydet**, **Hazır Ayarı Farklı Kaydet**, **Hazır Ayarı Sil** ve **Varsayılan Hazır Ayarları Geri Yükle** seçeneklerini sunar. Sil, onayınızdan sonra seçili hazır ayarı kaldırır; yerleşik olanlar da dahildir. Varsayılan Hazır Ayarları Geri Yükle, silinen yerleşik hazır ayarları geri getirir ve onlarda yaptığınız değişiklikleri atar; sizin oluşturduğunuz hazır ayarlar korunur.
- Değişiklikleriniz NVDA'nın yapılandırma klasöründeki `freeAudio_eq_presets.json` dosyasında saklanır. Hiç değiştirmediğiniz yerleşik hazır ayarlar bu nedenle eklenti güncellemeleriyle yine de iyileştirilebilir.
- Bir hazır ayar yalnızca kaydırıcıları doldurur. Bir eğriyi tek bir istasyon için saklamak istiyorsanız onu istasyonun ses profiline kaydedin (bkz. [İstasyon Ses Profili](#i̇stasyon-ses-profili)).

`Ctrl+E` (ekolayzeri aç/kapat) ve `Ctrl+P` (bir iletişim kutusunda hazır ayar seç) İstasyon Tarayıcısı'nın her sekmesinde çalışır; böylece sekme değiştirmeden hazır ayarları değiştirebilirsiniz.

Kaydırıcı değerleri siz değiştirdikçe uygulanır ve NVDA'nın yapılandırmasına yazılır, NVDA başladığında geri yüklenir. Ekolayzer, istasyonlar ve diğer medya genelinde genel varsayılanlar sağlar; kayıtlı bir grafik EQ profili olan öğe bu varsayılanların yerine geçer. Yüklenmiş bir istasyon eğrisini düzenlemek ya da açıp kapatmak diğer bantlarını korur. Mevcut kazanç ayarları, 16000 Hz dahil, bant konumlarını korur. Eski 62 Hz kazancı artık 64 Hz'i denetler. Yeni 32 Hz 0 dB ile başlar; eski dokuz bantlı ayarlar ayrıca düz bir 12000 Hz bandı alır.

Tüm bantlar 0 dB'deyken ekolayzer özgün ses seviyesini korur. Her kaydırıcı kendi tepe (peaking) filtresini, genel ses seviyesini otomatik olarak değiştirmeden ayarlar. Oynatma akışları ve DSP geri çağrıları 32 bit kayan nokta (float) kullanır; bu sayede EQ değerleri, son kanal ses seviyesi karıştırmasına kadar tam ölçeğin üzerinde korunur. Bu nedenle oynatma ses seviyesini düşürmek, kaçınılabilir dahili PCM16 kırpılmasını (clipping) önler; yeterince büyük artışlar yine de nihai çıkışı aşırı yükleyebilir. Sabit bir ön yükseltici (preamp), otomatik normalleştirme veya yeni bir sınırlayıcı (limiter) yoktur. Tuhaf efekti, açık bir float-tampon dönüşümüyle özgün PCM16 alanındaki aktarımını korur.

Tarayıcı kapalıyken ekolayzeri açıp kapatmak için NVDA Menüsü → Tercihler → Girdi Hareketleri → **freeAudio** altında **Ekolayzırı Aç/Kapa** komutuna bir hareket atayın. Bu komutun varsayılan bir hareketi yoktur. Mevcut Bass, Treble ve Vocal Boost efektleri, on bir bantlı ekolayzerin yanında kullanılabilir kalır.

## Tuhaf Efekti

**Tuhaf**, İstasyon Tarayıcısı'ndaki ve freeAudio Ayarları'ndaki Efektler listesinde **Yankı**'dan hemen sonra yer alır. Düzeltilmiş (rectified), doğrusal olmayan sesini açmak veya kapatmak için işaretleyin ya da işaretini kaldırın. Ekolayzer ve diğer efektlerle birlikte kullanılabilir.

Bir favori istasyon için durumunu kaydetmek üzere **Ses Profilini Kaydet**'i kullanın ve **Yalnızca efektler** veya **Ses düzeyi ve efektler** seçeneğini seçin. Kaydedilen açık/kapalı durumu, istasyonun diğer efektleriyle birlikte geri yüklenir. Profili olmayan istasyonlar genel efekt ayarlarını kullanır. **Tuhafı Aç/Kapa** komutu da NVDA'nın Girdi Hareketleri iletişim kutusunda **freeAudio** altında bulunur; varsayılan bir hareketi yoktur.

## Müzik Tanıma

`Ctrl+Win+İ` kısayoluna üç kez basıldığında çalan akış için Shazam tabanlı müzik tanıma başlar. Tanıma yalnızca ICY meta verisi (istasyon tarafından yayınlanan parça bilgisi) mevcut olmadığında başlar; meta veri varsa bunun yerine panoya kopyalanır. `Ctrl+Win+İ` kısayoluna dört kez basmak, istasyon meta veri gönderse bile tanımayı zorlar; bu, meta veri yanlış olduğunda işe yarar.

Tanıma şöyle çalışır: ffmpeg kullanılarak akıştan kısa bir ses örneği alınır (ffmpeg kendini bir medya oynatıcı gibi tanıttığı için bilinmeyen programları reddeden istasyonlar da yanıt verir), Shazam parmak izi algoritması uygulanır ve sonuç Shazam'ın sunucularına gönderilir. Tanıma başarılı olursa parça adı, sanatçı, albüm ve yayın yılı NVDA tarafından duyurulur ve otomatik olarak panoya kopyalanır. **Beğenilen şarkıları bir metin dosyasına kaydet** seçeneği etkinse tanıma sonucu ayrıca `likedSongs.txt` dosyasına eklenir.

Tanıma, gerçekten duyduğunuz sesten örnek alır. Canlı bir istasyonu zaman kaydırma ile geri sardıysanız örnek canlı uçtan değil dinlediğiniz noktadan alınır; podcast bölümlerinde, sesli kitaplarda ve jukebox parçalarında ise geçerli oynatma konumundan alınır.

ffmpeg akışı doğrudan okuyamıyorsa — örneğin istasyon bağlantısını reddediyorsa ya da akış adresi `.nsv` ile bitiyorsa (SHOUTcast sunucularında yaygındır; ffmpeg ses biçimini yanlış algılar) — freeAudio akıştan kısa bir örneği kendisi kaydeder ve ffmpeg'in bunun yerine o dosyayı çözmesini sağlar. Bu otomatik olarak olur; bunun için bir ayar yoktur.

**Sesli geri bildirim:** Tanıma başladığında iki yükselen bip, bittiğinde iki alçalan bip sesi duyulur. İşlem süresince her 2 saniyede bir kısa bir bip çalar.

**Gereksinim:** ffmpeg.exe gereklidir. Eklenti klasörüne yerleştirilen ffmpeg.exe otomatik olarak kullanılır; farklı bir konumdaysa yol Ayarlar'dan belirtilebilir. ffmpeg'i [ffmpeg.org](https://ffmpeg.org/download.html) adresinden indirin.

**Reklam ekleyen istasyonlar hakkında bir not:** bazı istasyonlar, akışlarına yapılan her yeni bağlantıya, o an dinlediğiniz yayından ayrı olarak kısa bir reklam sunar. Tanıma işlemi, bu reklamdan örnek almaktan kaçınmak için yeni bir bağlantı açmak yerine freeAudio'nun zaten var olan arka plan akış bağlantısını (aynısı [Zaman Kaydırma (Canlı Radyoyu Geri Sarma)](#zaman-kaydırma-canlı-radyoyu-geri-sarma) için de kullanılır) yeniden kullanır; böylece bir reklam yerine gerçekte çalan içeriği tanımlar. Bu, herhangi bir yapılandırma gerektirmeden otomatik olarak çalışır.

## Ses Yansıtma

`Ctrl+Win+M` kısayolu, çalan akışı veya medyayı eş zamanlı olarak ikinci bir ses çıkış aygıtına yansıtır. Hoparlör ve kulaklık gibi iki farklı aygıttan aynı anda dinlemek için kullanışlıdır.

İlk basışta mevcut çıkış aygıtlarını listeleyen bir seçim iletişim kutusu açılır. Bir aygıt seçildiğinde yansıtma başlar ve ana oynatma kesintisiz devam eder. Kısayola tekrar basıldığında yansıtma durdurulur.

**Kullanım senaryoları:**

- **Hoparlör + kulaklık** — Siz bilgisayar hoparlöründen dinlerken bir misafirin aynı yayını kulaklıkla takip etmesini sağlayın.
- **Kayıt kurulumu** — Ana çıkışı hoparlöre, ikinci çıkışı harici bir kayıt cihazına veya harici yakalama için bir ses arabirimine yönlendirin.
- **Çok odalı** — Bluetooth hoparlör ve dahili hoparlörden eş zamanlı çalın; sesi başka bir odaya taşımak için ek yazılım gerekmez.
- **Uzaktan izleme** — Ekran paylaşımı veya uzak masaüstü oturumunda hem yerel hem de uzak taraf aynı akışı eş zamanlı duyabilir.

## Sürekli Fon Modu (Obligato)

`Ctrl+Win+Shift+M` kısayolu, favori bir istasyonu ana oynatıcıdan tamamen ayrı bir ses motorunda fonda çalar — yaptığınız asıl işin altında akan yumuşak bir müzik zemini gibi.

İlk basışta üç denetim içeren bir iletişim kutusu açılır:

- **Fon istasyonu** — fonda hangi favori istasyonun döngüye alınacağını seçtiğiniz liste. En az bir favori gerektirir; favori listeniz boşsa freeAudio önce bir istasyon eklemenizi ister (bir istasyon çalarken `Ctrl+Win+V`).
- **Ses çıkışı** — fon istasyonunun hangi aygıttan çalacağı: **Ana çıkışla aynı** (varsayılan), **Sistem varsayılanı** veya freeAudio'nun gördüğü belirli bir aygıt.
- **Fon ses seviyesi** — fon istasyonunun, ana oynatıcının o anki ses seviyesine oranla ne kadar yüksek çalacağı (%25, %50, %75, %100, %125 veya %150). Seçimleriniz bir sonraki sefer için hatırlanır.

Başladıktan sonra fon istasyonu ana oynatıcıdan bağımsız olarak çalmaya devam eder — ana oynatıcıda istasyon, podcast veya sesli kitap değiştirmek, hatta oynatmayı tamamen durdurmak Sürekli fon modunu kesintiye uğratmaz. Buna karşın iki şey otomatik olarak ana oynatıcıya bağlı kalır:

- **Ses seviyesi** — fon sesi, ana oynatıcının o anki ses seviyesinin seçtiğiniz yüzdesinde sürekli tutulur; bu nedenle ana ses seviyesini artırıp azaltmak (`Ctrl+Win+↑`/`↓`) fon müziğini de aynı oranda değiştirir.
- **Duraklatma** — ana oynatıcıyı duraklatmak (`Ctrl+Win+P`) fon istasyonunu da duraklatır, ana oynatıcıyı devam ettirmek fon istasyonunu da devam ettirir. Ana oynatıcının tamamen durdurulması bir duraklatma sayılmaz; bu durumda fon istasyonu çalmaya devam eder.

Sürekli fon modunu durdurmak için istediğiniz an tekrar `Ctrl+Win+Shift+M` tuşlarına basın.

## Kayıt

Kayıtlar varsayılan olarak `Belgeler\freeAudio Recordings\` klasörüne kaydedilir. Dosya adı istasyon adını (veya şarkı kaydı modunda parça adını) ve kayıt başlangıç saatini içerir. Kayıt klasörü NVDA Menüsü → Tercihler → Ayarlar → freeAudio → **Kayıt klasörü** seçeneğinden istediğiniz zaman değiştirilebilir.

**Kayıt çıktı formatı** ayarı, tamamlanan kayıtların nasıl kaydedileceğini belirler:

- **Orijinal akış formatı**, akışı alındığı hâliyle yazar. Bu nedenle bir HLS yayını `.ts` dosyası olarak kaydedilebilir.
- **Yalnızca ses, orijinal codec**, video/kapsayıcı katmanını sesi yeniden kodlamadan kaldırır. Örneğin bir HLS `.ts` kaydındaki AAC sesi, yayın kalitesini koruyarak genellikle `.m4a` olarak kaydedilir.
- **MP3**, kayıttan sonra sesi seçilen bit hızını kullanarak dönüştürür. Dönüştürme, freeAudio ile birlikte gelen `ffmpeg.exe` ile yapılır ve NVDA'nın tepkisiz kalmaması için arka planda çalışır. Dönüştürme başarısız olursa orijinal kayıt saklanır.

**Anlık kayıt:** Bir istasyon çalarken `Ctrl+Win+E` tuşuna bir kez basın. Durdurmak için tekrar basın. Oynatma süresince kesintisiz devam eder.

**Şarkı kaydı (geçerli şarkı):** ICY meta verisi yayınlayan bir istasyon çalarken `Ctrl+Win+E` tuşuna **iki kez** hızlıca basın. Kayıt, ikinci basıştan kısa bir süre sonra başlar — üçüncü kez basmanız ihtimaline karşı freeAudio kısa bir süre bekler — ve geçerli parça başlığıyla adlandırılır. İstasyon bir sonraki parçayı duyurduğunda kayıt o noktada durur ve NVDA kaydedilen dosya adını bildirir. Erken bitirmek için `Ctrl+Win+E` tuşuna yine iki kez basın. Geçerli istasyon ICY meta verisi yayınlamıyorsa şarkı kaydı kullanılamaz ve NVDA sizi bilgilendirir.

**Her şarkıyı kaydetme:** İstasyonun çaldığı her şarkıyı siz durdurana kadar kaydetmek için `Ctrl+Win+E` tuşuna **üç kez** hızlıca basın. freeAudio tek bir bağlantıyı açık tutar ve her parça değişiminde yeni bir dosya başlatır; böylece şarkılar arasında hiçbir şey kaybolmaz. Her şarkı, parçanın adı ve başladığı zamanla adlandırılan ayrı bir dosyaya kaydedilir. Kayıt başladığında NVDA her şarkının kaydedildiğini duyurur ve geçerli başlığı söyler. Durdurmak için `Ctrl+Win+E` tuşuna iki kez basın; NVDA kaç şarkının kaydedildiğini bildirir.

Her şarkıyı kaydetmeyle ilgili birkaç ayrıntı:

- İlk şarkı (tuşlara bastığınız andan itibaren kaydedilen) ve son şarkı (durdurduğunuzda kesilen) eksiktir; bu yüzden dosya adlarında **(partial)** bulunur — örneğin `Artist - Title (partial) - 2026-10-09 10-15.mp3`.
- 15 saniyeden kısa parçalar — jingle'lar, reklam girişleri veya iki değer arasında gidip gelen bir başlık — kaydedilmez, atılır.
- İstasyonun parça başlıklarını ses akışının içinde (ICY meta verisi) göndermesi gerekir. HLS (`.m3u8`) istasyonları ve başlıkları bu şekilde göndermeyen sunucular şarkılara bölünemez; NVDA size bunu söyler ve hiçbir şey kaydedilmez.
- Çalışırken `Ctrl+Win+İ`, başladığı şarkıyı değil, o anda kaydedilen şarkıyı duyurur.

**Planlı kayıt:** Tarayıcıda Kayıt sekmesini açın. Favorilerden bir istasyon seçin, başlangıç saatini SS:DD biçiminde ve süreyi dakika cinsinden girin, bir veya daha fazla aktif gün seçin, ardından tekrar modu ve kayıt modu belirleyin:

İstasyon listesinin üzerindeki **Filtrele** alanı, favoriler listesini gerçek zamanlı olarak daraltmanıza olanak tanır, böylece zamanlamak istediğiniz istasyonu hızlıca bulabilirsiniz.

**Aktif günler:** Haftanın bir veya daha fazla gününü işaretleyin. Tek seferlik modda işaretlenen her gün için ayrı bir kayıt girişi oluşturulur; her giriş o günün bir sonraki tarihine ayarlanır. Tekrar modunda ise kayıt yalnızca işaretlenen günlerde tekrarlanır. Hiçbir gün seçilmezse kayıt belirli günlerle kısıtlanmaz.

**Tekrarlama:**

- **Yalnızca bir kez** — seçilen her gün için tek seferlik kayıt oluşturur. Her giriş o günün bir sonraki tarihine alınır; bugünün saati geçmişse otomatik olarak bir sonraki haftaya taşınır.
- **Haftalık olarak tekrarla** — seçilen aktif günlerde çizelgeden kaldırılana kadar her hafta tekrarlanır.

**Sesi şuraya kaydet:** Her planlı kayıt için, varsayılan kayıt klasörüne veya özel bir klasöre kaydetmeyi seçebilirsiniz. Klasörü etkileşimli olarak seçmek için **Gözat...** düğmesini kullanın. Seçilen klasör kullanılamaz hale gelirse, kayıt varsayılan klasöre yönlendirilir ve bilgilendirilirsiniz.

**Kayıt sırasında oynatma:**

- **Dinlerken kaydet** — eş zamanlı olarak çalar ve kaydeder. BASS arka ucu üzerinden bir oynatma başlatılır.
- **Yalnızca kaydet** — herhangi bir ses çıkışı olmaksızın arka planda sessizce kaydeder; kayıt motoru doğrudan akışa bağlanır.

Program eklendikten sonra aşağıdaki listede görünür. Bir programı silmek için **Seçiliyi Kaldır** düğmesini veya programı düzenlemek için **Seçileni Düzenle** düğmesini kullanarak zamanını, süresini, tekrarını, aktif günlerini, kayıt modunu veya çıktı klasörünü değiştirebilirsiniz.

NVDA kayıt başladığında ve bittiğinde bildirim verir. Planlı bir kayıt devam ederken NVDA yeniden başlatılırsa kayıt başlangıçta otomatik olarak devam eder.

**Kayıtlar nasıl bağlanır:** Anlık, şarkı ve her-şarkı kayıtları, duyduğunuzu kopyalamak yerine istasyona kendi bağlantılarını açar; bu yüzden anlık veya her-şarkı kaydı, oynatmayı duraklattığınızda ya da başka bir istasyona geçtiğinizde de sürer — başladığı istasyonla devam eder. Bir kayıt sürerken `Ctrl+Win+S` ile oynatmayı durdurmak önce onay ister, çünkü bu aynı zamanda kaydı da bitirir. Ayrı bağlantının bedeli, her yeni bağlantıya kısa bir reklam sunan bir istasyonun bu reklamı dosyanın başına koyabilmesidir.

**Zaman kaydırma tamponunu saklama:** Yukarıdaki kayıt modlarına ek olarak freeAudio, başka bir istasyona geçtiğinizde veya oynatmayı durdurduğunuzda bir istasyonun zaman kaydırma tamponunu normal bir kayıt olarak kaydedebilir. Bu özellik varsayılan olarak kapalıdır — bkz. [İstasyon Değiştirirken veya Durdururken Tamponu Kaydetme](#i̇stasyon-değiştirirken-veya-durdururken-tamponu-kaydetme).

## Zaman Kaydırma (Canlı Radyoyu Geri Sarma)

Zaman kaydırma, o an dinlediğiniz istasyonu bir DVR veya kaset gibi geri sarmanızı sağlar — anı durdurun, birkaç dakika geri gidin ve istediğinizde canlıya tekrar yetişin. Oynatmanın durması gerekmez: geri ve ileri sarma aynı ses akışında anında gerçekleşir.

Bu özellik **varsayılan olarak devre dışıdır**. NVDA Menüsü → Tercihler → Ayarlar → freeAudio → **Zaman kaydırma tamponunu etkinleştir (canlı radyoyu geri sar)** seçeneğiyle veya `Ctrl+Win+T` ile istediğiniz zaman anında etkinleştirebilirsiniz.

> **Not:** freeAudio, şu anda çalan istasyonun küçük bir arka plan kaydını — yalnızca bu ayar etkinken değil — her zaman çalışır durumda tutar; çünkü [Müzik Tanıma](#müzik-tanıma), o bölümde anlatılan reklamlardan kaçınma davranışı için buna dayanır. Bu ayar **kapalıyken** arka plan kaydı yaklaşık son 45 saniyeyle sınırlı tutulur ve `Ctrl+Win+J`/`Ctrl+Win+K` kullanılamaz — değişen yalnızca tamponun boyutudur, çalışıp çalışmadığı değil. Ayarı etkinleştirmek aynı kaydı aşağıda anlatılan tam geri sarma tamponuna genişletir.

### Nasıl Çalışır

Etkinleştirildiğinde freeAudio, normal oynatmadan bağımsız olarak, şu anda çalan istasyonu arka planda sürekli olarak yerel bir döngüsel tampona kaydeder. Tampon, **Zaman kaydırmalı arabellek süresi** ayarında belirlenen uzunluğa kadar en son sesi tutar; yeni ses geldikçe eski ses baştan otomatik olarak atılır, böylece tampon her zaman canlı uca göre "yakın geçmişi" temsil eder.

- **`Ctrl+Win+J`** — 15 saniye geri sar. İlk basış sizi canlı oynatmadan canlı kenarının 15 saniye gerisinde zaman kaydırma oynatmasına geçirir; her ek basış tampon sınırına kadar 15 saniye daha geri gider.
- **`Ctrl+Win+K`** — Zaman kaydırma modundayken 15 saniye ileri sarar. Canlı yayın kenarına ulaşıldığında oynatma otomatik olarak canlı akışa döner ve NVDA "Canlıya dön" duyurusunu yapar — normal dinlemeye dönmek için fazladan bir şey yapmanız gerekmez.
- **`Ctrl+Win+Alt+J`** / **`Ctrl+Win+Alt+K`** — Aynı geri ve ileri sarma, ancak ince ayarlar için 15 saniye yerine 1 saniyelik adımlarla. Bkz. [Hassas Sarma (1 Saniye)](#hassas-sarma-1-saniye).
- **`Ctrl+Win+T`** — Özelliği tamamen açar veya kapatır. Zaman kaydırma modundayken kapatıldığında hemen canlıya döner ve geçerli istasyon için arka plan yakalamayı durdurur.

Arka plan yakalama zaman kaydırma sırasında çalışmaya devam eder; canlı kenar birkaç dakika öncesini dinlerken bile ilerlemeye devam eder — tıpkı gerçek bir DVR gibi.

### Etkinleştirme ve Tampon Isınması

Tampon, özellik etkinken bir istasyon çalmaya başlar başlamaz ya da bir istasyonu dinlerken özelliği etkinleştirdiğiniz anda dolmaya başlar. Bu nedenle geri sarma yalnızca birkaç saniyelik ses yakalandıktan sonra mümkündür — istasyon değiştirdikten hemen sonra `Ctrl+Win+J` tuşuna basarsanız NVDA henüz yeterli tamponlanmış ses olmadığını bildirir. Birkaç saniye bekleyip tekrar deneyin.

Farklı bir istasyona geçmek yeni istasyon için tamponu her zaman sıfırlar; önceki istasyonun tamponlanmış sesi silinir. Tamponu kaydetme seçeneğini açtıysanız önceki istasyonun sesi silinmek yerine saklanır — bkz. [İstasyon Değiştirirken veya Durdururken Tamponu Kaydetme](#i̇stasyon-değiştirirken-veya-durdururken-tamponu-kaydetme).

### Desteklenen Akışlar

Zaman kaydırma, freeAudio'nun zaten desteklediği akış türleriyle çalışır:

- Shoutcast/Icecast tarzı sunucular dahil düz HTTP/HTTPS akışları (MP3, AAC, OGG vb.).
- **HLS (`.m3u8`) akışları** — freeAudio istasyonun ana çalma listesini çözümler, medya çalma listesini takip eder ve düz akışlarda olduğu gibi tamponu doldurmak için arka planda segmentleri indirir.

Bir istasyonun çalma listesi hiç okunamazsa (örneğin bozuk veya erişilemeyen bir `.m3u8` manifestosu) NVDA, o istasyon için geri sarmanın mevcut olmadığını bildirir.

### İstasyon Değiştirirken veya Durdururken Tamponu Kaydetme

Varsayılan olarak tampon, bir istasyondan ayrıldığınızda silinir. İçindekileri saklamak isterseniz NVDA Menüsü → Tercihler → Ayarlar → freeAudio altında **İstasyon değiştirirken veya durdururken zaman kaydırma tamponunu kayıtlar klasörüne kaydet** seçeneğini açın. Seçenek **varsayılan olarak kapalıdır** ve yalnızca zaman kaydırma tamponunun kendisi etkinken kullanılabilir (aksi halde onay kutusu devre dışı görünür).

Açıkken:

- Başka bir istasyona geçtiğinizde veya `Ctrl+Win+S` ile oynatmayı durdurduğunuzda freeAudio, ayrıldığınız istasyonun tamponunu silmek yerine kaydeder. Canlı bir istasyondan podcast bölümüne, sesli kitaba veya müzik kutusu parçasına geçmek de istasyon değiştirmek sayılır. Dosya yerine konduğunda NVDA "Zaman kaydırma tamponu kaydedildi:" ifadesini ve ardından dosya adını duyurur.
- Dosya kayıt klasörünüze (varsayılan olarak `Belgeler\freeAudio Recordings\` ya da Ayarlar'da belirlediğiniz klasör) kaydedilir ve anlık kayıt gibi adlandırılır: istasyon adı ile kaydedildiği tarih ve saat. Aynı adda bir dosya varsa `(2)` gibi bir numara eklenir.
- **Kayıt çıktı formatı** ayarı anlık kayıtlardaki gibi aynen uygulanır: özgün akış, ayıklanmış ses veya MP3. Dönüştürme arka planda yapılır; bu yüzden istasyon değiştirmek hiçbir zaman gecikmez.
- Yalnızca tamponda hâlâ bulunan ses kaydedilir — en fazla **Zaman kaydırmalı arabellek süresi** ayarındaki uzunlukta, çünkü daha eski ses zaten atılmıştır.
- 10 saniyeden kısa sesi olan tampon kaydedilmez; böylece istasyonlar arasında hızla gezinmek kayıt klasörünüzü küçük dosyalarla doldurmaz.

Oynatma siz istemeden sona erdiğinde — örneğin istasyonla bağlantı kalıcı olarak koptuğunda — ya da NVDA kapatıldığında veya yeniden başlatıldığında tampon **kaydedilmez**. Duraklatıp sürdürmek ya da aynı istasyona yeniden bağlanmak da kaydetmez, çünkü bu durumlarda tampon kaldığı yerden devam eder.

### Gereksinimler ve Sınırlamalar

- **BASS arka ucunu gerektirir**; freeAudio, [Oynatma](#oynatma) bölümünde açıklandığı gibi çalma için her zaman bu arka ucu kullanır.
- Tamponun uzunluğu **Zaman kaydırmalı arabellek süresi** ayarıyla belirlenir — bkz. [Ayarlar](#ayarlar).
- Tampon istasyona özgüdür: istasyon değiştirme, oynatmayı durdurma veya NVDA'yı yeniden başlatma tamponu sıfırlar ve baştan başlatır. Bunun istisnası, tamponu kaydetme seçeneğinin açık olmasıdır (bkz. [İstasyon Değiştirirken veya Durdururken Tamponu Kaydetme](#i̇stasyon-değiştirirken-veya-durdururken-tamponu-kaydetme)): bu durumda tampon istasyon değiştirdiğinizde veya durdurduğunuzda saklanır, ancak NVDA yeniden başlatılırken yine saklanmaz.
- Zaman kaydırmalı oynatma geçici bir yerel tampon dosyası kullanır. Varsayılan olarak kayıtlı bir dosya üretmez — istasyon değiştirirken veya durdururken saklamak için tamponu kaydetmeyi açın (bkz. [İstasyon Değiştirirken veya Durdururken Tamponu Kaydetme](#i̇stasyon-değiştirirken-veya-durdururken-tamponu-kaydetme)) ya da dinlerken kaydetmek için Anlık Kayıt'ı (`Ctrl+Win+E`) kullanın.

## Zamanlayıcı

İstasyon tarayıcısında Zamanlayıcı sekmesini açın (`Alt+4`). İki tür zamanlayıcı eklenebilir:

Alarm zamanlayıcısı için bir istasyon seçerken, istasyon listesinin üzerindeki **Filtrele** alanı favoriler listesini gerçek zamanlı olarak daraltmanıza olanak tanır.

**Belirtilen saatte radyoyu başlat (alarm):** Belirtilen saatte favoriler listesinden seçilen istasyonu otomatik olarak çalmaya başlar. İstasyonu seçin ve saati SS:DD biçiminde girin.

**Belirtilen saatte radyoyu durdur (uyku):** Belirtilen saatte oynatmayı durdurur. Zamanlayıcı tetiklendiğinde ses 60 saniye boyunca kademeli olarak kısılır, ardından oynatma durur. İstasyon seçmeye gerek yoktur; yalnızca saat girilmesi yeterlidir.

Her iki tür için de girilen saat geçmişse işlem ertesi güne planlanır. Aynı saatte zaten bir zamanlayıcı varsa (türü ne olursa olsun) yeni zamanlayıcı eklenmesi engellenir; çakışma hakkında bilgi verilir ve mevcut girişin önce kaldırılması istenir. Bekleyen zamanlayıcılar sekmede listelenir; listeden seçip Seçili Zamanlayıcıyı Kaldır düğmesine basılarak iptal edilebilir.

**Tekrarlayan zamanlayıcılar:** **Tekrar** altında, varsayılan tek seferlik seçenek yerine **Haftalık olarak tekrarla**'yı seçerek zamanlayıcının bir kez yerine her hafta tetiklenmesini sağlayabilirsiniz. Ardından gelen **Aktif günler** onay kutuları listesi, hangi günlerde tekrarlanacağını seçmenize olanak tanır; tüm günleri işaretsiz bırakmak her gün tekrarlanması anlamına gelir. Tekrarlayan bir zamanlayıcı, bekleyen zamanlayıcılar listesinden kaldırılana kadar programına uygun olarak tetiklenmeye devam eder — tetiklendikten sonra kaybolan tek seferlik bir giriş değildir.

## Podcastler

freeAudio, tam donanımlı bir podcast oynatıcısı içerir. Herhangi bir RSS veya Atom podcast akışına abone olabilir, bölümlere göz atabilir, onları çalabilir, indirebilir ve kaldığınız yerden oynatmaya devam edebilirsiniz — tümü tam erişilebilir şekilde.

### Podcastler Sekmesine Erişim

`Ctrl+Win+R` ile istasyon tarayıcısını açın ve `Ctrl+Tab` veya `Alt+6` kullanarak **Podcastler** sekmesine geçin. Sekme üç ana bölümden oluşur:

1. **Arama ve ekleme** — yeni podcastler keşfetmek için üst bölüm; o an seçili arama sonucunun bölümlerini gösteren bir önizleme listesi de burada yer alır.
2. **Abonelikler** — abone olduğunuz akışların listesi.
3. **Bölümler** — seçili akışın bölüm listesi, oynatma denetimleriyle birlikte. Doğrudan altındaki **Yer imleri** listesi, seçili bölümün yer imlerini gösterir — bkz. [Yer İmleri](#yer-i̇mleri).

### Podcast Akışı Ekleme

Bir podcast akışını iki şekilde ekleyebilirsiniz:

**URL ile:**

- **Arama** alanına tam RSS veya Atom Akış URL'sini yapıştırın (örn. `https://example.com/feed.xml`).
- Enter'a basın.
- freeAudio akışı getirir, doğrular ve aboneliklerinize ekler. Geçerliyse akış başlığıyla bir onay duyulur. Başarısız olursa bir hata mesajı nedenini açıklar.

**Arayarak:**

- **Arama** alanına bir anahtar kelime (podcast adı, konu veya sunucu adı) yazın ve Enter'a basın.
- freeAudio, iTunes podcast dizininde arama yapar ve eşleşen podcastleri **Arama sonuçları** listesinde gösterir.
- Bir sonucu seçmek o akışı arka planda getirir ve bölümlerini hemen altındaki **Seçilen akıştaki bölümler** listesinde gösterir; böylece abone olmaya karar vermeden önce programın gerçekte neler içerdiğini önizleyebilirsiniz — bkz. aşağıdaki [Abone Olmadan Önce Bölümleri Önizleme](#abone-olmadan-önce-bölümleri-önizleme).
- Gördüğünüzden/duyduğunuzdan memnun kaldığınızda sonucu seçip `Enter`'a basın ya da bağlam menüsünü açıp (Uygulamalar tuşu / `Shift+F10` veya sağ tık) **Abone Ol**'u seçerek aboneliklerinize ekleyin. Akış hemen eklenir ve abonelikler listenizde görünür. Ayrı bir "Seçileni Aramadan Ekle" düğmesi yoktur — arama sonuçlarından abone olmanın tek yolu `Enter` veya bağlam menüsüdür; bu, arayüzü sade ve erişilebilir tutar.

> **İpucu:** Arama alanına doğrudan bir akış URL'si de yazabilirsiniz — geçerli bir URL'ye benziyorsa eklenti onu arama yapmadan akış olarak eklemeyi dener.

**Arama sonuçları için bağlam menüsü:** Bir arama sonucuna sağ tıklayarak ya da onu seçip Uygulamalar tuşuna / `Shift+F10`'a basarak, sonuç üzerinde `Enter`'a basmakla aynı işlevi gören tek bir **Abone Ol** eylemi içeren bir menü açabilirsiniz.

### Abone Olmadan Önce Bölümleri Önizleme

Bir aboneliğe karar vermeden önce, bir podcastin bölümlerini doğrudan arama sonuçlarından dinleyebilirsiniz. **Arama sonuçları** listesinde bir podcast seçtiğinizde freeAudio o akışı getirir ve bölümlerini — başlık ve yayın tarihiyle — altındaki **Seçilen akıştaki bölümler** listesinde gösterir.

- Bu önizleme listesinde bir bölüm seçip `Enter`'a basın ya da bağlam menüsünü açıp (Uygulamalar tuşu / `Shift+F10` veya sağ tık) **Önizle**'yi seçerek normal oynatıcı üzerinden çalmaya başlayabilirsiniz. Olağan tüm oynatma denetimleri (duraklat, ses seviyesi, zaman kaydırma vb.) diğer herhangi bir istasyon veya bölümde olduğu gibi burada da çalışır.
- Önizleme listesindeki bir bölüm çalarken `←` / `→` ile sarma ve `Shift+←` / `Shift+→` ile perde değiştirme, abone olunan bölüm listesindeki gibi burada da çalışır.
- Bir bölüm önizlenirken aynı bağlam menüsünde **Önizle** yerine **Önizlemeyi Durdur** görünür — bunu seçin ya da aynı bölümde tekrar `Enter`'a basarak durdurun.
- Önizleme sizi herhangi bir şeye abone etmez; yalnızca karar vermeden önce dinlemek içindir. Önizleme listesinin kendisi geçicidir — farklı bir arama sonucu seçtiğinizde hemen değişir ve gerçek aboneliklerinizin aksine hiçbir yerde kalıcı olarak saklanmaz.

### Abonelikleri Yönetme

Birkaç akış eklediğinizde bunlar **Abonelikler** listesinde görünür. Her girdi, akış başlığını ve mevcut bölüm sayısını gösterir.

- **Bir akış seçin**, bölümlerini alttaki listede görmek için. Abonelikler listesinin altındaki salt okunur **Akış ayrıntıları** metin kutusu; akış başlığını, yazarını, açıklamasını, bölüm sayısını ve URL'sini gösterir.
- **Bir akışı yenileyin** — seçip **Akışı Yenile** komutunu kullanın (bağlam menüsünden erişilebilir, aşağıya bakın) basarak en yeni bölümleri getirin. Podcastler sekmesini her açtığınızda tüm akışlar arka planda otomatik olarak yenilenir; böylece genellikle elle müdahale etmeden en yeni bölümleri görürsünüz.
- **Bir akışı kaldırın** — seçip `Delete` tuşuna basın ya da bağlam menüsünü kullanarak aboneliklerinizden kaldırın. Kaldırmadan önce onay istenir.

**Akışlar için bağlam menüsü:** Bir akışa sağ tıklayarak ya da onu seçip Uygulamalar tuşuna / `Shift+F10`'a basarak şu seçenekleri içeren bir menü açabilirsiniz:

- **Akışı Yenile** — yeni bölümleri şimdi getirir.
- **Ses Profilini bu Podcast için Kaydet** / **Ses Profilini sil** — bkz. [Podcast Ses Profili](#podcast-ses-profili).
- **Akışı Sil** — aboneliği siler.
- **Akış URL'sini Kopyala** — akış URL'sini panoya kopyalar.

### Bölümlere Göz Atma ve Çalma

Abonelikler listesinde bir akış seçin; bölümleri aşağıdaki **Bölümler** listesinde görünür. Her bölüm şunları gösterir:

- Bölüm numarası (1 = akıştaki en eski bölüm, en yeniye doğru sayılır).
- Yayın tarihi (varsa).
- Başlığı.
- Bölüm tamamen dinlendiyse bir **"Dinlendi"** ön eki.
- Bir süre son eki: hiç çalınmadıysa toplam süre, kısmen çalındıysa geçen süre/toplam süre.

**Çalma:**

- Bir bölüm seçip çalmaya başlamak için `Enter` veya `Boşluk`'a basın. Bölüm daha önce kısmen çalındıysa kaldığınız yerden devam eder.
- Bölüm çalarken satır güncellenmez — bu kasıtlıdır, böylece NVDA satırın üzerinde otururken onu tekrar tekrar okumaz. "Dinlendi" işareti ve süre, bölümü duraklattığınız veya bittiği anda hemen yenilenir; böylece görüntü önemli olduğu anda her zaman doğrudur, yalnızca çalma sırasında saniye saniye ilerlemez.
- Podcastler sekmesinde bir önceki / sonraki bölüme geçip hemen çalmak için `F3` / `F4` kullanın. Bölüm listesi odaklanmışken `←` / `→` da, ya da Podcastler sekmesinde herhangi bir yerde `Ctrl+←` / `Ctrl+→` de kullanılabilir — ikisi de aynı şekilde çalışır.
- Bölümleri çalmadan akışlar arasında geçmek için `Shift+F3` / `Shift+F4` kullanın.
- Bir bölüm çalarken `Boşluk`'a basarak oynatmayı duraklatabilir veya sürdürebilirsiniz.

**Oynatmaya devam etme:** freeAudio, her podcast bölümündeki konumunuzu otomatik olarak kaydeder — duraklattığınızda veya bölüm bittiğinde anında, dinlemeye devam ederken de arka planda her 15 saniyede bir; böylece bir çökme veya beklenmedik yeniden başlatma fazla ilerleme kaybettirmez. Oynatmayı durdurup daha sonra geri dönerseniz bölüm, kaydedilen konumdan devam eder. Bölümü sonuna kadar (son 3 saniye içinde) çalarsanız **"Dinlendi"** olarak işaretlenir ve devam etmez — bir dahaki sefere baştan başlar ve listede "Dinlendi" ön eki görünür.

**Bölümler için bağlam menüsü:** Bir bölüme sağ tıklayarak ya da onu seçip Uygulamalar tuşuna / `Shift+F10`'a basarak şu seçenekleri içeren bir menü açabilirsiniz:

- **Bölümü Oynat** — çalmaya başlar.
- **Bölümü İndir** — bölüm dosyasını kayıt klasörünüze indirir.
- **Ses Profilini bu Podcast için Kaydet** / **Ses Profilini sil** — akışın kendi bağlam menüsündekiyle aynı komutlardır; Abonelikler listesine geri dönmenize gerek kalmasın diye burada da bulunur. Yine de her zaman tüm podcast için tek bir profil kaydeder, yalnızca bu bölüm için ayrı bir profil değil — bkz. [Podcast Ses Profili](#podcast-ses-profili).
- **Bölüm URL'sini Kopyala** — doğrudan ses URL'sini panoya kopyalar.

### Bölümleri İndirme

Bir bölüm seçip **Bölümü İndir** düğmesine tıklayın (ya da bağlam menüsünü kullanın). Bölüm, kayıt klasörünüze indirilir (varsayılan olarak `Belgeler\freeAudio Recordings\`). Dosya adı, bölüm başlığına ve algılanan dosya uzantısına (`.mp3`, `.m4a`, `.ogg` vb.) dayanır. NVDA indirme başladığında ve bittiğinde bunu bildirir. Dosya zaten mevcutsa bilgilendirilirsiniz ve indirme atlanır.

### Bölümleri Filtreleme

Bölüm listesinin üzerinde bir **Filtrele** alanı bulunur. Yazdıkça bölüm listesi gerçek zamanlı olarak filtrelenir; başlığında yazılan metni içeren veya bölüm numarası tam olarak eşleşen bölümler gösterilir — böylece `47` yazmak, başlığında "47" hiç geçmese bile doğrudan 47. bölüme atlar. NVDA her değişiklikten sonra eşleşen bölüm sayısını bildirir. Filtre alanından `Aşağı` ok tuşuna basarak odağı doğrudan filtrelenmiş listeye taşıyabilirsiniz.

### Podcast Oynatma Ayrıntıları

Podcast bölümleri, **BASS arka ucu** kullanılarak çalınır (radyo akışları için kullanılan aynı motor ve bu sürümden itibaren freeAudio'nun kullandığı tek oynatma arka ucu). Bölümler kademeli olarak indirildiği ve konum atlanabilir olduğu için, bir podcast çalarken zaman kaydırma geri/ileri sarma kısayollarını (`Ctrl+Win+J`/`Ctrl+Win+K`) kullanarak bölüm içinde atlama yapabilirsiniz. Konum otomatik olarak kaydedilir, böylece daha sonra devam edebilirsiniz.

**Kademeli atlama:** Canlı radyonun sabit 15 saniyelik geri sarmasının aksine, bir podcast, sesli kitap veya müzik kutusu parçası içindeki atlama, tuşa nasıl bastığınıza göre ölçeklenir; böylece art arda basmaya gerek kalmadan küçük bir düzeltme yapabilir veya uzun bir mesafe atlayabilirsiniz:

- **Tuşu basılı tutmak** (otomatik tekrar) tekrar başına **5 saniye** geri veya ileri gider — bu kısayolun dosyalar için her zaman kullandığı küçük miktarla aynıdır.
- **Tek bir dokunuş** artık **12 saniye** atlar.
- Hızlıca yapılan **iki dokunuş** **1 dakika** atlar.
- **Üç veya daha fazla dokunuş** **5 dakika** atlar; aynı dokunuş dizisindeki ek dokunuşlar bunu daha da artırmaz.

Bir dokunuş, başka bir dokunuşun daha gelip gelmeyeceğini beklemek için gerçek atlamayı yapmadan önce kısa bir süre tutulur — bir dokunuş dizisinde yalnızca bir atlama gerçekleşir ve bu, ulaşılan son dokunuş sayısına göre boyutlandırılır; her dokunuşun miktarı toplanmaz. Bir atlamadan sonra NVDA, sadece "X saniye ileri/geri" demek yerine bölümdeki güncel geçen/kalan süreyi bildirir.

### Hassas Sarma (1 Saniye)

Küçük düzeltmeler için — örneğin az önce kaçırdığınız bir sözcüğü yeniden dinlemek gibi — freeAudio'da, tuşa nasıl bastığınıza bakılmaksızın her zaman tam olarak **1 saniye** ilerleyen ayrı bir komut çifti vardır:

- **`Ctrl+Win+Alt+J`** — Windows'un her yerinden 1 saniye geri.
- **`Ctrl+Win+Alt+K`** — Windows'un her yerinden 1 saniye ileri.
- **`Alt+←`** / **`Alt+→`** — aynı iki komut, İstasyon Tarayıcısı'nın içinde, herhangi bir sekmede.

Bir podcast bölümünde, sesli kitap bölümünde veya müzik kutusu parçasında bunlar normal sarma komutları gibi çalışır, yalnızca adım 1 saniyedir: NVDA ortaya çıkan geçen/kalan konumu duyurur; sesli kitap veya müzik kutusu klasöründe bölüm ve parça sınırları `Ctrl+Win+J` / `Ctrl+Win+K` için anlatıldığı gibi davranır (sonun ötesine ileri sarma sonraki bölüme veya parçaya geçer; başın ötesine geri sarma önce 0:00'da durur ve yalnızca 10 saniye içindeki ikinci bir geri sarma önceki bölüme veya parçaya döner).

Canlı bir radyo istasyonunda zaman kaydırma tamponunda 1 saniye ilerlerler. `Ctrl+Win+J` gibi, tamponun ayarlarda etkin olması gerekir ve ilk geri sarma canlı oynatmadan zaman kaydırmalı oynatmaya geçirir. Canlı kenara yaklaşık 2 saniye içinde biten bir ileri sarma canlıya döner ve "Canlıya dön" duyurusunu yapar.

**Oynatma hızı:** Podcast bölümlerinin, sesli kitapların ve müzik kutusu parçalarının oynatma hızını `Ctrl+Win+Shift+K` (hızlandır) ve `Ctrl+Win+Shift+J` (yavaşlat) ile ayarlayabilirsiniz. Hız, perde korunarak 0.1x artışlarla 0.5x ile 2.0x arasında değişir.

**Perde değişimi:** Oynatma hızından bağımsız olarak, bir podcast bölümünün, sesli kitabın veya müzik kutusu parçasının perdesini `Shift+Win+K` / `Shift+Win+J` ile yukarı veya aşağı kaydırabilirsiniz — bkz. [Perde Değişimi](#perde-değişimi-transpose).

**Devam ettirme ses efekti:** Bir bölüm kaydedilmiş konumundan devam ederken freeAudio, kaydedilen noktaya atlarken ayrı bir kanalda kısa bir kaset yükleme sesi çalar; böylece bu sırada bölümün kendi sesi 0:00'dan itibaren duyulur şekilde çalmaz. Bu, **İstasyon değiştirirken çapraz geçiş** ayarından bağımsızdır — o ayar yalnızca canlı radyo istasyonları arasında geçişi etkiler, podcast, sesli kitap veya müzik kutusu parçalarının devam ettirilmesini değil.

### Belirli Bir Zamana Gitme

Arama tuşlarıyla adım adım ilerlemek yerine bilinen bir konuma doğrudan atlamak için bir podcast bölümü, sesli kitap bölümü veya müzik kutusu parçası yüklüyken **`Ctrl+Win+G`** tuşlarına basın. Geçerli konumun seçili olarak yazılı geldiği küçük bir **Zamana git** penceresi açılır; üzerine yazmanız yeterlidir.

- Zamanı saat:dakika:saniye, dakika:saniye veya yalnızca saniye olarak yazın — örneğin `1:02:03`, `23:45` veya `90`. İlk sayı 59'dan büyük olabilir; bu nedenle `90:00` doksan dakika demektir, uzun sesli kitaplar için kullanışlıdır.
- Dosyanın uzunluğu biliniyorsa pencerede gösterilir. Yazdığınız zaman anlaşılamıyorsa ya da dosyanın sonuna eşit veya sonrasındaysa pencere nedenini açıklar ve yazdığınız metin alanda kalmış olarak açık kalır; düzeltebilirsiniz.
- Atlamak için `Enter`, yerinizden kıpırdamadan çıkmak için `Escape` tuşuna basın. NVDA ardından, diğer sarma işlemlerinden sonra olduğu gibi, geçen ve kalan süreyi bildirir.
- **Başa git** düğmesi (`Alt+B`), bir zaman yazmadan doğrudan geçerli dosyanın başına atlar.
- Pencere açıkken oynatma sürer. Atlama, bu arada oynatma ne kadar ilerlemiş olursa olsun tam olarak yazdığınız zamana gider.
- Arama tuşlarından farklı olarak `Ctrl+Win+G` hiçbir zaman önceki ya da sonraki sesli kitap bölümüne veya müzik kutusu parçasına geçmez — her zaman geçerli dosyanın içinde kalır. Yeni konum, her sarma işleminde olduğu gibi, devam etmek için hatırlanır.
- Canlı radyoda veya hiçbir şey çalmıyorken NVDA, Zamana git'in yalnızca podcast, sesli kitap ve müzik kutusu dosyaları için kullanılabildiğini söyler.

### Podcast Ses Profili

Abonelikler listesinde bir podcaste ya da onun herhangi bir bölümüne sağ tıklayıp **Ses Profilini bu Podcast için Kaydet**'i seçerek mevcut ses seviyesini, efektleri, EQ kazançlarını ve/veya oynatma hızını o podcaste özgü bir profil olarak kaydedebilirsiniz. O podcastin herhangi bir bölümü çaldığında kaydedilen ayarlar otomatik olarak uygulanır; global varsayılanların yerine geçer. Komut hem akışın hem de bölümün bağlam menüsünden erişilebilir olduğundan, Abonelikler listesine geri dönmeden ulaşabilirsiniz — her iki durumda da her zaman tüm podcast için tek bir profil kaydedilir, bölüm başına ayrı bir profil değil.

15 seçenekli bir iletişim kutusu tam olarak neyin kaydedileceğini seçmenizi sağlar:

- **Yalnızca ses düzeyi**
- **Yalnızca efektler**
- **Ses düzeyi ve efektler**
- **Ses düzeyi ve oynatma hızı**
- **Efektler ve oynatma hızı**
- **Yalnızca oynatma hızı**
- **Ses düzeyi, efektler ve oynatma hızı**
- **Yalnızca perde değişimi**
- **Ses seviyesi ve perde değişimi**
- **Efektler ve perde değişimi**
- **Oynatma hızı ve perde değişimi**
- **Ses seviyesi, efektler ve perde değişimi**
- **Ses seviyesi, oynatma hızı ve perde değişimi**
- **Efektler, oynatma hızı ve perde değişimi**
- **Ses seviyesi, efektler, oynatma hızı ve perde değişimi**

Yalnızca seçtiğiniz parçalar profile yazılır; dışarıda bıraktığınız her şey daha önce kaydedilmiş haliyle kalır. Örneğin, ses seviyesi/efekt profili zaten kayıtlı bir podcastte **Yalnızca oynatma hızı**'nı seçmek yalnızca hızı günceller, geri kalanına dokunmaz.

**Ses Profilini sil**, her iki bağlam menüsünden de podcastin kayıtlı profilini kaldırır. Yalnızca podcastin o an kayıtlı bir profili varsa etkindir.

### Podcast Veri Depolama

Abonelikleriniz, NVDA kullanıcı yapılandırma klasöründeki `freeAudio_podcasts.json` dosyasında saklanır. Bölüm konumları ayrı olarak aynı konumdaki `podcast_positions.json` dosyasında saklanır. Her iki dosya da düz JSON'dur ve yedeklenebilir veya başka bir bilgisayara aktarılabilir.

## Sesli Kitaplar (GETEM, LibriVox, Project Gutenberg ve Internet Archive)

freeAudio, dört kaynaktan kitap arayan, çalan ve indiren bir sesli kitap oynatıcısı içerir:

- **[GETEM](https://getem.boun.edu.tr/)** — Boğaziçi Üniversitesi Görme Engelliler Teknoloji ve Eğitim Laboratuvarı tarafından işletilen dijital kütüphane. Bir kitabın sesini akışla dinlemek veya indirmek için ücretsiz bir üyelik gerektirir (göz atmak gerektirmez) — aşağıdaki [Oturum Açma](#oturum-açma) bölümüne bakın.
- **[LibriVox](https://librivox.org/)** — gönüllülerin seslendirdiği, kamu malı sesli kitap projesi. Herhangi bir hesap veya oturum açma gerekmez; kataloğunun tamamı, ses dosyalarının kendisi dahil, kamu malıdır ve serbestçe erişilebilir.
- **Project Gutenberg Açık Sesli Kitap Koleksiyonu** — [archive.org](https://archive.org/) üzerinde barındırılan, insan ve bilgisayar tarafından seslendirilmiş kamu malı sesli kitaplar; Project Gutenberg metin kütüphanesinin tamamlayıcısıdır. LibriVox gibi, hesap veya oturum açma gerektirmez.
- **Internet Archive** — [archive.org](https://archive.org/) üzerine yüklenen, "audiobook" veya "podcast" etiketli ve LibriVox ya da Project Gutenberg tarafından zaten kapsanmayan sesli kitaplar. Bu, Türkçe dahil diğer dillerdeki sesli kitapları da getirir. Hesap veya oturum açma gerekmez. Bunlar bireylerin yüklemeleri olduğundan, bir kitabın bölümlerinin ve ayrıntılarının ne kadar eksiksiz olduğu öğeden öğeye değişebilir.

Dört kaynaktan gelen sonuçlar, ayrı bir sekme veya açılır liste olmadan tek bir birleşik **Arama sonuçları** listesinde ve tek bir birleşik **Kitaplık** listesinde birlikte görünür. Her kitabın kaynağı (GETEM, LibriVox, Project Gutenberg veya Internet Archive), başlığının yanında ve ayrıntılarında bir etiket olarak gösterilir; böylece hangisine baktığınızı her zaman anlayabilirsiniz. Herhangi bir kaynaktan kitapları tamamen aynı şekilde arayabilir, önizleyebilir, ekleyebilir, çalabilir ve indirebilirsiniz; çok bölümlü eserleri bölümler arası otomatik devam etme özelliğiyle oynatabilir ve kitapları çevrimdışı dinlemek için indirebilirsiniz — tümü tam erişilebilir şekilde.

Yalnızca bazılarını aramak isterseniz, **NVDA Menüsü → Tercihler → Ayarlar → freeAudio** bölümündeki **Sesli kitap kaynakları** onay kutuları listesinden her kaynak ayrı ayrı kapatılabilir. Varsayılan olarak dördü de açıktır.

> **Not:** Bir GETEM kitabını dinlemek için ücretsiz bir GETEM üyeliği gereklidir. GETEM kataloğuna göz atmak için hesap gerekmez, ancak bir GETEM kitabının sesini çözmek ve oynatmak için gereklidir — aşağıdaki [Oturum Açma](#oturum-açma) bölümüne bakın. LibriVox, Project Gutenberg ve Internet Archive kitapları hiçbir zaman hesap gerektirmez.

### Sesli Kitaplar Sekmesine Erişim

İstasyon tarayıcısını `Ctrl+Win+R` ile açın ve **Sesli Kitaplar** sekmesine geçmek için `Ctrl+Tab` veya `Alt+7` kullanın. Sekme üç ana alandan oluşur:

1. **Arama** — etkin olan tüm katalogları birden aramak için bir metin alanı ve arama yapıldığında görünen bir sonuç listesi.
2. **Kitaplık** — her üç kaynaktan da eklediğiniz kitapların listesi; burada oynatabilir, indirebilir ve yönetebilirsiniz. Doğrudan altındaki **Yer imleri** listesi, seçili kitabın yer imlerini gösterir — bkz. [Yer İmleri](#yer-i̇mleri).
3. **Ayrıntılar** — her iki listede de seçili olan kitabın kaynağını, başlığını, yazarını, seslendireni, yayıncısını, biçimini, bölüm sayısını, açıklamasını ve katalog URL'sini gösteren salt okunur bir kutu.

### Oturum Açma

GETEM, kataloğun kendisi özgürce taranabilse de, bir kitabın gerçek sesini akışla iletmek veya indirmek için kayıtlı bir üye olmayı gerektirir. GETEM kullanıcı adınızı ve şifrenizi **NVDA Menüsü → Tercihler → Ayarlar → freeAudio** bölümüne bir kez girin; bunlar diskte (Windows Veri Koruma API'si aracılığıyla, Windows kullanıcı hesabınıza bağlı olarak) şifrelenmiş olarak saklanır ve daha sonra otomatik olarak yeniden kullanılır. Kimlik bilgilerini girmeden bir GETEM kitabını oynatmaya veya indirmeye çalışırsanız, freeAudio önce bunları Ayarlar'a eklemenizi söyler.

LibriVox, Project Gutenberg ve Internet Archive'da herhangi bir oturum açma adımı yoktur — sonuçları ve sesi hiçbir kimlik bilgisi girmeden hemen arayabilir, önizleyebilir, çalabilir ve indirebilirsiniz.

### Sesli Kitapları Arama

Arama alanına bir arama terimi yazın ve `Enter`'a basın. freeAudio, Ayarlar'da açık olan kaynakları arar ve sonuçları tek bir listede birleştirir:

- **GETEM**, başlık, yazar, seslendiren, konu ve yayıncı alanlarının tümünde aynı anda aranır; çünkü GETEM'in kendi arama formu bunların hepsini birlikte daraltmayı destekler, tek bir aramayla herhangi birinde arama yapmayı değil. Yalnızca gerçekten sesli olarak mevcut olan eserler (insan veya bilgisayar sesi, sesli betimleme, radyo tiyatrosu, DAISY konuşan kitaplar vb.) gösterilir; braille, büyük puntolu ve diğer ses dışı biçimler otomatik olarak filtrelenir.
- **LibriVox**, kamu malı kataloğunda başlık veya yazar/seslendiren alanına göre aranır.
- **Project Gutenberg**, archive.org üzerindeki Açık Sesli Kitap Koleksiyonu'nda başlık veya yazara göre aranır.
- **Internet Archive**, archive.org üzerinde "audiobook" veya "podcast" etiketli ses öğeleri arasında başlık veya yazara göre aranır. LibriVox ve Project Gutenberg başlıkları bu sonuçların dışında tutulur; böylece hiçbir kitap iki kez görünmez.

LibriVox, Project Gutenberg ve Internet Archive aramaları önce yazdığınız sözcükleri aynen dener. Yalnızca bu hiçbir şey bulmazsa daha toleranslı eşleştirmeye geçer: "Moonstone, The" gibi bir başlık aynı zamanda "The Moonstone" olarak, "Doyle, Arthur Conan" biçiminde yazılmış bir yazar da "Arthur Conan Doyle" olarak denenir, unvanlar ve noktalama yok sayılır ve son olarak her sözcük başlık ve yazar içinde tek başına eşleştirilir.

Bir kitabın katalog/ayrıntı sayfası URL'sini doğrudan arama alanına yapıştırmak (bir GETEM katalog sayfası veya bir LibriVox, Project Gutenberg ya da Internet Archive başlığı için bir archive.org "details" sayfası), anahtar kelime araması yapmak yerine o tek kitabı doğrudan çözer. Bir archive.org sayfası sesli kitap değilse freeAudio bunu söyler.

NVDA, toplamda kaç sesli kitap bulunduğunu bildirir.

Seçilen sonuçla ilgili bilgiler — yazar, seslendiren, yayıncı, biçim ve bölüm sayısı — aşağıdaki ayrıntı kutusunda gösterilir.

**Önizleme:** Bir sonucu seçin ve `Boşluk` tuşuna basın veya bağlam menüsünü (Uygulamalar tuşu / `Shift+F10` veya sağ tık) açıp **Önizle**'yi seçerek ilk bölümünden itibaren kitaplığa eklemeden oynatmaya başlayın. Bir kitap önizlenirken, aynı bağlam menüsünde yerine **Önizlemeyi Durdur** görünür — bunu seçin veya tekrar `Boşluk`'a basarak durdurun. Bir kitabı önizlemek dinleme konumunuzu kaydetmez; kalınan yer takibi yalnızca kitaplıktaki kitaplar için geçerlidir.

**Kitaplığa ekleme:** Bir sonucu seçin ve `Enter`'a basın veya bağlam menüsünü kullanıp **Kitaplığa Ekle**'yi seçerek ekleyin. freeAudio kitap zaten oradaysa bunu bildirir.

### Kitaplık

Eklediğiniz kitaplar, başlık, yazar ve biçimi gösteren **Kitaplık** listesinde görünür. Birini seçmek ayrıntılarını aşağıda gösterir.

- Seçili kitabı oynatmak için `Enter` veya `Boşluk`'a basın. Hiçbir şey yüklenmemişse `Boşluk` başlatır; zaten bir şey çalıyorsa `Boşluk` bunun yerine duraklatır, oynatıcının geri kalanıyla eşleşir.
- Bir kitabın **bölümleri** arasında geçmek için `F3` / `F4`, **kitaplar** arasında geçmek için `Shift+F3` / `Shift+F4` kullanın — bkz. aşağıdaki [Bölümler ve Kitaplar Arasında Geçiş](#bölümler-ve-kitaplar-arasında-geçiş).

**Kitaplık girişleri için bağlam menüsü:** Bir kitaba sağ tıklayın veya seçip Uygulamalar tuşuna / `Shift+F10`'a basarak şu seçenekleri içeren bir menü açın:

- **Medyayı Oynat** — oynatmaya başlar, `Enter` ile aynı.
- **Kitabı İndir** — kitabın her bölümünü indirir; aşağıdaki [Sesli Kitapları İndirme](#sesli-kitapları-i̇ndirme) bölümüne bakın.
- **URL'yi Kopyala** — kitabın katalog sayfası URL'sini panoya kopyalar (GETEM kitapları için GETEM katalog sayfası, LibriVox, Project Gutenberg veya Internet Archive kitapları için archive.org ayrıntı sayfası).
- **Ses Profilini bu Kitap için Kaydet** / **Ses Profilini sil** — bkz. aşağıdaki [Sesli Kitap Ses Profili](#sesli-kitap-ses-profili).
- **Kitaplıktan Kaldır** — kitabı kitaplığınızdan siler.

Birden fazla kitabı aynı anda işaretleyip hepsini birlikte kaldırabilirsiniz — bkz. Favoriler altındaki [Birden Fazla Öğeyi İşaretleme ve Kaldırma](#birden-fazla-öğeyi-i̇şaretleme-ve-kaldırma).

### Bölümler ve Kitaplar Arasında Geçiş

Sesli kitaplar, Podcast'ler ve Müzik Kutusu sekmeleriyle aynı düzeni izler: yalın tuşlar çalan kitabın içinde, `Shift`'li tuşlar ise kitaplar arasında gezinir.

| Nerede | Önceki / sonraki bölüm | Önceki / sonraki kitap |
|---|---|---|
| Sesli Kitaplar sekmesi | `F3` / `F4`; kitaplık veya yer imi listesinde `Ctrl+←` / `Ctrl+→` | `Shift+F3` / `Shift+F4` |
| İstasyon Tarayıcısı kapalıyken | `Ctrl+Win+F3` / `Ctrl+Win+F4` | `Ctrl+Win+Shift+F3` / `Ctrl+Win+Shift+F4` |
| [Komut katmanı](#komut-katmanı) | `Z` / `B` | `S` / `D` |

**Tek dosyadan oluşan kitapların** gerçek bölümleri yoktur; freeAudio bunlarda **30 dakikalık bölümler** hâlinde gezinir. Örneğin 2 saat 10 dakikalık bir kitap 5 bölümden oluşur; sonuncusu 10 dakikadır.

- Bir bölüme geçmek dosyada o noktaya atlar ve NVDA bölüm numarasını duyurur, örneğin "Ayrım 3 / 5". İstasyon bilgisi (`Ctrl+Win+I`) duyurusu da bu sırayla biter.
- "Önceki bölüm", bulunduğunuz bölümde 5 saniyeden fazla ilerlediyseniz o bölümün başına döner; aksi hâlde bir önceki bölüme geçer.
- Komut katmanında yazdığınız numara o bölümü çalar; `Numpad1` / `Numpad3` 10 bölüm atlar.
- Atlama başarısız olursa, örneğin o nokta henüz indirilmediyse, NVDA "Bölüme atlanamadı" der. Biraz sonra yeniden deneyin.

### Oynatma ve Devam Etme

Çok bölümlü bir eser, oynatıcıda tek bir öğe olarak ele alınır — nasıl sunulursa sunulsun, bir podcast bölümünün tek bir öğe olması gibi. freeAudio en son hangi bölümü dinlediğinizi hatırlar ve o kitabı bir dahaki sefere oynattığınızda oradan otomatik olarak devam eder, NVDA'yı yeniden başlatsanız bile.

Bir bölüm bittiğinde freeAudio, aynı kitabın bir sonraki bölümünü otomatik olarak başlatır — elle seçmenize gerek yoktur. Bu, o sırada İstasyon Tarayıcısı penceresi kapalı olsa bile gerçekleşir; Kitaplık listesinde gösterilen "şu an çalıyor" bölümü, pencere bir dahaki sefere açıldığında otomatik olarak güncellenir.

Oynatma, bölümün tamamını önce indirmek yerine küçük bir yerel aktarıcı üzerinden akar, böylece dinleme ilk baytlar gelir gelmez başlar — podcastlerin kullandığı aynı anında başlama davranışı. Tüm olağan oynatıcı kontrolleri (duraklat, ses seviyesi, zaman kaydırma, oynatma hızı, perde değişimi, çıkış aygıtı vb.) bir sesli kitapta, bir istasyon veya podcast bölümünde olduğu gibi çalışır.

Podcastlerde olduğu gibi, bir kitabı kayıtlı konumundan devam ettirmek de freeAudio kaydedilen noktaya atlarken kısa bir kaset yükleme sesi çalar — bkz. [Podcast Oynatma Ayrıntıları](#podcast-oynatma-ayrıntıları) bölümündeki **Devam ettirme ses efekti** notu.

### Sesli Kitap Ses Profili

Kitaplık listenizde bir kitaba sağ tıklayıp **Ses Profilini bu Kitap için Kaydet**'i seçerek mevcut ses seviyesini, efektleri, EQ kazançlarını ve/veya oynatma hızını o kitaba özgü bir profil olarak kaydedebilirsiniz. Kitap (veya onun herhangi bir bölümü) çaldığında kaydedilen ayarlar otomatik olarak uygulanır; global varsayılanların yerine geçer. Bu, yukarıdaki [Podcast Ses Profili](#podcast-ses-profili) ile tamamen aynı şekilde çalışır; aynı kayıt seçenekleri (herhangi bir kombinasyonda ses seviyesi, efektler ve/veya oynatma hızı) ve aynı kısmi güncelleme davranışı geçerlidir.

**Ses Profilini sil**, kitabın kayıtlı profilini kaldırır; yalnızca kitabın o an kayıtlı bir profili varsa etkindir.

### Sesli Kitapları İndirme

Kitaplıktan bir kitap seçin ve bağlam menüsünden **Kitabı İndir**'i seçerek her bölümü, kayıt klasörünüzün içinde (varsayılan olarak `Belgeler\freeAudio Recordings\`) kitabın adıyla adlandırılmış kendi klasörüne kaydedin. Dosyalar, GETEM'in kendilerine ne ad verdiğine bakılmaksızın, bölümler her zaman dinleme sırasına göre sıralanacak şekilde numaralandırılır. NVDA, indirme tamamlandığında kaç bölümün kaydedildiğini bildirir; bir bölüm başarısız olursa, sayının yanında son hata rapor edilir.

### Sesli Kitaplar İçin Doğrudan Klavye Kısayolları

Sesli Kitaplar kitaplığınızdaki her kitap — GETEM, LibriVox, Project Gutenberg veya Internet Archive'den olsun — NVDA'nın Girdi Hareketleri iletişim kutusunda **freeAudio Sesli Kitaplar** kategorisinde ayrı bir script olarak kayıtlıdır; tıpkı [Favori İstasyonlar İçin Doğrudan Klavye Kısayolları](#favori-i̇stasyonlar-i̇çin-doğrudan-klavye-kısayolları) ve [Müzik Kutusu Öğeleri İçin Doğrudan Klavye Kısayolları](#müzik-kutusu-öğeleri-i̇çin-doğrudan-klavye-kısayolları) bölümlerindeki gibi. İstediğiniz kitaba herhangi bir klavye kısayolu atayabilir ve önce tarayıcı penceresini açmanıza gerek kalmadan her yerden basabilirsiniz. Varsayılan olarak hiçbir kısayol atanmış değildir.

Kısayol atamak için:

1. NVDA Menüsü → Tercihler → Girdi Hareketleri'ni açın.
2. **freeAudio Sesli Kitaplar** kategorisini genişletin.
3. Kitabı adıyla bulun (her girdi "*kitap adı* playback shortcut" biçiminde adlandırılır), seçin ve **Ekle** düğmesine basın.
4. İstediğiniz tuş kombinasyonuna basın ve onaylayın.

Kısayol kitabı hemen başlatır ve en son dinlediğiniz bölümden devam eder; bölüm içindeki konum, kitabı kitaplık listesinden çaldığınızdaki gibi geri yüklenir. Kitabın bölüm listesi henüz alınmamışsa NVDA kitap adıyla birlikte yüklendiğini bildirir ve hazır olur olmaz oynatma başlar (GETEM kitabı için kayıtlı girişiniz gerekir — bkz. [Oturum Açma](#oturum-açma)). Bir bölüm bittiğinde sonraki kendiliğinden başlar; İstasyon Tarayıcısı açık da olsa kapalı da olsa.

Kitaplığa bir kitap eklediğinizde ya da kitaplıktan çıkardığınızda **freeAudio Sesli Kitaplar** kategorisi hemen güncellenir. Bir kitap kaldırılırsa girişi kaybolur ve ona atanmış kısayol NVDA tarafından otomatik olarak temizlenir; eski bir kısayol yine de tetiklenirse NVDA kitabın artık kitaplıkta olmadığını söyler.

### Sesli Kitap Veri Depolama

Sesli Kitaplar sekmesinde birleşik gösterilseler de, her kaynak kendi kitaplık dosyasını ayrı tutar. GETEM kitaplığınız (eklenen kitaplar ve dinleme ilerlemeleri) `freeAudio_getem_library.json` dosyasında, LibriVox kitaplığınız ayrı olarak `freeAudio_librivox_library.json` dosyasında, Project Gutenberg kitaplığınız ayrı olarak `freeAudio_gutenberg_library.json` dosyasında ve Internet Archive kitaplığınız ayrı olarak `freeAudio_archive_audiobooks_library.json` dosyasında saklanır — dördü de NVDA kullanıcı yapılandırma klasöründedir. Şifrelenmiş GETEM kimlik bilgileriniz aynı konumdaki `freeAudio_getem_credentials.bin` dosyasında ayrı olarak saklanır ve yalnızca bunları kaydeden Windows kullanıcı hesabı tarafından şifresi çözülebilir. LibriVox, Project Gutenberg ve Internet Archive hesap gerektirmediğinden bunlara karşılık gelen bir kimlik bilgisi dosyası yoktur.

## Yerel Müzik Kutusu

freeAudio'nun **Müzik Kutusu** sekmesi, bilgisayarınızda zaten bulunan ses dosyalarını iki farklı yolla çalmanıza olanak tanır: herhangi bir bağlı sürücüyü dosya adına göre arayabilir veya dosya ve klasörlerden kalıcı, kişisel bir kütüphane oluşturabilirsiniz. Buradan çalınan her parça, bir podcast ya da sesli kitap gibi davranır — otomatik devam etme, kademeli geri/ileri sarma, oynatma hızı, perde değişimi ve öğe başına ses profilleri tamamen aynı şekilde çalışır.

### Müzik Kutusu Sekmesine Erişim

İstasyon tarayıcısını `Ctrl+Win+R` ile açın ve `Ctrl+Tab` veya `Alt+8` ile **Müzik Kutusu** sekmesine geçin; ya da Windows'ta herhangi bir yerden genel kısayol `Ctrl+Win+U` ile doğrudan açın. Sekme üç ana bölümden oluşur:

1. **Cihazlarınızda arayın** — bağlı ve hazır durumdaki her sürücüyü tarayarak dosya adında yazdığınız metni içeren ses dosyalarını bulan bir metin alanı. Aramayı başlatmak için `Enter`'a basın.
2. **Arama sonuçları** — bir arama yapıldıktan sonra görünen ve eşleşen dosyaları listeleyen liste. O ana kadar gizlidir; böylece aranacak bir şey olmadığında sekme dağınık görünmez.
3. **Müzik Kutusu ve Parçalar** — eklediğiniz öğelerin kalıcı listesi ve hemen altında seçili öğedeki parçaların listesi (bir dosya öğesinde yalnızca o dosya; bir klasör öğesinde içinde bulunan tüm ses dosyaları). Parçalar listesini bir **Yer imleri** listesi izler ve seçili parçanın yer imlerini gösterir — bkz. [Yer İmleri](#yer-i̇mleri).

**Dosya Ekle…**, **Klasör Ekle…**, **Müzik Kutusundan Çıkar**, **Müzik kutusunu dışa aktar...** ve **Müzik kutusunu içe aktar...** düğmeleri sekmenin en altında yer alır.

### Disk Üzerinde Dosya Arama

**Cihazlarınızda arayın** alanına dosya adının herhangi bir bölümünü yazın ve `Enter`'a basın. freeAudio bağlı her sürücüyü — sabit diskler, USB sürücüler, hafıza kartları — tarayarak dosya adında arama metnini içeren ses dosyalarını (`.mp3`, `.wav`, `.ogg`, `.flac`, `.m4a`, `.m4b`, `.aac`, `.wma`, `.opus` ve birkaç biçim daha) arar. Arama arka planda çalışır, böylece NVDA yanıt vermeye devam eder. Ağ sürücüleri varsayılan olarak atlanır; çünkü bir ağ paylaşımını aramak bir saniyelik aramayı dakikalar süren bir aramaya dönüştürebilir ya da paylaşıma ulaşılamıyorsa takılıp kalabilir. Bunları dahil etmek için ayarlarda **Müzik kutusu için arama yaparken ağ sürücülerini de dahil et** seçeneğini açın.

Büyük bir diskteki arama biraz zaman alabilir. NVDA yaklaşık her 10 saniyede bir aramanın hâlâ sürdüğünü ve şimdiye kadar kaç dosyanın denetlendiğini duyurur. Her sonuç, dosya adını ve ardından içinde bulunduğu klasörü gösterir; örneğin `song.mp3 – D:\Music\Album`.

- Bir arama sonucunda **Boşluk**, önizlemeyi başlatır — normal oynatıcı üzerinden çalmaya başlar. Aynı dosya üzerinde tekrar **Boşluk**'a basmak önizlemeyi durdurur.
- Bir arama sonucunda **Enter**, dosyayı müzik kutusu'na ekler.
- Bağlam menüsü (Uygulamalar tuşu / `Shift+F10` veya sağ tık) aynı iki eylemi sunar: **Önizle** / **Önizlemeyi Durdur** ve **Müzik Kutusu'na Ekle**.
- Yeni bir arama başlatmak, hâlâ çalışan aramayı iptal eder; böylece büyük bir sürücüdeki yavaş bir arama, yeni bir aramayı geciktirmez.

### Müzik Kutusu Oluşturma

Müzik Kutusu listesi kalıcı, kişisel kütüphanenizdir. İki tür öğe eklenebilir:

- **Dosya Ekle…** — bir veya daha fazla ses dosyasını tek seferde ekleyebileceğiniz bir dosya seçici açar.
- **Klasör Ekle…** — tek seferde birden fazla klasör seçebileceğiniz bir klasör seçici açar. Seçilen her klasörün içinde (alt klasörleri dahil) bulunan her ses dosyası, o klasörün **parçalarından** biri olarak işlenir. Her klasör, Müzik Kutusu listenizde kendi tek girişi olarak eklenir; içindeki dosyalar o klasör seçiliyken Parçalar listesinde görünür. Seçici kapandığında NVDA kaç klasör eklendiğini bildirir.
- **Müzik Kutusundan Çıkar** — seçili öğeyi Müzik Kutusu'ndan siler. Bir klasör öğesini kaldırmak, diskteki dosyaları silmez; yalnızca klasörü unutur. Birden fazla öğeyi aynı anda işaretleyip hepsini birlikte kaldırabilirsiniz — bkz. Favoriler altındaki [Birden Fazla Öğeyi İşaretleme ve Kaldırma](#birden-fazla-öğeyi-i̇şaretleme-ve-kaldırma).

Müzik Kutusu listeniz otomatik olarak kaydedilir, böylece NVDA'yı yeniden başlatsanız da korunur. Klasör içerikleri isteğe bağlı olarak taranır ve önbelleğe alınır; böylece çok büyük koleksiyonlarda bile klasör eklemek anlıktır — tam tarama, o klasörü ilk seçtiğinizde yapılır. freeAudio dışında bir klasöre dosya eklerseniz, klasörün bağlam menüsündeki **Klasörü Yeniden Tara** öğesini kullanarak bunları alabilirsiniz.

### Windows Gezgini'nden Öğe Ekleme

Yalnızca Windows Gezgini'nin dosya listesinde bir dosya veya klasör odaklanmışken kullanılabilen iki komut daha (Adres çubuğu, klasör ağacı, şerit veya arama kutusu değil, Ayrıntılar/Simgeler listesi), yukarıdaki Dosya Ekle…/Klasör Ekle… iletişim kutularını tamamen atlamanıza olanak tanır:

- **Odaklanan dosyayı freeAudio ile çal** — vurgulanan ses dosyasını, halihazırda Müzik Kutusu listenizde olmasına gerek kalmadan doğrudan çalar. Yalnızca dosyalarda çalışır; bir klasörde kullanıldığında size klasörü bunun yerine müzik kutusuna eklemenizi söyler.
- **Odaklanan öğeyi freeAudio müzik kutusuna ekle** — vurgulanan dosya veya klasörü, yukarıdaki **Dosya Ekle…** veya **Klasör Ekle…** seçeneklerini kullanmışsınız gibi Müzik Kutusu listenize ekler.

Her iki komuta da varsayılan olarak atanmış bir tuş yoktur. NVDA Menüsü → Tercihler → Girdi Hareketleri → freeAudio bölümünden **bir Dosya Gezgini penceresi içinde odaklanmışken** bir tuş atayın.

### Müzik Kutusu'ndan Çalma

- Bir Müzik Kutusu öğesinde **Enter**, öğeyi doğrudan çalar: bir dosya öğesiyse dosyanın kendisini; bir klasör öğesiyse klasörü sırayla — Parçalar listesinde vurgulanan parçadan ya da hiçbiri vurgulanmamışsa klasörün en son kaldığı yerden (hiç çalınmadıysa ilk parçadan) başlayarak. Bir parça bittiğinde klasördeki sonraki parça kendiliğinden başlar.
- Bir Müzik Kutusu öğesinde **Boşluk**, çalan bir şey varsa oynatmayı duraklatır; yoksa odaklanan öğeyi çalar.
- Parçalar listesinde **Enter** veya **Boşluk**, odaklanan parçayı çalar. Zaten bir şey çalıyorsa **Boşluk** önce duraklatır. Bu şekilde başlatılan parça tek başına çalar ve bittiğinde sonraki parçaya geçmez; kesintisiz çalma için `F3` / `F4` kullanın veya klasör öğesinin kendisini çalın.
- Müzik Kutusu sekmesinde **F3 / F4**, seçili öğedeki parçalar arasında gezinir ve hemen çalar. Klasör öğesinde parça klasörün bir parçası olarak çalınır; böylece bittiğinde sonraki parçalar yine kendiliğinden başlar.
- **Shift+F3 / Shift+F4**, Müzik Kutusu listesindeki öğeler (dosya ve klasörler) arasında gezinir — Podcastler sekmesinde bu tuşların akışlar arasında gezinmesine karşılık gelir.
- **Ctrl+← / Ctrl+→**, öğeler veya parçalar listesi odaklanmışken, F3/F4'ün parça listesi üzerindeki davranışıyla aynıdır — önceki / sonraki parça; klasörde otomatik devam eder.
- İstasyon Tarayıcısı kapalıyken `Ctrl+Win+F3` / `Ctrl+Win+F4` (önceki / sonraki parça) ve `Ctrl+Win+Shift+F3` / `Ctrl+Win+Shift+F4` (önceki / sonraki öğe) aynı işi yapar — bkz. [Tarayıcı Kapalıyken Öğeleri Atlama](#tarayıcı-kapalıyken-öğeleri-atlama).

### Müzik Kutusu Oynatma Ayrıntıları

Müzik Kutusu'ndan çalınan her parça, tam yerel-medya davranışına sahiptir:

- **Devam etme:** freeAudio her parçadaki konumunuzu hatırlar; duraklattığınızda ve çalma sırasında düzenli aralıklarla kaydeder ve aynı parçayı yeniden çaldığınızda oradan devam eder — NVDA'yı yeniden başlatsanız bile.
- **Otomatik sonraki parça:** Klasörün bir parçası olarak çalınan bir parça bittiğinde, İstasyon Tarayıcısı açık olsun ya da olmasın, o klasördeki sonraki parça kendiliğinden başlar; parçaları `F3` / `F4` veya `Ctrl+Win+F3` / `Ctrl+Win+F4` ile atladıktan sonra da böyle devam eder. Son parça bittiğinde klasörün kayıtlı konumu temizlenir ve klasör bir sonraki sefer ilk parçadan başlar. Son parçada elle "sonraki"ne basmak bunu temizlemez.
- **Kademeli atlama:** `Ctrl+Win+J` / `Ctrl+Win+K`, parça içinde podcast ve sesli kitaplardakiyle aynı dokunuş/basılı-tutma ölçeklemesiyle atlar — basılı tutma tekrar başına 5 saniye, bir dokunuş 12 saniye, iki dokunuş 1 dakika, üç veya daha fazla dokunuş 5 dakika. `Ctrl+Win+Alt+J` / `Ctrl+Win+Alt+K` tam olarak 1 saniye sarar — bkz. [Hassas Sarma (1 Saniye)](#hassas-sarma-1-saniye).
- **Zamana git:** `Ctrl+Win+G` bir zaman ister (saat:dakika:saniye, dakika:saniye veya saniye) ve geçerli parça içinde doğrudan oraya atlar — bkz. [Belirli Bir Zamana Gitme](#belirli-bir-zamana-gitme).
- **Oynatma hızı:** `Ctrl+Win+Shift+J` / `Ctrl+Win+Shift+K`, hızı 0.5x ile 2.0x arasında 0.1x adımlarla, perde korunarak ayarlar.
- **Perde değişimi:** `Shift+Win+J` / `Shift+Win+K`, hızı değiştirmeden perdeyi kaydırır — bkz. [Perde Değişimi](#perde-değişimi-transpose).


> **Not:** Zaman kaydırma tamponu (canlı radyoyu geri sarmak için kullanılır) Müzik Kutusu parçaları için kasıtlı olarak **başlatılmaz** — bunlar zaten atlanabilir yerel dosyalardır, dolayısıyla arka plan yakalamanın bir amacı yoktur ve yalnızca disk alanı tüketir. Geri ve ileri sarma yine de çalışır, çünkü doğrudan çalınan dosya üzerinde işlem yaparlar.

### Müzik Kutusu Öğelerini Yeniden Adlandırma

Özel bir görünen ad vermek için bir Müzik Kutusu öğesinin bağlam menüsünden (Uygulamalar tuşu / `Shift+F10`) **Yeniden Adlandır…** seçeneğini seçin. Özel ad, Müzik Kutusu listesinde dosya veya klasör adının yerini alır ve öğe M3U'ya aktarılırken `#EXTINF` satırına yazılır (aşağıdaki [Müzik Kutusu Kütüphanesini Dışa ve İçe Aktarma](#müzik-kutusu-kütüphanesini-dışa-ve-i̇çe-aktarma) bölümüne bakın). Özel adı temizleyip özgün dosya veya klasör adına dönmek için alanı boş bırakın.

### Müzik Kutusunu Gruplara Ayırma

Müzik Kutusu öğeleri bir gruba ait olabilir; bu, listede öğe adının ardından "— Grup" sonekiyle gösterilir, tıpkı [Favorileri Gruplara Ayırma](#favorileri-gruplara-ayırma) bölümündeki gibi:

- Bir veya daha fazla öğeyi `.` ile işaretleyin (yukarıdaki [Birden Fazla Öğeyi İşaretleme ve Kaldırma](#birden-fazla-öğeyi-i̇şaretleme-ve-kaldırma) bölümüne bakın), ardından bağlam menüsünden **Grup ata...** seçeneğini seçip bir grup adı yazın. İşaretli öğeleri grubundan çıkarmak için alanı boş bırakın. Hiçbir şey işaretli değilse komut o an seçili öğeye uygulanır.
- Müzik Kutusu listesinin üzerindeki Filtre alanı da, Favorilerde olduğu gibi grup adlarıyla eşleşir.

### Müzik Kutusunu Yeniden Sıralama

Müzik Kutusu listesinde bir öğe seçiliyken `virgül` tuşuna basarak taşıma moduna girin — bir bip sesi duyarsınız. Ok tuşlarıyla hedef konuma gidin, ardından `virgül` tuşuna tekrar basın. Öğe seçilen konuma yerleştirilir ve yeni sıra anında kaydedilir. Aynı konumda tekrar `virgül` tuşuna basılması taşımayı iptal eder.

### Müzik Kutusu Kütüphanesini Dışa ve İçe Aktarma

Müzik Kutusu sekmesi, sekmenin en altında kütüphanenizi yedeklemenizi ve geri yüklemenizi sağlayan iki düğme içerir:

**Müzik kutusunu dışa aktar...** — tüm Müzik Kutusu listenizi bir dosyaya kaydeder. Kaydetme iletişim kutusunda iki format arasından seçim yapabilirsiniz:

- **JSON** (`.json`) — her öğenin yolunu, özel adını, grubunu ve kayıtlı ses profilini koruyan eksiksiz bir yedek. Kütüphanenizi daha sonra geri yüklemek veya başka bir bilgisayara taşımak için önerilir.
- **M3U çalma listesi** (`.m3u`) — çoğu medya oynatıcısıyla uyumlu daha hafif bir format; her öğenin yolunu, varsa özel adıyla birlikte önceki bir `#EXTINF` satırında listeler. Gruplar ve ses profilleri M3U'ya dahil edilmez; bu nedenle M3U'dan geri yükleme bu ayrıntıları kaybettirir.

**Müzik kutusunu içe aktar...** — daha önce dışa aktarılmış bir JSON veya M3U dosyasından öğeleri yükler. Dosyayı seçtikten sonra öğelerin nasıl ekleneceği sorulur:

- **Evet (Birleştir)** — içe aktarılan öğeleri mevcut kütüphanenize, var olan hiçbir öğeyi silmeden ekler. Yolu kütüphanenizdeki bir öğeyle eşleşen öğeler tekrar eklenmez.
- **Hayır (Değiştir)** — mevcut Müzik Kutusu listesini tamamen temizler ve dosyadaki içerikle değiştirir.
- **İptal** — herhangi bir değişiklik yapmadan tarayıcıya döner.

### Müzik Kutusu Öğeleri İçin Doğrudan Klavye Kısayolları

Müzik Kutusu listenizdeki her öğe, NVDA'nın Girdi Hareketleri iletişim kutusunda **freeAudio Müzik Kutusu** kategorisinde ayrı bir script olarak kayıtlıdır; tıpkı [Favori İstasyonlar İçin Doğrudan Klavye Kısayolları](#favori-i̇stasyonlar-i̇çin-doğrudan-klavye-kısayolları) bölümündeki gibi. İstediğiniz öğeye herhangi bir klavye kısayolu atayabilir ve önce tarayıcı penceresini açmanıza gerek kalmadan her yerden basabilirsiniz.

Kısayol atamak için:

1. NVDA Menüsü → Tercihler → Girdi Hareketleri'ni açın.
2. **freeAudio Müzik Kutusu** kategorisini genişletin.
3. Öğeyi adıyla bulun, seçin ve **Ekle** düğmesine basın.
4. İstediğiniz tuş kombinasyonuna basın ve onaylayın.

Kısayol öğeyi hemen çalar — dosya öğesiyse dosyanın kendisini, klasör öğesiyse klasörün en son kaldığı parçayı (hiç çalınmadıysa ilk parçasını); ardından sonraki parçalar, İstasyon Tarayıcısı kapalıyken bile kendiliğinden çalar. Öğe daha sonra Müzik Kutusu'ndan kaldırılırsa kategorideki girişi kaybolur ve atanmış kısayol NVDA tarafından otomatik olarak temizlenir. Yeni bir öğe eklendiğinde kategoride hemen görünür — Girdi Hareketleri iletişim kutusunun yeniden açılması gerekmez.

## Yer İmleri

Yer imleri, bir **sesli kitap bölümünde**, bir **podcast bölümünde** veya bir **müzik kutusu parçasında** bir noktayı işaretlemenizi ve sonra oraya geri dönmenizi sağlar. Dönülecek sabit konumları olmadığı için canlı radyo istasyonlarında kullanılamazlar.

### Yer İmi Ekleme

- Geçerli oynatma konumuna yer imi eklemek için Windows'ta her yerden **`Ctrl+Win+F12`**, İstasyon Tarayıcısı etkinken ise **`F12`** tuşuna basın.
- NVDA yer iminin adını ve konumunu bildirir; örneğin "Yer imi eklendi: Yer imi 2, 12:30".
- Hiçbir şey çalmıyorsa ya da canlı bir radyo istasyonu çalıyorsa freeAudio bunu söyler ve yer imi eklenmez.

Bir yer iminin varsayılan adı, öğenin yer imleri arasındaki **sıra numarasıdır**; en erkenden başlar: "Yer imi 1", "Yer imi 2" ve böyle devam eder. Numara öğedeki konuma göre verildiğinden, daha erken bir konuma yer imi eklemek, varsayılan adı olan sonraki yer imlerini yeniden numaralandırır. Adını değiştirdiğiniz yer imleri kendi adlarını korur.

### Yer İmi Listesi

Podcastler, Sesli Kitaplar ve Müzik Kutusu sekmelerinin her birinde, ait olduğu öğenin hemen yanında bir **Yer imleri** listesi bulunur:

- **Podcastler** — Bölümler listesinin hemen altında; seçili bölümün yer imlerini gösterir.
- **Sesli Kitaplar** — Kitaplık listesinin hemen altında; seçili kitabın tüm bölümlerinin yer imlerini gösterir. Bir kitabın birden çok bölümü varsa her satır bölümün başlığıyla başlar.
- **Müzik Kutusu** — Parçalar listesinin hemen altında; seçili parçanın yer imlerini gösterir.

Her satır yer iminin adını ve konumunu gösterir. Yer iminin metin notu ya da ses notu varsa **[metin]** veya **[sesli not]** işareti, `.` ile işaretlediğinizde ise **(işaretli)** eklenir. Liste, üstündeki seçimi izler ve pencere açıkken `Ctrl+Win+F12` ile yer imi eklediğinizde de yenilenir.

Bir yer imi listesine odaklanıldığında, üstündeki sekmenin oynatma tuşları orada da çalışır: `←` / `→` sarar, `Shift+←` / `Shift+→` perdeyi değiştirir, `Page Up` / `Page Down` oynatma hızını değiştirir, `Ctrl+←` / `Ctrl+→` önceki veya sonraki bölüme, kitap bölümüne ya da parçaya geçer ve `Alt+←` / `Alt+→` 1 saniye sarar.

| Tuş | İşlem |
|---|---|
| `.` | Odaktaki yer imini işaretler veya işaretini kaldırır. Bkz. [Birden Fazla Öğeyi İşaretleme ve Kaldırma](#birden-fazla-öğeyi-i̇şaretleme-ve-kaldırma). |
| `Enter` | Odaktaki yer iminden itibaren oynatır. |
| `Space` | Bir şey çalıyorsa duraklatır; aksi halde odaktaki yer iminden itibaren oynatır. |
| `Delete` | İşaretli tüm yer imlerini siler; hiçbiri işaretli değilse odaktakini siler. Önce bir onay iletişim kutusu açılır. |
| Uygulamalar tuşu / `Shift+F10` | Yer imi bağlam menüsünü açar. |

### Yer İmi Bağlam Menüsü

- **Yer iminden oynat** — öğe zaten yüklüyse oynatma yer imine atlar; değilse öğe o konumdan başlayarak çalmaya başlar.
- **Yeniden Adlandır…** — yer imine özel bir ad verir. Varsayılan ada dönmek için alanı boş bırakın.
- **Seçilenleri Sil** — işaretli yer imlerini, hiçbiri işaretli değilse odaktakini siler.
- **Metin Ekle veya Düzenle…** — metin notu için çok satırlı bir alan açar. Metni kaldırmak için boş bırakın.
- **Sesli Not Ekle...** — göründüğü anda varsayılan mikrofondan kayda başlayan bir iletişim kutusu açar. Kaydı yer imine eklemek için **Durdur ve Kaydet**'e, atmak için **İptal**'e basın. Yeni bir ses notu eklemek öncekinin yerini alır.
- **Notları Temizle** — odaktaki yer iminin hem metin notunu hem ses notunu kaldırır. Yalnızca yer iminin notu varsa etkindir.
- **İşaretli Yer İmleri Arasında Tekrarla** — aşağıya bakın. En az iki yer imi işaretliyse etkindir.
- **Tekrarı Durdur** — tekrar kipini kapatır. Bir tekrar etkinken etkindir.
- **İşaretli Yer İmleri Arasını sesli Alıntı Olarak Kaydet** — işaretli yer imleri arasındaki bölümü ses dosyası olarak kaydeder — bkz. [Yer İmleri Arasındaki Bölümü Ses Alıntısı Olarak Kaydetme](#yer-i̇mleri-arasındaki-bölümü-ses-alıntısı-olarak-kaydetme). En az iki yer imi işaretliyse etkindir.

### Oynatma Bir Yer İmine Ulaştığında Ne Olur

Normal oynatma sırasında konum bir yer imine ulaştığında freeAudio **iki hızlı bip** çalar. Yer iminin notu yoksa oynatma kesintisiz sürer.

Yer iminin metin notu ve/veya ses notu varsa oynatma **duraklatılır**, metin NVDA'nın geçerli sentezleyicisiyle okunur ve ses notu çalınır; ardından oynatma **kaldığı yerden devam eder**. Not çalarken oynatmayı durdurur ya da başka bir şey başlatırsanız oynatma sürdürülmez.

Yer imleri normal oynatma sırasında algılanır. Bir yer iminin üzerinden ileri veya geri sararak geçmek onu tetiklemez.

### Yer İmleri Arasındaki Bölümü Tekrarlama

Aynı **öğeye** ait iki veya daha fazla yer imini `.` ile işaretleyin, sonra **İşaretli Yer İmleri Arasında Tekrarla**'yı seçin. Oynatma en erken işaretli yer imine atlar ve en erken ile en geç işaretli yer imleri arasında döngüye girer; NVDA iki konumu bildirir. Bu, zor anlaşılan bir bölümü, bir dil öğrenme cümlesini veya çalıştığınız bir müzik parçasını tekrar etmek için kullanışlıdır. Normal oynatmaya dönmek için **Tekrarı Durdur**'u seçin. Tekrar oturumlar arasında kaydedilmez ve farklı bir öğe çalmaya başlarsa tekrar aralığı yok sayılır ve yaklaşık 20 saniye sonra bırakılır.

### Yer İmleri Arasındaki Bölümü Ses Alıntısı Olarak Kaydetme

Aynı **öğeye** ait iki veya daha fazla yer imini `.` ile işaretleyin, sonra yer imi bağlam menüsünden **İşaretli Yer İmleri Arasını sesli Alıntı Olarak Kaydet**'i seçin. Tekrar kipinin döngüye alacağı bölümü, yani en erken ile en geç işaretli yer imi arasını keser ve ses dosyası olarak kaydeder. Bunun için klavye kısayolu yoktur; yalnızca bağlam menüsünden kullanılabilir. Öğenin çalıyor olması gerekmez.

- **Nereye kaydedilir:** kayıt klasörünüze (freeAudio ayarlarında belirlenen klasör, varsayılan olarak `Belgeler\freeAudio Recordings`), medyanın adını taşıyan yeni bir alt klasöre: podcast için bölüm başlığı, sesli kitap için kitap adı, müzik kutusu parçası için dosya adı. Windows'un izin vermediği karakterler değiştirilir; klasör yoksa oluşturulur.
- **Dosya adı:** ilk ve son işaretli yer iminin adları ve ardından iki konum, örneğin `Yer imi 1 - Yer imi 2 (1.23-4.56).mp3`. Windows dosya adlarında iki noktaya izin vermediği için konumlarda iki nokta yerine nokta kullanılır. Birden çok bölümlü bir kitapta bölümün başlığı en başa eklenir. Var olan bir dosyanın üzerine yazılmaz; bunun yerine `(2)` gibi bir sayı eklenir.
- **Biçim:** alıntı öğenin özgün biçimini korur (MP3 MP3 olarak, M4A M4A olarak kalır) ve yeniden kodlanmadan kesilir; yani kalite kaybı olmaz. Bu nedenle kesim noktaları en yakın ses karesine düşer ve yer imi konumlarından saniyenin bir kesri kadar uzakta olabilir.
- **Ses nereden alınır:** müzik kutusu parçası kendi dosyasından kesilir. Daha önce indirdiğiniz bir podcast bölümü veya sesli kitap bölümü indirilen dosyadan kesilir; aksi halde web adresinden okunur. GETEM bölümleri oturum açmanızı gerektirdiği için önce geçici bir dosyaya indirilir ve iş bitince bu dosya silinir. Web adresinden okuma başarısız olursa freeAudio öğenin tamamını indirmeye geçer.
- **Bildirimler:** NVDA başlarken "Alıntı kaydediliyor…", bittiğinde "Alıntı kaydedildi: *dosya adı*" der. Kaydetme arka planda çalışır; dinlemeye veya çalışmaya devam edebilirsiniz. Web adresinden okunan uzun öğeler biraz zaman alabilir. Aynı bölüm zaten kaydediliyorsa komut ikinci bir kopya başlatmak yerine bunu söyler.
- **Gereksinimler:** ses alıntısını kaydetmek, freeAudio ile birlikte gelen ffmpeg'i kullanır. Bulunamazsa NVDA bunu söyler; **ffmpeg.exe yolu** ayarı freeAudio'yu başka bir kopyaya yönlendirebilir. İşaretli yer imleri arasında yarım saniyeden az varsa hiçbir şey kaydedilmez.

### Yer İmi Veri Depolama

Yer imleri NVDA kullanıcı yapılandırma klasöründeki `freeAudio_bookmarks.json` dosyasında, ses notları ise yanındaki `freeAudio_bookmark_audio` klasöründe `.wav` dosyaları olarak saklanır. İkisi de yedeklenebilir veya başka bir bilgisayara taşınabilir. Bir yer imini silmek ses notu dosyasını da siler. Tüm yer imleri ve ses notları, temizleme iletişim kutusunun **Yer imleri** öğesiyle tek seferde kaldırılabilir — bkz. [Temizleme: Ayarları Sıfırlama ve Kayıtlı Verileri Silme](#temizleme-ayarları-sıfırlama-ve-kayıtlı-verileri-silme).

Her yer imi, öğenin kendi devam anahtarına aittir — bölümün URL'si, sesli kitap bölümünün kalıcı katalog URL'si veya müzik kutusu parçasının dosya yolu. Bu nedenle freeAudio dışında taşınan veya adı değiştirilen bir müzik kutusu dosyası farklı bir öğe sayılır ve eski yer imlerini göstermez.

## Perde Değişimi (Transpose)

Perde değişimi, çalan içeriğin **perdesini**, **hızını** değiştirmeden yukarı veya aşağı kaydırır — bir parçayı basitçe hızlandırdığınızda ortaya çıkan "sincap etkisinin" tam tersidir. Belirli bir seslendirenin doğal aralığına uydurmak, müziği daha rahat bir tona aktarmak veya bir kaydı kulağınıza daha rahat oturacak şekilde ayarlamak için kullanışlıdır.

Perde değişimi, **podcastler**, **sesli kitaplar** ve **müzik kutusu parçaları** için kullanılabilir — yani oynatma hızı kısayollarının zaten uygulandığı "yerel, atlanabilir, tempo yetenekli medya" için. Sabit bir perdesi olmadığı için canlı radyo istasyonları için kullanılamaz.

- **`Shift+Win+K`** — Perdeyi bir adım yükseltir.
- **`Shift+Win+J`** — Perdeyi bir adım düşürür.

Her adım **bir tam sesin sekizde biri** — yani **0.25 yarım ton** kadardır (bir tam ses 2 yarım ton olduğundan, 8 adım bir tam ses ve 48 adım bir oktav yapar). Aralık **−12.00 ile +12.00 yarım ton**, yani bir tam oktav yukarı veya aşağıdır. NVDA her adımdan sonra yeni değeri bildirir; örneğin "**+1.25 yarım ton**"; 0.0'a dönüldüğünde ise "**Normal perde**" duyurulur.

Perde değişimi, oynatma hızının hatırlanması gibi parçalar arasında da hatırlanır: bir parça çalarken bir kez ayarlanması, sonraki tempo yetenekli parçanın da aynı kaydırmayla başlamasına neden olur — o parçanın kendi kayıtlı ses profili bunu geçersiz kılmadığı sürece. Kayıtlı perde değeri olmayan bir parça çalmak, perdeyi 0.0'a (Normal perde) geri döndürür — tıpkı aynı kuralın zaten oynatma hızı için de geçerli olması gibi.

## Beğenilen Şarkılar

Ayarlar'dan **Beğenilen şarkıları bir metin dosyasına kaydet** seçeneği açıldığında `Ctrl+Win+İ` kısayoluna üç kez basıldığında panoya kopyalanan parça bilgisi, kayıt klasöründeki `likedSongs.txt` dosyasına da satır satır eklenir (`Belgeler\freeAudio Recordings\likedSongs.txt`).

ICY meta verisi mevcut olan istasyonlarda parça adı ve sanatçı bilgisi doğrudan kaydedilir. Meta veri bulunmayan istasyonlarda ise Shazam tanıma sonucu aynı dosyaya kaydedilir — her iki kaynak da aynı listeyi paylaşır. Dosya yoksa otomatik oluşturulur; her kayıt dosyanın sonuna eklenir, önceki girişler silinmez.

## Beğenilen Şarkılar Sekmesi

İstasyon tarayıcısındaki **Beğenilen Şarkılar** sekmesi, `likedSongs.txt` dosyasına kaydedilmiş tüm parçaları listeler. Sekme her açıldığında liste dosyadan otomatik olarak yeniden yüklenir. Bir şarkıya sağ tıklayın veya seçip Uygulamalar tuşuna / `Shift+F10`'a basarak aşağıda açıklanan aynı eylemleri içeren bir bağlam menüsü açın.

Listenin üzerindeki **Filtrele** alanı, görüntülenen parçaları gerçek zamanlı olarak daraltmanızı sağlar. Şarkı adının veya sanatçı adının herhangi bir bölümünü yazın; liste her karakter girişinde anında güncellenir. NVDA her değişiklikten sonra eşleşen sonuç sayısını seslendirir. Filtre alanından `Aşağı` ok tuşuna basarak odağı doğrudan listeye taşıyabilirsiniz.

Listeden bir parça seçildiğinde şu işlemler yapılabilir:

- **Spotify'da Çal:** Önce Spotify masaüstü uygulamasını doğrudan açmayı dener. Uygulama kurulu değilse Spotify web sitesine geri döner ve ilk sonucu otomatik oynatır.
- **YouTube'da Çal (`Alt+O`):** Seçili parçayla YouTube'da arama yapar ve sonuçları varsayılan tarayıcıda açar.
- **Şarkı Sözlerini Göster:** Seçili parçanın şarkı sözlerini getirir ve görüntüler. Şarkı sözleri [lrclib.net](https://lrclib.net) adresinden alınır (ücretsiz, hesap gerekmez). Arama arka planda çalışırken kısa bir "Şarkı sözleri alınıyor…" mesajı seslendirilir. Şarkı sözleri bulunursa, NVDA ile okuyabileceğiniz ve panoya kopyalayabileceğiniz salt okunur bir iletişim kutusunda açılır. Şarkı sözleri bulunamazsa NVDA bunu bildirir. Yinelenen istekleri önlemek için bir getirme işlemi devam ederken düğme geçici olarak devre dışı bırakılır.
- **Temizle (`Alt+M`):** Seçili parçayı `likedSongs.txt` dosyasından kaldırır ve listeyi günceller. Liste odaklanmışken `Delete` tuşu da bu düğmeyi tetikler. Birden fazla şarkıyı aynı anda işaretleyip hepsini birlikte kaldırabilirsiniz — bkz. Favoriler altındaki [Birden Fazla Öğeyi İşaretleme ve Kaldırma](#birden-fazla-öğeyi-i̇şaretleme-ve-kaldırma).
- **Yenile (`Alt+E`):** Listeyi dosyadan yeniden yükler.

Spotify, YouTube, Şarkı Sözlerini Göster ve Sil düğmeleri yalnızca listeden gerçek bir parça seçiliyken etkin olur.

### Şarkı Sözleri Servisi

freeAudio, şarkı sözlerini almak için [lrclib.net](https://lrclib.net) kullanır — API anahtarı veya hesap gerektirmeyen ücretsiz, açık bir veritabanı. Arama süreci, `likedSongs.txt` dosyasında saklanan parça dizesini ayrıştırır ve şarkı sözleri bulunana kadar giderek daha geniş sorgular dener:

1. Tam sanatçı adı ve temizlenmiş başlıkla kesin eşleşme (arama öncesinde "Remastered", "Live" veya yıl etiketleri gibi gürültü son ekleri ayıklanır).
2. Tam sanatçı adı ve orijinal başlıkla kesin eşleşme (temizleme başlığı değiştirdiyse).
3. Yalnızca ilk sanatçı adı ve temizlenmiş başlıkla kesin eşleşme ("Sanatçı A & Sanatçı B" gibi çoklu sanatçı dizelerinde).
4. İlk sanatçı adı ve temizlenmiş başlıkla bulanık arama.
5. Son çare olarak ham parça dizesiyle bulanık arama.

Düz şarkı sözleri mevcutsa olduğu gibi gösterilir. Yalnızca zaman damgalı LRC şarkı sözleri mevcutsa zaman damgaları ayıklanır ve düz metin gösterilir. Enstrümantal parçalar için şarkı sözü bulunamadığı rapor edilir.

## Ayarlar

NVDA Menüsü → Tercihler → Ayarlar → freeAudio bölümünden aşağıdaki seçenekler yapılandırılabilir:

| Seçenek | Açıklama |
|---|---|
| Parça değişim sesi | Otomatik olarak duyurulan parça değişikliklerinin NVDA sentezleyici mi yoksa seçili bir SAPI5 sesi mi kullanılarak konuşulacağını seçin. |
| SAPI5 sesi | **Parça değişim sesi** SAPI5 olarak ayarlandığında, parça değişikliklerini seslendirmek için sistemde yüklü hangi SAPI5 sesinin kullanılacağını belirler. Liste, sistemde kurulu seslerden arka planda doldurulur. |
| Ses çıkış cihazı (BASS arka ucu) | Radyo çalma sesinin yönlendirileceği çıkış aygıtını belirler. Listede sistemdeki BASS uyumlu tüm aygıtlar ve "Sistem varsayılanı" seçeneği yer alır. Kaydedildiğinde değişiklik anında uygulanır; seçili aygıtın bağlantısı kesilirse otomatik olarak sistem varsayılanına dönülür ve değişiklik bildirilir. |
| Ses aygıtı yenileme modu (BASS arka ucu) | freeAudio'nun BASS çıkış aygıtı numaralarını nasıl yenilediğini kontrol eder. **Güvenilir, aygıt numaralarını canlı yenile** seçeneği (varsayılan) aygıtları canlı olarak yoklar ve Bluetooth/USB değişikliklerini daha doğru izler, ancak aygıt değişikliklerini biraz yavaşlatabilir. **Hızlı, geçerli BASS aygıt listesini kullan** seçeneği mevcut BASS aygıt listesini kullanır ve daha hızlıdır, ancak BASS veya NVDA yeniden başlatılana kadar aygıt numaraları güncel kalmayabilir. |
| Ses düzeyi (0-100) | Eklentinin başlangıç ses seviyesini belirler (0–100). Oynatma sırasında `Ctrl+Win+↑` ses seviyesini 200'e kadar yükseltebilir, ancak burada kaydedilen başlangıç ses seviyesi 100 ile sınırlıdır. |
| Ses efektleri | NVDA başladığında veya bir istasyon çalmaya başladığında hangi efektlerin (Koro, Kompresör, Distorsiyon, Eko, Flanger, Gargara, Yankı, Tuhaf, EQ: Bas Güçlendirme, EQ: Tiz Güçlendirme ve EQ: Vokal Güçlendirme) aktif olacağını belirler. İstasyon Tarayıcısı'ndaki Efektler listesiyle eşleşecek şekilde birden fazla efekt aynı anda işaretlenebilir. |
| Bas kazancı / Tiz kazancı / Vokal kazancı (dB) | Her EQ bandının kazanç düzeyini dB cinsinden belirler (−15 ile +15 arasında). İlgili EQ efekti etkinleştirildiğinde bu değerler uygulanır ve genel olarak kaydedilir. İstasyona özel geçersiz kılmalar Favoriler sekmesindeki **Ses Profilini bu İstasyon için Kaydet** komutuyla yapılabilir. |
| İstasyon değiştirirken çapraz geçiş | **Canlı radyo istasyonları** arasında geçiş yapılırken uygulanacak davranışı belirler. **Anında kes (çapraz geçiş yok)** (varsayılan) yeni istasyon başlamadan önce eskisini hemen durdurur. **Kısa çapraz geçiş (1 saniye)** ve **Normal çapraz geçiş (2 saniye)** seçeneklerinde yeni istasyon hiç boşluk olmadan hemen başlar; yeni akışın aktif olduğu onaylandıktan sonra eski istasyonun sesi arka planda kademeli olarak azaltılarak kesilir. **İstasyon ayarlama sesi efekti** eski istasyonu hemen durdurur ve yeni istasyon başlamadan önce bir istasyon ayarlama sesi efekti çalar. Anında kes seçiliyken herhangi bir performans etkisi yoktur. Podcast, sesli kitap veya müzik kutusu parçaları için geçerli değildir — bunların devam ettirilmesi bu ayardan bağımsız olarak her zaman kendi kısa kaset sesini çalar; bkz. [Podcast Oynatma Ayrıntıları](#podcast-oynatma-ayrıntıları). |
| NVDA başladığında son istasyonu yeniden çal | Açıksa NVDA her başlatıldığında en son çalınan istasyon otomatik olarak yeniden başlar. |
| Parça değişince otomatik olarak duyur (ICY meta verileri) | Açıksa çalan istasyon ICY meta verisi yayınlıyorken parça her değiştiğinde NVDA yeni parça adını otomatik olarak okur. İstasyon değiştiğinde de ilk parça bilgisi anında seslendirilir. Varsayılan olarak kapalıdır. |
| Bildirimleri sessize al (istasyon değişiklikleri, oynatma, kayıt) | Açıksa NVDA; istasyon değişikliklerini, oynatma durumu değişikliklerini (çal, duraklat, durdur) ve kayıt olaylarını (başladı, durdu, bitti) anons etmez. Hata mesajları, favori geri bildirimleri, müzik tanıma sonuçları ve güncelleme bildirimleri bu kapsamın dışındadır. Atanmamış bir girdi hareketi aracılığıyla anlık olarak da değiştirilebilir. Varsayılan olarak kapalıdır. |
| freeAudio iletilerini braille ekranında göster | Etkinleştirildiğinde, freeAudio bildirimlerini doğrudan braille ekrana da gönderir. Bu, parça başlıkları, istasyon değişiklikleri, oynatma durumu ve ses seviyesi değişiklikleri için kullanışlıdır. Varsayılan olarak kapalıdır. |
| Zaman kaydırma tamponunu etkinleştir (canlı radyoyu geri sar, podcast ya da sesli kitapları etkilemez) | Geri sarma denetimlerini (`Ctrl+Win+J`/`Ctrl+Win+K`) açar veya kapatır ve arka plan kaydını yaklaşık 45 saniyeden **Zaman kaydırmalı arabellek süresi** ayarına kadar büyütür. Şu anda çalan istasyonun küçük bir arka plan kaydı, bu kapalıyken bile her zaman çalışır — yukarıdaki **Zaman Kaydırma (Canlı Radyoyu Geri Sarma)** bölümündeki nota bakın. `Ctrl+Win+T` ile anında da açılıp kapatılabilir. Varsayılan olarak devre dışıdır — ayrıntılar için yukarıdaki **Zaman Kaydırma (Canlı Radyoyu Geri Sarma)** bölümüne bakın. Podcastleri ve sesli kitapları etkilemez. |
| Zaman kaydırmalı arabellek süresi | Geri sarma tamponunun maksimum uzunluğunu belirler. Seçenekler 10 dakikadan 5 saate kadar değişir. Daha uzun tamponlar daha fazla geçici disk alanı tüketir. |
| İstasyon değiştirirken veya durdururken zaman kaydırma tamponunu kayıtlar klasörüne kaydet | Zaman kaydırma tamponu etkinken, ayrıldığınız istasyonun tamponunu silmek yerine kayıt klasörünüze kaydeder; dosya anlık kayıt gibi adlandırılır ve **Kayıt çıktı formatı** ayarı uygulanır. İstasyon değiştirdiğinizde veya `Ctrl+Win+S` ile oynatmayı durdurduğunuzda geçerlidir; yalnızca zaman kaydırma tamponu etkinken kullanılabilir. 10 saniyeden kısa tamponlar kaydedilmez. Varsayılan olarak kapalıdır — bkz. [İstasyon Değiştirirken veya Durdururken Tamponu Kaydetme](#i̇stasyon-değiştirirken-veya-durdururken-tamponu-kaydetme). |
| Beğenilen şarkıları bir metin dosyasına kaydet | Açıksa `Ctrl+Win+İ` üç kez basıldığında panoya kopyalanan parça bilgisi, `Belgeler\freeAudio Recordings\likedSongs.txt` dosyasına da eklenir. ICY meta verisi yoksa Shazam tanıma sonucu da aynı dosyaya kaydedilir. Varsayılan olarak kapalıdır. |
| CTRL+Win+P tuşlarına çalan ya da duraklatılmış bir istasyon yokken basıldığında | Bu kısayola basıldığında ve hiçbir şey çalmıyorken ne yapılacağını belirler: "Son çalan istasyonu başlat" veya "Favori listesini aç". |
| CTRL+Win+P tuşlarına iki kez basıldığında | Kısayola art arda iki kez basıldığında gerçekleşecek işlemi seçer: hiçbir şey yapma, favori listesini aç, kayıt sekmesini aç veya zamanlayıcı sekmesini aç. "Hiçbir şey yapma" seçiliyken ilk basışta gecikme uygulanmaz ve yanıt anında gerçekleşir. |
| CTRL+Win+P tuşlarına üç kez basıldığında | Kısayola art arda üç kez basıldığında gerçekleşecek işlemi seçer: hiçbir şey yapma, favori listesini aç, istasyon aramayı aç, kayıt sekmesini aç veya zamanlayıcı sekmesini aç. |
| Başlangıçta güncellemeleri otomatik olarak kontrol et | Açıksa NVDA her başlatıldığında arka planda güncelleme kontrolü yapılır; yeni sürüm bulunursa bildirim verilir. Kapatıldığında otomatik kontrol devre dışı kalır, elle kontrol hâlâ kullanılabilir. |
| Güncellemeleri şimdi Kontrol Et | Otomatik denetimler kapalı olsa bile yeni bir sürüm olup olmadığını hemen kontrol eden bir düğme. Kontrol sürerken düğmede "Kontrol ediliyor..." yazar. |
| ffmpeg.exe yolu (isteğe bağlı) | Müzik tanıma ve yer imleri arasındaki bölümü ses alıntısı olarak kaydetme için kullanılan ffmpeg.exe'nin konumu. Boş bırakılırsa eklenti klasöründeki ffmpeg.exe otomatik olarak kullanılır. |
| Kayıtların tutulduğu klasör | Kayıt dosyalarının yazılacağı klasörü belirler. Boş bırakılırsa varsayılan konum olan `Belgeler\freeAudio Recordings\` kullanılır. Gözat düğmesiyle klasör seçilebilir. Değişiklikler kaydedildikten hemen sonra geçerli olur. |
| Modüller | freeAudio'nun isteğe bağlı bölümlerinin bir onay listesi: **Podcastler**, **Sesli Kitaplar** ve **Müzik Kutusu**. Üçü de varsayılan olarak etkindir. Birinin işaretini kaldırmak, sekmesini İstasyon Tarayıcısı'ndan ve komutlarını NVDA'nın Girdi Hareketleri iletişim kutusundan kaldırır; orada kaydettiğiniz hiçbir şey (abonelikler, kitaplık, Müzik Kutusu listesi) silinmez; yeniden işaretlemek her şeyi geri getirir. Değişiklikler İstasyon Tarayıcısı'nın bir sonraki açılışında uygulanır. |
| Müzik kutusu için arama yaparken ağ sürücülerini de dahil et | Etkinleştirildiğinde Müzik Kutusu'nun **Cihazlarınızda arayın** özelliği ağ sürücülerini de tarar. Varsayılan olarak devre dışıdır; çünkü bir ağ paylaşımını aramak dakikalar sürebilir veya paylaşıma ulaşılamıyorsa takılıp kalabilir. |
| Sesli kitap kaynakları | Sesli Kitaplar sekmesinde hangi kaynakların (**GETEM**, **LibriVox**, **Project Gutenberg**, **Internet Archive**) aranıp gösterileceğini belirleyen bir onay kutuları listesi. Varsayılan olarak dördü de açıktır. Bir kaynağın işaretini kaldırmak, o kaynaktan daha önce eklediğiniz kitapları silmeden yalnızca birleşik arama sonuçlarından ve kitaplık listesinden gizler — bkz. [Sesli Kitaplar (GETEM, LibriVox, Project Gutenberg ve Internet Archive)](#sesli-kitaplar-getem-librivox-project-gutenberg-ve-internet-archive). |
| GETEM kullanıcı adı / GETEM şifresi | Bir kitabın sesini akışla dinlemek veya indirmek için gereken [GETEM](https://getem.boun.edu.tr/) sesli kitap üyelik kimlik bilgileriniz — bkz. [Oturum Açma](#oturum-açma). Windows kullanıcı hesabınıza bağlı olarak diskte Windows Veri Koruma API'si aracılığıyla şifrelenmiş saklanır; asla düz metin olarak tutulmaz. Her iki alanı da boş bırakıp kaydetmek kayıtlı kimlik bilgilerini siler. LibriVox ve Project Gutenberg hesap gerektirmez ve bunlara karşılık gelen bir alanı yoktur. |
| Kayıt çıktı formatı | Orijinal akışı korur, sesi codec'ini değiştirmeden ayıklar veya tamamlanan kayıtları MP3'e dönüştürür. Seçenekler: "Orijinal akış formatı (dönüştürme yok)", "Yalnızca ses, orijinal codec (kalite kaybı yok)" ve "MP3 (sesi dönüştür)". Varsayılan, orijinal akış formatıdır. |
| MP3 kayıt bit hızı | Kayıt çıktı formatı MP3 olarak seçildiğinde kullanılacak bit hızını belirler. Varsayılan 128 kb/sn'dir. |
| Çalma öncesi internet bağlantısı kontrolünü devre dışı bırak (DNS engellenmişse önerilir) | İstasyon çalmaya başlamadan önce gecikme yaşayan kullanıcılar için önerilir. DNS'in engellendiği durumlarda da faydalıdır. |
| Temizle: Ayarları sıfırla ve kaydedilen verileri sil... | freeAudio'nun ayarlarını sıfırlamak ve kaydettiği verileri silmek için bir iletişim kutusu açan düğme — bkz. [Temizleme: Ayarları Sıfırlama ve Kayıtlı Verileri Silme](#temizleme-ayarları-sıfırlama-ve-kayıtlı-verileri-silme). |

### Temizleme: Ayarları Sıfırlama ve Kayıtlı Verileri Silme

freeAudio ayarlar sayfasının altındaki **Temizle: Ayarları sıfırla ve kaydedilen verileri sil...** düğmesi **Ayarları sıfırla / kaydedilen verileri sil** iletişim kutusunu açar. NVDA yapılandırma klasöründe freeAudio'nun sakladığı her şeyi onay kutuları olarak listeler. **Varsayılan olarak hiçbiri işaretli değildir.** Her öğe ne kadar yer kapladığını ya da "hiçbir şey kaydedilmedi" bilgisini gösterir:

- **Ayarlar** — varsayılanlarına sıfırlanır. Kayıt klasörü ve **Beğenilen şarkıları bir metin dosyasına kaydet** seçeneği korunur.
- **Favori istasyonlar**
- **İstasyon listesi önbelleği** — gerektiğinde yeniden indirilir.
- **Podcast abonelikleri**
- **Sesli kitap kütüphanesi** — GETEM, LibriVox, Project Gutenberg ve Internet Archive.
- **Kayıtlı GETEM giriş bilgileri** — saklanan kullanıcı adı ve şifre.
- **Müzik Kutusu listesi** — müzik dosyalarınız silinmez.
- **Kaydedilen devam pozisyonları** — podcastler, sesli kitaplar ve Müzik Kutusu klasörleri.
- **Yer imleri** — metin notu ve ses notu dahil her yer imi.
- **Uyku zamanlayıcıları ve alarmlar**
- **Planlanmış kayıtlar** — kaydedilmiş dosyalar silinmez.

**Tümünü seç** her öğeyi işaretler. **Seçilenleri sıfırla/sil** seçiminizi uygular; hiçbir şey işaretli değilse freeAudio "Hiçbir şey seçili değil." der. **İptal** (veya `Escape`) iletişim kutusunu hiçbir şey yapmadan kapatır.

Herhangi bir şey değiştirilmeden önce freeAudio işaretli öğeleri listeler, bunun geri alınamayacağı konusunda uyarır ve onayınızı ister; varsayılan yanıt **Hayır**'dır. Ardından bir mesaj "Tamamlandı." der ya da kaldırılamayan öğeleri listeler — genellikle bir dosya kullanımda olduğu için. Kayıtlı veriler silinirken İstasyon Tarayıcısı açıksa kapatılır ve bir sonraki açışınızda kalan verilerden yeniden oluşturulur.

Kayıtlara, kayıt klasörüne ve beğenilen şarkılar metin dosyasına **asla** dokunulmaz; ayarların sıfırlanması da freeAudio'nun önceki FreeRadio eklentisinden verileri yeniden içe aktarmasına neden olmaz.

Bir ayar sıfırlamasından sonra, ayarlar sayfasında hâlâ görünen değerler Tamam'a bastığınızda kaydedilmez; bu yüzden sıfırlamayı geri alamazlar. Her ayarın etkili olması için NVDA'yı yeniden başlatmanız önerilir.

## Bildirimleri Sessize Alma

Ayarlar'dan **Bildirimleri sessize al** seçeneği açıldığında NVDA aşağıdaki otomatik anonsları susturur:

- Yeni istasyon çalmaya başladığında istasyon adı
- Oynatma durumu değişiklikleri: çal, duraklat, durdur
- Sürekli fon modu: başladı / durdu
- Kayıt olayları: başladı, durdu, bitti (anlık, şarkı, her-şarkı ve planlı kayıtlar)
- Parça değişimi anonsları — **Parça değişince otomatik olarak duyur** seçeneği açık olsa bile
- Bir istasyonun özel bir uyumluluk kipinde çalındığına dair bildirim (bkz. [Oynatma](#oynatma))

Aşağıdakiler bu ayardan kasıtlı olarak **etkilenmez:** hata mesajları, favori geri bildirimleri (eklendi / zaten listede), müzik tanıma sonuçları ve güncelleme bildirimleri.

Ayar NVDA Menüsü → Tercihler → Ayarlar → freeAudio bölümünden açılıp kapatılabileceği gibi atanmamış bir girdi hareketi aracılığıyla da anlık olarak değiştirilebilir (NVDA Menüsü → Tercihler → Girdi Hareketleri → freeAudio). Değiştirildiğinde NVDA, işlemi onaylamak için bir kez "Bildirimler sessize alındı" veya "Bildirimlerin sesi açıldı" anonsunu yapar.

## Otomatik Parça Bildirimi

Ayarlar'dan **Parça değişince otomatik olarak duyur** seçeneği açıldığında freeAudio, çalan istasyonun ICY meta verisi akışını arka planda yaklaşık her 5 saniyede bir kontrol eder. Parça bilgisi değiştiğinde yeni başlık NVDA tarafından otomatik olarak okunur; herhangi bir tuşa basmak gerekmez.

İstasyon değiştirildiğinde yeni istasyonun ilk parça bilgisi bağlantı kurulur kurulmaz seslendirilir. ICY meta verisi yayınlamayan bir istasyona geçildiğinde sistem sessiz kalır ve bir önceki istasyonun parça bilgisi tekrar edilmez.

Bu özellik varsayılan olarak kapalıdır; NVDA Menüsü → Tercihler → Ayarlar → freeAudio bölümünden açılıp kapatılabilir.

## Oynatma

freeAudio, her şey için — internet radyosu, podcastler, sesli kitaplar ve müzik kutusu parçaları için — tek playback (oynatma) arka ucu olarak **BASS** kullanır. Ayrı bir kurulum gerektirmez; eklentiyle birlikte gelir. freeAudio; VLC, PotPlayer veya Windows Media Player kullanmaz.

BASS, sesi doğrudan Windows ses yığınına gönderir ve Windows ses mikseri üzerinde **pythonw.exe** adıyla bağımsız bir kaynak olarak görünür. Bu, freeAudio sesinin NVDA konuşmasından tamamen ayrı bir kanal üzerinde aktığı anlamına gelir: NVDA bir şeyler okurken radyo sesi kesilmez, karışmaz ve NVDA'nın kendi ses ayarlarından etkilenmez. Kullanıcı Windows Ses Mikseri'nden radyo ses düzeyini NVDA'dan bağımsız olarak ayarlayabilir. HTTP, HTTPS ve gömülü çoğu akış biçimini destekler.

Podcast bölümleri, sesli kitap bölümleri ve müzik kutusu parçaları da BASS üzerinden çalınır; çünkü BASS, akışı indirme sürerken bile atlanabilir bir dosya olarak açabilir ve bu da hassas konum takibi, kademeli geri/ileri sarma, oynatma hızı, perde değişimi ve devam etmeyi mümkün kılar. Ses yansıtma, zaman kaydırma ve podcast/sesli kitap/müzik kutusu atlama ile devam etme özelliklerinin tümü BASS'a bağımlıdır ve her zaman kullanılabilir.

**Uyumluluk kipi gerektiren HLS istasyonları:** birkaç HLS (`.m3u8`) istasyonu sesini BASS'in akıcı biçimde okuyamayacağı bir şekilde paketler — akışı sürekli yeniden açar ve bu, sürekli takılma gibi duyulur. Bunlar için (şu anda ABC Australia radyo akışları) freeAudio aynı sesi yeniden kodlamadan, yalnızca kendi bilgisayarınızda çalışan küçük bir sunucu aracılığıyla alışılmış bir düzende yeniden paketler ve onu çalar. Hiçbir şeyin yapılandırılması gerekmez. NVDA başladıktan sonra böyle bir istasyonu ilk kez çaldığınızda NVDA "Bu istasyon, takılmaları önlemek için özel bir oynatma modu kullanıyor." der. Bu duyuru **Bildirimleri sessize al** ayarını izler.

## Güncelleme Kontrolü

freeAudio, yeni sürüm olup olmadığını GitHub üzerinden otomatik olarak kontrol eder.

**Otomatik kontrol:** NVDA başladıktan 15 saniye sonra arka planda sessizce çalışır. Yeni bir sürüm bulunursa bildirim verilir; bulunamazsa herhangi bir mesaj gösterilmez.

**Elle kontrol:** NVDA Araçlar → freeAudio → **Güncellemeleri kontrol et...** menü öğesiyle istendiğinde tetiklenebilir. Bu yoldan başlatıldığında sürüm güncel olsa bile sonuç seslendirilir.

**Güncelleme bulunduğunda:** Sürüm numarasını ve yüklü sürümünüzü gösteren bir iletişim kutusu açılır.

- GitHub release'inde doğrudan indirilebilir bir `.nvda-addon` dosyası mevcutsa **Yükle** düğmesi gösterilir. Onaylandıktan sonra dosya arka planda indirilir, indirme başladığında NVDA bunu seslendirir ve ardından NVDA'nın kendi kurulum ekranı otomatik olarak açılır.
- Doğrudan indirme bağlantısı mevcut değilse **Sayfayı Aç** düğmesi gösterilir ve GitHub release sayfası varsayılan tarayıcıda açılır.

**Otomatik kontrolü devre dışı bırakmak için:** NVDA Menüsü → Tercihler → Ayarlar → freeAudio bölümünden **Başlangıçta güncellemeleri otomatik olarak kontrol et** seçeneği kapatılabilir.

## Teşekkürler ve Katkıda Bulunanlar

* **Özgün Temel ve Kavramlar:** Bu projeye temel oluşturan özgün radyo eklentisi kavramları ve çekirdek favori yönetimi yapıları için **Gary Mp**'ye ([GaryMp/freeradio](https://github.com/GaryMp/freeradio)) içten teşekkürler.
* **Yapay Zeka ve LLM Araçları:** Geliştirme, kod yeniden düzenleme ve özellik uygulama aşamalarındaki yardımları için modern Büyük Dil Modeli (LLM) araçlarına (Claude, ChatGPT ve Gemini dahil) şükranlarımızı sunarız.
* **Dizin Hizmeti:** İstasyon dizini [Radio Browser API](https://www.radio-browser.info/) tarafından sağlanmaktadır.
* **Topluluk:** Sürekli destekleri, geri bildirimleri ve yerelleştirme katkıları için tüm NVDA topluluğu üyelerine ve çevirmenlere içten teşekkürler.

## Lisans

GPL v2