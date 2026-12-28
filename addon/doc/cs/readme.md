# freeAudio - doplněk NVDA

freeAudio je plnohodnotný doplněk internetového rádia, podcastů, audioknih a místního jukeboxu pro čtečku obrazovky NVDA. Z jednoduchého způsobu poslechu internetových rozhlasových stanic se postupně vyvinul v kompletní, plně přístupné centrum poslechu - každá obrazovka, dialog a ovládací prvek je od základu navržen pro použití s klávesnicí a čtečkou obrazovky, bez nutnosti myši v kterémkoli kroku.

## Co freeAudio umí

- **Internetové rádio** - Procházejte a vyhledávejte mezi více než 50 000 stanicemi z adresáře [Radio Browser](https://www.radio-browser.info/), doplněného o výsledky z TuneIn a iHeartRadio. Ukládejte oblíbené stanice, měňte jejich pořadí a přejděte přímo na kteroukoli z nich globální klávesovou zkratkou odkudkoli ve Windows - viz [Adresář Radio Browser](#adresář-radio-browser) a [Oblíbené](#oblíbené).
- **Podcasty** - Přihlaste se k odběru libovolného kanálu RSS/Atom, nebo vyhledávejte v adresáři podcastů Apple a před přihlášením k odběru si poslechněte náhled epizod. Pozice přehrávání se ukládá automaticky a pokračuje tam, kde jste skončili - viz [Podcasty](#podcasty).
- **Audioknihy** — Vyhledávejte, přehrávejte a stahujte knihy ze čtyř zdrojů: [GETEM](https://getem.boun.edu.tr/), digitální knihovny Univerzity Boğaziçi pro zrakově postižené; [LibriVox](https://librivox.org/), projektu dobrovolně čtených audioknih ve veřejné doméně; kolekce otevřených audioknih Project Gutenberg; a audioknih na [Internet Archive](https://archive.org/), včetně mnoha v dalších jazycích. Účet vyžaduje pouze GETEM. Vícedílná díla se automaticky pokračují tam, kde jste skončili — viz [Audioknihy (GETEM, LibriVox, Project Gutenberg a Internet Archive)](#audioknihy-getem-librivox-project-gutenberg-a-internet-archive).
- **Místní jukebox** - Prohledávejte zvukové soubory uložené na jakémkoli připojeném disku podle názvu, nebo si vytvořte osobní knihovnu souborů a složek, a přehrávejte je se stejnými nástroji pro pokračování, posouvání, rychlost a transpozici, jaké používají podcasty a audioknihy - viz [Místní jukebox](#místní-jukebox).
- **Záložky** — Vložte záložku na aktuální pozici libovolné části audioknihy, epizody podcastu nebo skladby v jukeboxu a později se k ní vraťte. Záložka může nést textovou poznámku nebo nahranou hlasovou poznámku, která se přehraje, když přehrávání na záložku dorazí, a úsek mezi dvěma záložkami lze opakovat nebo uložit jako zvukový úryvek — viz [Záložky](#záložky).
- **Nahrávání** — Okamžitě nahrávejte, co právě hraje, nahrajte jednu skladbu od začátku do konce, nahrávejte každou skladbu stanice do vlastního souboru, dokud nahrávání nezastavíte, nebo naplánujte jednorázová a opakující se nahrávání — to vše bez přerušení přehrávání — viz [Nahrávání](#nahrávání).
- **Časový posun (přetočení živého rádia)** - Pozastavte a přetočte živou stanici jako DVR, a poté se kdykoli vraťte zpět k živému vysílání - viz [Časový posun (přetočení živého rádia)](#časový-posun-přetočení-živého-rádia). Vyrovnávací paměť si můžete volitelně ponechat jako nahrávku při přepnutí stanice nebo zastavení.
- **Rozpoznávání hudby a oblíbené skladby** - Rozpoznávejte skladby bez metadat pomocí technologie Shazam, ukládejte oblíbené skladby do textového souboru a vyhledávejte jejich texty - viz [Rozpoznávání hudby](#rozpoznávání-hudby) a [Oblíbené skladby](#oblíbené-skladby).
- **Zvukové profily a efekty** - Ukládejte samostatná nastavení hlasitosti, efektů, ekvalizéru a rychlosti přehrávání pro každou stanici, podcast, audioknihu nebo skladbu jukeboxu, a používejte efekty v reálném čase (Chorus, Reverb, zesílení ekvalizéru a další) prostřednictvím backendu BASS - viz [Zvukový profil stanice](#zvukový-profil-stanice).
- **Transpozice (posun výšky tónu)** - Posuňte výšku tónu podcastů, audioknih a skladeb jukeboxu nahoru nebo dolů bez změny jejich rychlosti pomocí přibalené komponenty `bass_fx` - viz [Transpozice (posun výšky tónu)](#transpozice-posun-výšky-tónu).
- **Zrcadlení zvuku** - Odesílejte stejný datový tok do dvou zvukových výstupních zařízení najednou, například do reproduktorů i sluchátek zároveň - viz [Zrcadlo zvuku](#zrcadlo-zvuku).
- **Režim Obligato (hudba na pozadí)** - Opakovaně přehrávejte zvolenou oblíbenou stanici tiše na pozadí, na vlastním výstupním zařízení a s vlastní hlasitostí, bez ohledu na to, co (nebo zda vůbec něco) hraje jako hlavní médium - viz [Režim hudby na pozadí (Obligato)](#režim-hudby-na-pozadí-obligato).
- **Časovače** - Naplánujte spuštění přehrávání oblíbené stanice, nebo naplánujte zastavení přehrávání, v konkrétní čas - viz [Časovač](#časovač).
- **Příkazová vrstva** — volitelný režim klávesnice, ve kterém samostatné klávesy bez modifikátorů ovládají freeAudio odkudkoli ve Windows, s ovládáním přehrávání ve stylu Winampu (`Z` `X` `C` `V` `B`) a se všemi zkratkami okna dostupnými bez jeho otevření — viz [Příkazová vrstva](#příkazová-vrstva).
- **Rozsáhlý přístup z klávesnice a přes braillský řádek** - Ke každé funkci se dostanete zcela z klávesnice, s globálními zkratkami fungujícími odkudkoli ve Windows (včetně `Ctrl+Win+F3` / `Ctrl+Win+F4` pro přeskakování mezi stanicemi, epizodami, knihami a skladbami bez otevření okna), přímými klávesovými zkratkami pro jednotlivé oblíbené stanice, položky jukeboxu a audioknihy a volitelným braillským výstupem pro všechna mluvená oznámení freeAudia.

## Adresář Radio Browser

freeAudio používá pro svůj katalog stanic otevřenou databázi [Radio Browser](https://www.radio-browser.info/). Radio Browser je komunitou spravovaný bezplatný katalog, který obsahuje více než 50 000 internetových rozhlasových stanic z celého světa. Nevyžaduje žádnou registraci ani účet a jeho rozhraní API je přístupné všem. Každá stanice obsahuje adresu, zemi, žánr, jazyk a informace o datovém toku; stanice jsou řazeny podle hlasů uživatelů. freeAudio se k tomuto API připojuje prostřednictvím zrcadlových serverů umístěných v Německu, Nizozemsku a Rakousku; pokud je jeden server nedostupný, automaticky se přepne na další.

Aby prohlížeč zůstal responzivní a nebylo nutné zatěžovat API při každém vyhledávání nebo změně země, udržuje freeAudio na disku místní mezipaměť (cache) katalogu stanic. Tato mezipaměť se automaticky obnovuje na pozadí v pravidelných intervalech, takže zobrazený seznam je obvykle již aktuální bez jakéhokoli zásahu z vaší strany. Okamžitou opětovnou synchronizaci můžete kdykoli vynutit tlačítkem **Aktualizovat seznam stanic** – viz Prohlížeč stanic níže.

## Přidání stanice do aplikace Radio Browser

Pokud se vámi hledaná stanice nenachází v adresáři Radio Browser, můžete ji sami odeslat na adrese [https://www.radio-browser.info/add](https://www.radio-browser.info/add). Není potřeba žádný účet ani registrace.

Vyplňte formulář na této stránce:

- **URL streamu** *(povinný údaj)* - přímá adresa URL audio streamu, končící na `.mp3`, `.aac`, `.ogg` nebo podobně. Nejedná se o adresu webové stránky stanice, ale o adresu surového streamu, kterou byste vložili do přehrávače médií. Většina stanic zveřejňuje adresu URL svého streamu na svých webových stránkách nebo v sekci "Poslouchat živě".
- **Název stanice** *(povinný údaj)* - název stanice, jak by se měl zobrazovat v adresáři.
- **Homepage** - adresa webové stránky stanice.
- **Země a jazyk** - vyberte zemi a jazyk vysílání z rozevíracích seznamů.
- **Štítky** - žánrová nebo tematická klíčová slova oddělená čárkami, například `news`, `jazz`, `classical`. Používají se pro vyhledávání a filtrování.
- **URL loga** - přímý odkaz na obrázek loga stanice, pokud je k dispozici.

Po odeslání je stanice zkontrolována a přidána do veřejného adresáře. Po přijetí se automaticky objeví ve vyhledávání freeAudio a v seznamu zemí, protože adresář je obnovován z živého API.

## Požadavky

- NVDA 2025.1	 nebo novější
- Windows 10 nebo novější
- Připojení k internetu

## Instalace

Stáhněte si soubor `.nvda-addon`, stiskněte na něm Enter a po výzvě restartujte NVDA.

## Klávesové zkratky

Všechny klávesové zkratky lze znovu přiřadit v nabídce NVDA → Předvolby → Vstupní gesta → freeAudio. Tyto zkratky fungují odkudkoli, bez ohledu na to, které okno má fokus.

Některé z těchto zkratek se překrývají se zkratkami, které používá sám systém Windows. Pokud chcete zachovat vlastní zkratku Windows bez opětovného přiřazení zkratky freeAudio, stiskněte těsně před kombinací kláves `NVDA+F2` (Předat další klávesu) — NVDA odešle tuto jednu kombinaci kláves přímo do Windows místo toho, aby ji zachytila pro freeAudio.

| Zkratka | Funkce | Popis |
|---|---|---|
| `Ctrl+Win+R` | Otevřít prohlížeč stanic | Otevře okno prohlížeče, pokud je zavřené, nebo jej přenese do popředí, pokud je již otevřené. |
| `Ctrl+Win+F` | Otevřít kartu Oblíbené | Otevře nebo obnoví prohlížeč stanic, vybere Oblíbené a přesune fokus na seznam stanic. |
| `Ctrl+Win+O` | Otevřít kartu Podcasty | Otevře prohlížeč stanic (pokud je zavřený) nebo jej přenese do popředí a přepne přímo na kartu **Podcasty**. |
| `Ctrl+Win+L` | Otevřít kartu Audioknihy | Otevře prohlížeč stanic (pokud je zavřený) nebo jej přenese do popředí a přepne přímo na kartu **Audioknihy**. |
| `Ctrl+Win+U` | Otevřít kartu Jukebox | Otevře prohlížeč stanic (pokud je zavřený) nebo jej přenese do popředí a přepne přímo na kartu **Jukebox**, zaměřenou na vyhledávací pole disku. |
| `Ctrl+Win+P` | Pozastavit / obnovit | Pozastaví aktuální stanici, pokud se přehrává; obnoví, pokud je pozastavena. Pokud nic nepřehrává, spustí poslední stanici nebo otevře seznam oblíbených stanic v závislosti na vašem nastavení. Dvěma rychlými stisky za sebou přejdete přímo na zvolenou kartu. Třikrát stisknout tlačítko může v závislosti na nastavení spustit samostatnou akci. Soubor nebo složka jukeboxu, které jste z jukeboxu odebrali, se již nenabízejí k obnovení přehrávání. |
| `Ctrl+Win+S` | Stop | Úplně zastaví aktuální stanici a resetuje přehrávač. Pokud je v Nastavení zapnuto ukládání vyrovnávací paměti (viz [Ukládání vyrovnávací paměti při přepnutí stanice nebo zastavení](#ukládání-vyrovnávací-paměti-při-přepnutí-stanice-nebo-zastavení)), uloží se vyrovnávací paměť stanice nejprve do složky nahrávek. |
| `Ctrl+Win+→` | Další oblíbená stanice | Přesune na další stanici v seznamu oblíbených. Na konci seznamu se vrátí na začátek. |
| `Ctrl+Win+←` | Předchozí oblíbená stanice | Přesune na předchozí stanici v seznamu oblíbených. Přeskočí na konec, když je na začátku. |
| `Ctrl+Win+F3` | Předchozí položka | Klávesa `F3` z prohlížeče stanic, dostupná i při zavřeném okně. Co dělá, závisí na tom, co se právě přehrává: **rádio** — předchozí stanice; **podcast** — předchozí epizoda; **audiokniha** — předchozí kniha; **jukebox** — předchozí skladba ve složce. Na začátku seznamu oznámí „Již na první …“. Pokud se nic nepřehrává, klávesa se beze změny předá dál. Viz [Přeskakování položek při zavřeném prohlížeči stanic](#přeskakování-položek-při-zavřeném-prohlížeči-stanic). |
| `Ctrl+Win+F4` | Další položka | Klávesa `F4` z prohlížeče stanic, dostupná i při zavřeném okně: podle toho, co se přehrává, další stanice, epizoda podcastu, audiokniha nebo skladba jukeboxu. |
| `Ctrl+Win+Shift+F3` | Předchozí kanál / část / položka | Klávesa `Shift+F3` z prohlížeče stanic, dostupná i při zavřeném okně: **rádio** — předchozí stanice (jako `Ctrl+Win+F3`); **podcast** — předchozí odebíraný podcast; **audiokniha** — předchozí část knihy; **jukebox** — předchozí položka jukeboxu (soubor nebo složka). |
| `Ctrl+Win+Shift+F4` | Další kanál / část / položka | Klávesa `Shift+F4` z prohlížeče stanic, dostupná i při zavřeném okně: podle toho, co se přehrává, další stanice, odebíraný podcast, část audioknihy nebo položka jukeboxu. |
| `Ctrl+Win+↑` | Zvýšení hlasitosti | Zvýší hlasitost o 5; maximálně 200. |
| `Ctrl+Win+↓` | Snížení hlasitosti | Sníží hlasitost o 5; minimálně 0. |
| `Ctrl+Win+V` | Přidat k oblíbeným / stáhnout médium | Přidá aktuálně přehrávanou stanici do seznamu oblíbených nebo stáhne aktuálně přehrávanou epizodu podcastu či audioknihu. Oznámí, pokud je stanice již v seznamu nebo pokud bylo médium již staženo. Neplatí, když se přehrává skladba z jukeboxu: freeAudio oznámí, že zkratka je určena pouze pro stanice, podcasty nebo audioknihy. |
| `Ctrl+Win+Shift+K` | Zvýšit rychlost přehrávání | Zvýší rychlost přehrávání epizody podcastu, audioknihy nebo skladby jukeboxu o 0,1× (se zachováním výšky tónu). Rozsah: 0,5× až 2,0×. |
| `Ctrl+Win+Shift+J` | Snížit rychlost přehrávání | Sníží rychlost přehrávání epizody podcastu, audioknihy nebo skladby jukeboxu o 0,1×. |
| `Shift+Win+K` | Transponovat nahoru | Zvýší výšku tónu epizody podcastu, audioknihy nebo skladby jukeboxu v krocích 1/8 celého tónu (0,25 půltónu), bez změny rychlosti. Rozsah: −12,00 až +12,00 půltónu. Viz [Transpozice (posun výšky tónu)](#transpozice-posun-výšky-tónu). |
| `Shift+Win+J` | Transponovat dolů | Sníží výšku tónu v krocích 1/8 celého tónu, bez změny rychlosti. |
| `Ctrl+Win+F12` | Přidat záložku | Přidá záložku na aktuální pozici přehrávání části audioknihy, epizody podcastu nebo skladby v jukeboxu. Není k dispozici u živých rádiových stanic. Viz [Záložky](#záložky). |
| `Ctrl+Win+I` | Informace o stanici | Oznámí název aktuálně přehrávané stanice, epizody podcastu, audioknihy nebo skladby jukeboxu. Dvojím stisknutím zobrazíte v dialogovém okně podrobnosti, jako je země, žánr a datový tok. Třikrát stiskněte pro zkopírování informací o aktuální skladbě (metadata ICY) do schránky, pokud jsou k dispozici; pokud metadata nejsou k dispozici, spustí se místo toho rozpoznávání hudby Shazam. Čtyřnásobným stisknutím vynutíte rozpoznání hudby v případě nesprávných metadat ICY. Probíhá-li nahrávání, oznámí se i jeho název; při nahrávání každé skladby je to skladba, která se právě nahrává. |
| `Ctrl+Win+M` | Zrcadlení zvuku | Zrcadlí aktuální datový tok nebo médium na další výstupní zvukové zařízení současně. Dalším stisknutím zrcadlení zastavíte. |
| `Ctrl+Win+Shift+M` | Režim Obligato (hudba na pozadí) | Opakovaně přehrává zvolenou oblíbenou stanici tiše na pozadí, na vlastním výstupním zařízení a s vlastní hlasitostí, bez ohledu na to, co hraje v hlavním přehrávači. První stisknutí otevře dialog pro výběr stanice, výstupního zařízení a relativní hlasitosti. Dalším stisknutím jej zastavíte. |
| `Ctrl+Win+E` | Nahrávání (okamžité / skladba / každá skladba) | Jedním stisknutím zahájíte nahrávání aktuální stanice; dalším stisknutím nahrávání zastavíte. **Dvojitým** stisknutím nahrajete **aktuální skladbu**: soubor se pojmenuje podle skladby a nahrávání se samo zastaví, když se skladba změní. **Trojitým** stisknutím nahráváte **každou skladbu**, dokud nahrávání nezastavíte: každá skladba se uloží do vlastního souboru. Dvojitým stisknutím během nahrávání skladby nebo každé skladby nahrávání zastavíte. Přehrávání pokračuje bez přerušení ve všech režimech nahrávání. Nahrávání skladby a každé skladby funguje jen u stanic, které posílají názvy skladeb (metadata ICY) uvnitř streamu; nahrávání každé skladby nefunguje u stanic HLS (`.m3u8`). Viz [Nahrávání](#nahrávání). |
| `Ctrl+Win+W` | Otevřít složku s nahrávkami | Otevře složku s nahranými soubory v Průzkumníku souborů. |
| `Ctrl+Win+J` | Časový posun zpět / posun vzad v podcastu, audioknize a jukeboxu | Pro živé rádio: přetočí o 15 sekund zpět. První stisknutí vstoupí do režimu časového posunu; každé další stisknutí posune o dalších 15 sekund zpět, až do limitu vyrovnávací paměti nastaveného v nastavení FreeRadia. Vyžaduje povolení vyrovnávací paměti časového posunu v Nastavení. Pro epizodu podcastu, audioknihu nebo skladbu jukeboxu tento klíč posouvá v rámci souboru, a škáluje se podle způsobu stisku: **podržení** posouvá o 5 sekund za opakování; **jedno záměrné stisknutí** posune o 12 sekund zpět; **dvě stisknutí** rychle za sebou posunou o 1 minutu; **tři a více stisknutí** posune o 5 minut. Na jednu sekvenci stisknutí proběhne pouze jedno posunutí, velikostně odpovídající počtu stisknutí - stisknutí se nesčítají. Funguje bez ohledu na nastavení časového posunu. |
| `Ctrl+Win+K` | Časový posun vpřed / posun vpřed v podcastu, audioknize a jukeboxu | Pro živé rádio: posune o 15 sekund vpřed v režimu časového posunu. Po dosažení živého vysílání se přehrávání automaticky vrátí na přímý přenos a tento příkaz nebude mít žádný efekt, dokud znovu nepřetočíte zpět. Pro epizodu podcastu, audioknihu nebo skladbu jukeboxu tento klíč posouvá vpřed v rámci souboru se stejným škálováním stisknutí/podržení jako `Ctrl+Win+J` výše (podržení = 5 sekund za opakování; 1 stisknutí = 12 sekund; 2 stisknutí = 1 minuta; 3+ stisknutí = 5 minut). Funguje bez ohledu na nastavení časového posunu. |
| `Ctrl+Win+Alt+J` | Jemné přetočení zpět (1 sekunda) | Přetočí zpět přesně o 1 sekundu, pro drobné korekce. U podcastu, audioknihy nebo skladby v jukeboxu se posune o 1 sekundu zpět v souboru; u živého rádia se posune o 1 sekundu zpět ve vyrovnávací paměti časového posunu (vyrovnávací paměť časového posunu musí být zapnutá a první stisknutí vstoupí do režimu časového posunu jako `Ctrl+Win+J`). Viz [Jemné přetáčení (1 sekunda)](#jemné-přetáčení-1-sekunda). |
| `Ctrl+Win+Alt+K` | Jemné přetočení vpřed (1 sekunda) | Přetočí vpřed přesně o 1 sekundu. U podcastu, audioknihy nebo skladby v jukeboxu se posune o 1 sekundu vpřed v souboru; u živého rádia se posune o 1 sekundu vpřed v režimu časového posunu. Viz [Jemné přetáčení (1 sekunda)](#jemné-přetáčení-1-sekunda). |
| `Ctrl+Win+G` | Přejít na čas | U epizody podcastu, části audioknihy nebo skladby v jukeboxu otevře malé okno, kam zadáte cílový čas: hodiny:minuty:sekundy (`1:02:03`), minuty:sekundy (`23:45`) nebo jen sekundy (`90`). Pole obsahuje hned aktuální pozici, už označenou, takže ji stačí přepsat, a délka souboru se zobrazí, pokud je známa. Tlačítko **Přejít na začátek** skočí rovnou na začátek souboru. Přechod provedete klávesou `Enter`; NVDA oznámí nový uplynulý a zbývající čas. Čas, kterému nelze porozumět nebo který leží na konci souboru či za ním, okno vysvětlí a lze ho opravit bez nového psaní. U živého rádia není k dispozici. Viz [Přechod na zadaný čas](#přechod-na-zadaný-čas). |
| `Ctrl+Win+T` | Přepnout vyrovnávací paměť časového posunu | Okamžitě zapne nebo vypne vyrovnávací paměť časového posunu, v souladu se zaškrtávacím políčkem v Nastavení. Vypnutí okamžitě vrátí zpět na živé vysílání a zastaví zachytávání na pozadí. Nemá vliv na přehrávání podcastů, audioknih nebo jukeboxu. |
| *(nepřiřazeno)* | Vybrat výstupní zařízení | Otevře na vyžádání seznam dostupných hlavních výstupních zařízení. Seznam se zobrazí pouze v případě, že BASS rozpozná více než jedno fyzické výstupní zařízení. Přiřazení kombinace kláves pomocí NVDA Menu → Předvolby → Vstupní gesta → freeAudio. |
| *(nepřiřazeno)* | Přepnout příkazovou vrstvu | Zapne nebo vypne [Příkazová vrstva](#příkazová-vrstva). V této vrstvě samostatné klávesy, například `Z`, `X`, `C`, `V` a `B`, ovládají přehrávání. Přiřazení kombinace kláves pomocí NVDA Menu → Předvolby → Vstupní gesta → freeAudio. |
| *(nepřiřazeno)* | Přepnout oznámení o ztlumení | Přepíná nastavení oznámení o ztlumení za chodu. Přiřazení kombinace kláves pomocí NVDA Menu → Předvolby → Vstupní gesta → freeAudio. |
| *(nepřiřazeno)* | Přehrát oblíbenou stanici přímo | Každá stanice v seznamu oblíbených se zobrazuje jako samostatná položka v nabídce NVDA → Předvolby → Vstupní gesta → **freeAudio Stations**. Přiřaďte klávesovou zkratku libovolné stanici a spusťte ji okamžitě odkudkoli bez nutnosti otevírat prohlížeč. |
| *(nepřiřazeno)* | Přehrát položku jukeboxu přímo | Každý soubor nebo složka v seznamu jukeboxu se zobrazuje jako samostatná položka v nabídce NVDA → Předvolby → Vstupní gesta → **freeAudio Jukebox**. Viz [Přímé klávesové zkratky pro položky jukeboxu](#přímé-klávesové-zkratky-pro-položky-jukeboxu). |
| *(nepřiřazeno)* | Přehrát audioknihu přímo | Každá kniha ve vaší knihovně audioknih — z GETEM, LibriVox, Project Gutenberg nebo Internet Archive — se zobrazuje jako samostatná položka v nabídce NVDA → Předvolby → Vstupní gesta → **freeAudio Audio Books**. Přiřaďte klávesovou zkratku libovolné knize a pokračujte v ní okamžitě odkudkoli bez nutnosti otevírat prohlížeč. Viz [Přímé klávesové zkratky pro audioknihy](#přímé-klávesové-zkratky-pro-audioknihy). |

`Ctrl+Win+→` / `Ctrl+Win+←` navigují pouze v seznamu oblíbených stanic; nefungují se seznamem všech stanic — pro procházení seznamem, ze kterého byla aktuální stanice spuštěna, použijte `Ctrl+Win+F4` / `Ctrl+Win+F3` (viz níže). Když je seznam zaměřen v okně prohlížeče, slouží ke stejnému účelu klávesy se šipkou doleva a doprava — viz Zkratky v dialogovém okně.

### Přeskakování položek při zavřeném prohlížeči stanic

V prohlížeči stanic dělají klávesy `F3`, `F4`, `Shift+F3` a `Shift+F4` různé věci podle toho, která karta je aktivní. Jejich globální verze — `Ctrl+Win+F3`, `Ctrl+Win+F4`, `Ctrl+Win+Shift+F3` a `Ctrl+Win+Shift+F4` — fungují odkudkoli ve Windows, ať je okno otevřené, nebo ne. Protože není žádná karta, na kterou by se dalo podívat, rozhoduje freeAudio podle toho, **co se právě přehrává**:

| Přehrává se | `Ctrl+Win+F3` / `Ctrl+Win+F4` | `Ctrl+Win+Shift+F3` / `Ctrl+Win+Shift+F4` |
|---|---|---|
| Rozhlasová stanice | Předchozí / další stanice v seznamu, ze kterého byla naposledy spuštěna (výsledky ze všech stanic nebo oblíbené), s přechodem na začátek / konec seznamu. Pokud stanice v tomto seznamu není, použije se seznam oblíbených. | Totéž co bez `Shift`. |
| Epizoda podcastu | Předchozí / další epizoda téhož kanálu. | Předchozí / další odebíraný podcast. Protože není seznam, ve kterém by se kanál zvýraznil, přehraje se jeho první uvedená epizoda. |
| Audiokniha | Předchozí / další kniha ve vaší knihovně, pokračuje od části, kterou jste naposledy poslouchali. | Předchozí / další část aktuální knihy. |
| Skladba jukeboxu | Předchozí / další skladba přehrávané složky. | Předchozí / další položka v seznamu jukeboxu; složka pokračuje tam, kde byla naposledy ukončena. |

Co je dobré vědět:

- Pokud se nic nepřehrává, kombinace kláves se beze změny předá systému Windows, stejně jako u `Ctrl+Win+→` / `Ctrl+Win+←`.
- Na obou koncích seznamu (kromě rádia, které se vrací na začátek) NVDA oznámí „Již na první …“ nebo „Již na poslední …“ a nic se nezmění. Skladba jukeboxu, která nebyla spuštěna jako součást složky, nemá sousedy, a hlásí totéž.
- **Automatický přechod není přerušen.** Po přeskočení ve složce jukeboxu nebo v audioknize se další skladba či část stále spustí sama, když ta aktuální skončí, ať je prohlížeč stanic otevřený, nebo zavřený. Stisknutí „další“ na poslední skladbě složky neresetuje uloženou pozici složky.
- **Opakované stisknutí klávesy pro přeskok funguje krok za krokem.** Každé stisknutí posune o jednu položku dál od místa, kam dopadlo předchozí, i když se tato položka ještě nezačala přehrávat, a přehraje se jen poslední. Platí to i pro hlasový příkaz nebo makro, které příkaz opakuje, například „další stanice“ čtyřikrát.
- Seznam epizod podcastu se uchovává v paměti jen po dobu aktuální relace NVDA. Pokud ještě není načten — například hned po spuštění NVDA — NVDA vás požádá, abyste otevřeli prohlížeč stanic a tento podcast jednou vybrali; poté klávesy fungují i při zavřeném okně.
- Je-li prohlížeč stanic otevřený, přeskočení audioknihy z klávesnice aktualizuje také údaj „právě hraje“ (kniha a část) v okně, takže jeho vlastní automatický přechod pokračuje ze správného místa.

Stejně jako všechny příkazy freeAudia lze i tyto změnit v nabídce NVDA → Předvolby → Vstupní gesta → freeAudio.

## Příkazová vrstva

Příkazová vrstva je režim klávesnice, ve kterém obyčejné klávesy bez předpony `Ctrl+Win` ovládají freeAudio odkudkoli ve Windows. Je určena k posezení u poslechu: jednou ji zapnete a pak používáte samostatné klávesy, dokud neskončíte.

Vrstva nemá výchozí kombinaci kláves. Přiřaďte ji příkazu **Přepnout příkazovou vrstvu freeAudio** v NVDA Menu → Předvolby → Vstupní gesta → freeAudio. NVDA přehraje stoupající pípnutí, když vrstva začne, a klesající, když skončí. Oznámení „Příkazová vrstva zapnuta/vypnuta“ se řídí nastavením **Ztlumit oznámení**.

### Chování vrstvy

- **Vrstva zůstává zapnutá**, dokud používáte příkazy přehrávání, například `Z`, `X`, `C`, `V`, klávesy šipek nebo klávesy hlasitosti, takže je můžete mačkat, kolikrát chcete.
- **Vrstva se sama vypne**, když příkaz otevře nové okno, výběr nebo složku, aby nové okno dostávalo klávesnici normálně. Jde o klávesy `R`, `F`, `L`, `O`, `U`, `W`, `G`, `Enter`, `F1`, `F9`, `F11`, `Ctrl+P`, `Ctrl+M` a `Shift+M`. Vypne ji také `Esc`.
- **Každá klávesa, kterou vrstva nepoužívá**, vrstvu vypne a poté udělá to, co obvykle: písmeno se napíše, `Alt+Tab` přepne okna, spustí se příkaz NVDA a tak dále. Vrstva žádnou klávesu nepohltí.
- **Tři věci nechávají vrstvu zapnutou:** samostatně stisknuté modifikační klávesy (takže fungují kombinace jako `Shift+V`), systémové klávesy hlasitosti a médií (hlasitěji, tišeji, ztlumit, přehrát/pozastavit, zastavit, další a předchozí), které fungují jako obvykle, a `NVDA+F12`, abyste si mohli poslechnout čas a datum (dvojím stiskem datum), aniž byste vrstvu opustili.
- **Klávesa, kterou jste vrstvě přiřadili**, funguje vždy, i když je to obyčejná klávesa, takže ji můžete použít i k vypnutí vrstvy.
- Když je zapnutá nápověda ke vstupu NVDA, vrstva se obchází, abyste mohli klávesy normálně zkoumat.
- Všechny zkratky `Numpad` příkazové vrstvy fungují stejně, ať je NumLock zapnutý, nebo vypnutý. Klávesy numerické klávesnice si zachovávají vlastní příkazy, i když je vypnutý NumLock nutí odesílat navigační klávesy, například `Home`, `End`, `Insert` nebo `Page Up`. Jedinou výjimkou je zadávání čísel spuštěné klávesou `NumLock`, popsané v části [Přehrání položky podle čísla](#přehrání-položky-podle-čísla).

### Klávesy přehrávání (styl Winampu)

| Klávesa | Funkce |
|---|---|
| `Z` nebo `Numpad4` | Předchozí položka (stejně jako `Ctrl+Win+F3`) |
| `X` | Přehrát od začátku: epizoda podcastu, část audioknihy nebo skladba jukeboxu začne znovu, ať hraje, je pozastavená nebo zastavená. Rádio začátek nemá: po pozastavení pokračuje, po zastavení spustí poslední stanici a jinak řekne „Již hraje“. |
| `C`, `Mezerník` nebo `Numpad0` | Pozastavit / obnovit (stejně jako `Ctrl+Win+P`) |
| `V` | Zastavit pouze přehrávanou položku: nahrávání běží dál, na nic se neptá, nic neoznamuje a seznam, ze kterého se hrálo, zůstane. Viz [Po zastavení klávesou V](#po-zastavení-klávesou-v). |
| `Shift+V` | Ztlumit a zastavit, jako `V`: hlasitost klesne během asi dvou sekund do ticha, přehrávání se zastaví a hlasitost se obnoví |
| `B` nebo `Numpad6` | Další položka (stejně jako `Ctrl+Win+F4`) |
| `Numpad1` / `Numpad3` | Skok o 10 položek zpět / vpřed v přehrávaném seznamu: stanic, epizod podcastu, audioknih nebo skladeb jukeboxu. Skok se zastaví na první nebo poslední položce a oznámí to. |
| `←` / `→` | Přetočit zpět / vpřed (stejně jako `Ctrl+Win+J` / `Ctrl+Win+K`) |
| `Alt+←` / `Alt+→` nebo `Numpad/` / `Numpad*` | Jemné přetáčení zpět / vpřed, 1 sekunda |
| `Ctrl+←` / `Ctrl+→` | Předchozí / další položka (stejně jako `F3` / `F4`) |
| `Shift+←` / `Shift+→` | Transpozice níže / výše (stejně jako `Shift+Win+J` / `K`) |
| `Page Up` / `Page Down` | Rychlejší / pomalejší přehrávání (stejně jako `Ctrl+Win+Shift+K` / `J`) |
| `↑` / `↓` nebo `Numpad8` / `Numpad2` | Hlasitěji / tišeji |

### Po zastavení klávesou V

`V` a `Shift+V` zastaví jen to, co hraje. Na rozdíl od `F8` (a `Ctrl+Win+S`), které freeAudio zastaví úplně, zeptají se na aktivní nahrávání a zapomenou seznam přehrávání, ponechávají vše ostatní beze změny. Zastavená položka zůstává aktuální, takže další stisk `X` ji přehraje od začátku a `Z`, `B`, `S`, `D`, `Numpad4` / `Numpad6`, `Numpad7` / `Numpad9`, `F3` / `F4`, `Shift+F3` / `Shift+F4`, zadaná čísla, `Home` / `End` a `Alt+1` až `Alt+5` fungují od ní: spustí se předchozí nebo další epizoda, kniha, část, skladba, kanál nebo stanice. To platí, dokud se nepřehraje něco jiného.

U zastavené položky nelze přetáčet. Pozastavení a obnovení zůstávají na `C`, `Mezerník` a `Numpad0`, které pokračují tam, kde položka byla.

### Přehrání položky podle čísla

Zadejte číslo číselnými klávesami `1` až `0` (řada nad písmeny, ne numerická klávesnice). NVDA vyslovuje každou číslici, jak ji píšete; po krátké pauze se přehraje položka s tímto číslem, počítáno od 1. V jakém seznamu se počítá, závisí na tom, co hraje, stejně jako u `Numpad1` / `Numpad3`: **rádio** — seznam stanic, ze kterého bylo spuštěno; **podcast** — epizoda s tímto číslem, jak je očíslována v kanálu (u kanálu, jehož epizody nejsou číslovány, pozice v seznamu); **audiokniha** — knihy ve vaší knihovně; **jukebox** — skladby složky. Například když hraje podcast, zadání `1` `2` přehraje epizodu 12. Neexistující číslo se oznámí („Položka 12 neexistuje“, nebo „Epizoda 12 neexistuje“ u podcastu) a nic se nezmění. Podržíte-li `Shift` při zadávání číslice z číselné řady, nebo na `Shift` ťuknete, jak je popsáno níže, vybere se místo toho položka na úrovni skupiny: když hraje **podcast**, číslo odebíraného podcastu, jehož první uvedená epizoda se přehraje; u **jukeboxu** číslo záznamu v hlavním seznamu jukeboxu (složka pokračuje tam, kde jste skončili); u **audioknihy** číslo části právě přehrávané knihy. Rádio skupiny nemá, takže `Shift` tam nic nemění. Lze zadat až pět číslic a vypnutí vrstvy před koncem pauzy číslo zruší.

**Zadávání na numerické klávesnici:** stiskněte `NumLock` a NVDA řekne „Zadávání čísel“. Číslice `Numpad0` až `Numpad9` (`Insert` se při vypnutém NumLock počítá jako 0) pak zadávají číslo stejně jako číselná řada, dokud se číslo nepřehraje. Další stisk `NumLock`, `Esc` nebo vypnutí vrstvy zadávání ukončí bez přehrání; samo skončí také asi po čtyřech sekundách bez číslice, takže klávesy nezůstanou číslicemi. Klávesa `NumLock` se ve vrstvě do Windows nedostane, skutečný stav NumLock se tedy nemění a hlášení NVDA o zapnutí či vypnutí NumLock je tam potlačeno.

**Čísla skupin ťuknutím na Shift:** při zadávání čísla, na numerické klávesnici nebo v číselné řadě, stisk a uvolnění samotného `Shift` přepíná mezi číslem položky a číslem skupiny, s krátkým pípnutím (vysoké pro skupinu, nízké pro položku) a slovy „Číslo skupiny“ nebo „Číslo položky“. `Shift` použitý s jinou klávesou, například `Shift+4`, je jen modifikátor a nic nemění.

### Přepínání druhu položky klávesami Home a End nebo Numpad Minus a Plus

`End` / `Numpad+` a `Home` / `Numpad-` procházejí vpřed a zpět druhy položek, které freeAudio přehrává: **Všechny stanice**, **Oblíbené**, **Podcasty**, **Audioknihy** a **Jukebox**, na koncích se zalomí. Každý krok se oznámí s počtem položek v daném seznamu, například „Podcasty, 8 položek“ („Podcasty, 1 položka“ u jediné). Přechod přes některý druh nic nepřehraje: asi sekundu po posledním stisku se spustí druh, na kterém jste se zastavili. `Alt+1` až `Alt+5` přejdou přímo na jeden z těchto druhů ve stejném pořadí: `Alt+1` Všechny stanice, `Alt+2` Oblíbené, `Alt+3` Podcasty, `Alt+4` Audioknihy a `Alt+5` Jukebox. Stisk klávesy druhu, který už hraje, pouze oznámí počet jeho položek. Můžete tak přejít z rádia na podcast nebo audioknihu bez otevření Prohlížeče stanic a všechny ostatní klávesy vrstvy (`Z`, `B`, `S`, `D`, čísla, `Numpad1` / `Numpad3`) pak fungují na novém druhu.

- **Co se spustí:** položka daného druhu, kterou jste v této relaci NVDA přehrávali naposledy. Pokud žádná není, první položka jeho seznamu: první stanice ze seznamu stanic Prohlížeče stanic (je-li prázdný, nejprve v okně vyhledejte), první oblíbená stanice aktuální kategorie, první uvedená epizoda prvního odebíraného podcastu, první audiokniha ve vaší knihovně nebo první záznam jukeboxu. Epizody podcastů, audioknihy a složky jukeboxu pokračují tam, kde jste skončili, stejně jako všude jinde. Odebíraný podcast má epizody až po jejich stažení v této relaci (okno to dělá při otevření karty Podcasty), takže pokud je ještě nemá, freeAudio ho nejprve na pozadí obnoví („Obnovuje se kanál: …“) a poté přehraje. Totéž platí pro čísla podcastů zadaná se `Shift`.
- **Procházení začíná od přehrávané položky:** když hraje oblíbená stanice, `End` přejde na Podcasty. Když nic nehraje, `End` přejde na Všechny stanice a `Home` na Jukebox.
- Vypnutí vrstvy dříve, než uplyne ta sekunda, přepnutí zruší.

### Klávesy z okna Prohlížeče stanic

Jsou to ekvivalenty zkratek Prohlížeče stanic v příkazové vrstvě. Bez aktivního seznamu působí na to, co hraje; u podcastů `Shift+F3` / `Shift+F4` a `Numpad7` / `Numpad9` přepínají kanály a spouštějí první epizodu, případně obnoví nenačtený kanál. Pokud okno v této relaci nikdy nebylo otevřeno, freeAudio je připraví na pozadí, aniž by je zobrazilo.

| Klávesa | Funkce |
|---|---|
| `F1` | Otevře nápovědu |
| `F2` | Oznámí, co hraje |
| `F3` / `F4` | Předchozí / další položka |
| `Shift+F3` / `Shift+F4` | Předchozí / další kanál, část nebo záznam. U podcastů spustí první epizodu nového kanálu a nejprve jej obnoví, pokud nemá načtený seznam epizod. |
| `F5` / `F6` | Tišeji / hlasitěji |
| `F7` | Pozastavit / obnovit |
| `F8` | Úplně zastaví freeAudio, jako `Ctrl+Win+S` (k zastavení pouze přehrávané položky použijte `V`) |
| `Enter` nebo `Numpad Enter` | Otevře Prohlížeč stanic na kartě aktivního seznamu: druhu zvoleného pomocí `Home` / `End` nebo `Alt+1` až `Alt+5`, jinak přehrávaného, jinak Všech stanic. Je-li přehrávaná položka v tomto seznamu, přejde na ni fokus klávesnice. |
| `F9` | Otevře kartu Oblíbené (přejmenování oblíbené stanice se provádí v okně) |
| `F11` | Vybere výstupní zařízení |
| `F12` | Přidá záložku |
| `Ctrl+E` | Zapne nebo vypne ekvalizér |
| `Ctrl+P` | Vybere předvolbu ekvalizéru |
| `Ctrl+1` až `Ctrl+0` | Přepíná deset zvukových efektů, jako v [Klávesové zkratky pro efekty](#klávesové-zkratky-pro-efekty) |

### Klávesy ze zkratek Ctrl+Win

| Klávesa | Stejné jako | Funkce |
|---|---|---|
| `R` | `Ctrl+Win+R` | Otevře prohlížeč stanic |
| `F` | `Ctrl+Win+F` | Otevře kartu Oblíbené |
| `O` | `Ctrl+Win+O` | Otevře kartu Podcasty |
| `L` | `Ctrl+Win+L` | Otevře kartu Audioknihy |
| `U` | `Ctrl+Win+U` | Otevře kartu Jukebox |
| `W` | `Ctrl+Win+W` | Otevře složku nahrávek |
| `E` | `Ctrl+Win+E` | Nahrávání |
| `T` | `Ctrl+Win+T` | Zapne / vypne vyrovnávací paměť časového posunu |
| `I` nebo `Numpad5` | `Ctrl+Win+I` | Informace o stanici; opakované stisky dávají stejné podrobnosti, akce kopírování a rozpoznávání |
| `P` | `Ctrl+Win+P` | Pozastavit / obnovit |
| `G` | `Ctrl+Win+G` | Přejít na čas |
| `J` / `K` | `Ctrl+Win+J` / `K` | Přetočit zpět / vpřed |
| `Alt+J` / `Alt+K` | `Ctrl+Win+Alt+J` / `K` | Jemné přetočení zpět / vpřed (1 sekunda) |
| `Shift+J` / `Shift+K` | `Ctrl+Win+Shift+J` / `K` | Pomalejší / rychlejší přehrávání |
| `Ctrl+J` / `Ctrl+K` | `Shift+Win+J` / `K` | Transpozice níže / výše |
| `S` / `D` nebo `Numpad7` / `Numpad9` | `Ctrl+Win+Shift+F3` / `F4` | Předchozí / další kanál, část nebo záznam, jako `Shift+F3` / `Shift+F4` v okně |
| `Ctrl+Page Up` / `Ctrl+Page Down` | `Ctrl+Win+Page Up` / `Page Down` | Předchozí / další kategorie oblíbených |

Dvojí stisknutí `F2`, `I` / `Numpad5` nebo `P` za sebou udělá to, co dvojí stisknutí běžné zkratky, a vrstva se při druhém stisku sama vypne. Třetí stisk v krátké chvíli se stále počítá jako součást téhož vícenásobného stisku (například `Ctrl+Win+P` stisknuté třikrát).

### Další klávesy

| Klávesa | Funkce |
|---|---|
| `M` | Ztlumí / obnoví zvuk. Uložené nastavení hlasitosti se nemění. |
| `N` | Ztlumí / obnoví oznámení freeAudio (viz [Ztlumit oznámení](#ztlumit-oznámení)) |
| `A` | Přidá do oblíbených nebo stáhne přehrávanou epizodu podcastu či audioknihu (stejně jako `Ctrl+Win+V`) |
| `Q` | Okamžitě spustí rozpoznávání hudby Shazam, i když stanice posílá informace o skladbě (stejně jako čtyřikrát stisknuté `Ctrl+Win+I`); viz [Rozpoznávání hudby](#rozpoznávání-hudby) |
| `Ctrl+M` | Zrcadlení zvuku (stejně jako `Ctrl+Win+M`) |
| `Shift+M` | Režim Obligato (stejně jako `Ctrl+Win+Shift+M`) |

## Prohlížeč stanic

Aplikace freeAudio přidává do nabídky NVDA menu nástroje také podnabídku **freeAudio**. Z ní můžete přímo otevřít Průzkumníka stanic a Nastavení FreeRadia.

Okno otevřené pomocí `Ctrl+Win+R` obsahuje devět karet: Všechny stanice, Oblíbené, Nahrávání, Časovač, Oblíbené skladby, Podcasty, Audioknihy, Jukebox a Ekvalizér. Mezi kartami můžete přecházet pomocí `Ctrl+Tab` nebo pomocí kláves `Alt+1` až `Alt+9`; zkratky fungují na každé kartě, včetně Ekvalizéru. Karty Podcasty, Audioknihy a Jukebox lze vypnout nastavením **Moduly** (viz [Nastavení](#nastavení)); vypnuté karty se nezobrazují a karty za nimi se posunou o jedno číslo nahoru.

Po otevření karty Všechny stanice se automaticky načte 1 000 nejčastěji volených stanic z Prohlížeče rádií. Výběrem země z rozbalovacího seznamu se seznam aktualizuje a zobrazí se stanice dané země. Zadáním do vyhledávacího pole se okamžitě provede kompletní vyhledávání v celé databázi aplikace Radio Browser současně podle názvu, země a žánru.

Při vyhledávání jsou výsledky z Radio Browser doplněny o stanice z TuneIn a iHeartRadio (jsou-li k dispozici). Tyto externí zdroje jsou prohledávány na pozadí a jejich výsledky jsou automaticky sloučeny do seznamu, což vám poskytuje přístup k ještě více stanicím bez jakékoli další akce.

Seznam **Řazení** vedle filtrů nabízí tři pořadí: abecední, podle hodnocení (hlasů) a **Nejlepší shoda**. Nejlepší shoda řadí na začátek stanice, jejichž název se rovná hledanému textu, poté názvy, které jím začínají, poté názvy se slovem, které jím začíná, a zbytek abecedně. freeAudio si zvolené pořadí pamatuje pro příští otevření okna. Po vyhledávání je první stanice již vybrána, takže můžete v poli hledání stisknout `Tab` a poté `Enter` a přehrát ji. Stavový řádek oznámí, kolik stanic bylo nalezeno.

V rozbalovacím seznamu **Výstupní zařízení** v dolní části okna prohlížeče - mimo karty - jsou uvedena všechna výstupní zvuková zařízení rozpoznaná rozhraním BASS. Výběrem zařízení se na něj okamžitě přesměruje zvukový výstup a volba se trvale uloží; stejné zařízení se automaticky použije při příští relaci. Pokud vybrané zařízení není připojeno, doplněk se automaticky vrátí k výchozímu nastavení systému. Stisknutím `F11` kdekoli v Prohlížeči stanic otevřete jednodušší výběr zařízení na vyžádání. Tento výběr se nezobrazuje automaticky a otevře se pouze v případě, že BASS rozpozná více než jedno fyzické výstupní zařízení. Pokud je k dispozici pouze jedno zařízení, výběr není potřeba a freeAudio použije výchozí systémový výstup.

Ovládací prvky **Hlasitosti** (0-200) a **Efekty** ve stejné oblasti lze nastavit kdykoli, když je okno otevřené. V seznamu efektů lze současně aktivovat funkce Chorus, Compressor, Distortion, Echo, Flanger, Gargle, Reverb, Weird, EQ: Bass Boost, EQ: Treble Boost a EQ: Vocal Boost; změny se okamžitě aplikují na aktivní proud. Každý efekt lze také okamžitě přepnout klávesovými zkratkami `Ctrl+1` až `Ctrl+0`, aniž byste museli opustit klávesnici – viz Klávesové zkratky pro efekty níže.

Pokud je aktivován jeden nebo více EQ efektů, automaticky se zobrazí **ovládací prvek zesílení** pro každé aktivní pásmo. Zesílení lze nastavit v rozsahu od −15 dB do +15 dB; výchozí hodnoty jsou basy +9 dB, výšky +9 dB a vokál +6 dB. Ovládací prvky se zobrazují pouze pro zaškrtnutá EQ pásma a automaticky se skryjí, když je efekt odznačen. Hodnoty se trvale ukládají a obnoví se při příštím spuštění.

V dolní části okna se nachází také tlačítko **Přehrát/Pozastavit**. Pokud není přehrávána žádná stanice, spustí vybranou stanici; pokud je již přehrávána stanice, pozastaví přehrávání.

Tlačítko **Aktualizovat seznam stanic** okamžitě znovu synchronizuje místní katalog stanic s API Radio Browser, místo aby se čekalo na pravidelnou aktualizaci na pozadí. Během aktualizace je tlačítko deaktivováno a NVDA oznámí, že aktualizace probíhá; pokud jej stisknete znovu ještě před dokončením aktuální aktualizace, NVDA vás upozorní, že již jedna probíhá. Po dokončení aktualizace NVDA oznámí, že seznam stanic byl aktualizován, a aktuálně zobrazené výsledky vyhledávání nebo seznam podle země se automaticky obnoví, aby odrážely nová data.

Stisknutí `Alt+Enter` na stanici v seznamu (nebo volba **Podrobnosti o stanici** v její místní nabídce) zobrazí v samostatném dialogovém okně informace, jako je země, jazyk, žánr, formát, datový tok, webová stránka a adresa URL streamu. Každé pole se zobrazuje ve vlastním textovém poli určeném pouze pro čtení; mezi poli se můžete pohybovat pomocí klávesy Tab a všechny informace najednou zkopírovat do schránky pomocí tlačítka **Kopírovat vše do schránky**. Funguje to na kartách Všechny stanice i Oblíbené. Dialog obsahuje také pole **Právě hraje** se skladbou, kterou stanice právě vysílá; pokud stanice nehraje, freeAudio její stream krátce zkontroluje na pozadí a pole doplní, jakmile má odpověď.

### Kontextová nabídka stanice

Klepnutím pravým tlačítkem na stanici v seznamu Všechny stanice nebo Oblíbené, případně jejím vybráním a stiskem klávesy Nabídka nebo `Shift+F10`, otevřete kontextovou nabídku s rychlými akcemi:

- **Podrobnosti o stanici** — totéž jako `Alt+Enter` v seznamu stanic popsané výše.
- **Přidat do oblíbených** *(karta Všechny stanice)* / **Odstranit stanici** *(karta Oblíbené)*.
- **Přejmenovat stanici** *(karta Oblíbené)* — totéž jako `F9`.
- **Uložit zvukový profil pro tuto stanici** / **Vymazat zvukový profil** *(karta Oblíbené)* — viz Zvukový profil stanice.
- **Otestovat adresu URL** — zkontroluje, zda je datový tok vybrané stanice aktuálně dostupný, aniž by spustil přehrávání, a oznámí výsledek (dostupné, nebo důvod selhání, například chybu HTTP nebo vypršení časového limitu).

Zobrazí se pouze položky, které se vztahují na aktuální kartu a výběr; položky, které se nevztahují (například Smazat stanici u stanice, která není oblíbená), jsou z nabídky vynechány.

### Zkratky v dialogovém okně

Následující klávesy fungují pouze při aktivním okně Průzkumník stanic.

#### Klávesy F

| Zkratka | Funkce | Popis |
|---|---|---|
| `F1` | Průvodce nápovědou | Otevře soubor nápovědy doplňku ve výchozím prohlížeči. Nejprve se vyhledá průvodce pro aktivní jazyk NVDA; pokud není nalezen, otevře se výchozí průvodce. |
| `F2` | co se přehrává | Oznámí aktuálně přehrávanou stanici a název skladby. Dvojím stisknutím zobrazíte v dialogovém okně podrobnosti, jako je země, žánr a datový tok. Třikrát stiskněte pro zkopírování informací o aktuální skladbě (metadata ICY) do schránky, pokud jsou k dispozici; pokud metadata nejsou k dispozici, spustí se místo toho rozpoznávání hudby Shazam. Čtyřnásobným stisknutím vynutíte rozpoznání hudby v případě nesprávných metadat ICY. Probíhá-li nahrávání, oznámí se i jeho název. |
| `F3` | Předchozí položka | Na kartě Všechny stanice nebo Oblíbené: přesune na předchozí stanici a okamžitě zahájí přehrávání. Na kartě Podcasty: přesune na předchozí epizodu v seznamu epizod a přehraje ji. Na kartě Audioknihy: přesune na předchozí knihu a začne ji přehrávat. Na kartě Jukebox: přesune na předchozí skladbu ve vybrané položce jukeboxu a přehraje ji. Na kartě Jukebox ve složce další skladby nadále startují automaticky. Globální obdoba je `Ctrl+Win+F3` — viz [Přeskakování položek při zavřeném prohlížeči stanic](#přeskakování-položek-při-zavřeném-prohlížeči-stanic). |
| `F4` | Další položka | Na kartě Všechny stanice nebo Oblíbené: přesune na další stanici a okamžitě zahájí přehrávání. Na kartě Podcasty: přesune na další epizodu a přehraje ji. Na kartě Audioknihy: přesune na další knihu a začne ji přehrávat. Na kartě Jukebox: přesune na další skladbu ve vybrané položce jukeboxu a přehraje ji. Na kartě Jukebox ve složce další skladby nadále startují automaticky. Globální obdoba je `Ctrl+Win+F4`. |
| `Shift+F3` | Předchozí kanál / část / položka | Na kartě Podcasty: přejde o jeden kanál výše v seznamu odběrů. Na kartě Audioknihy: přesune na předchozí část aktuálně přehrávané knihy. Na kartě Jukebox: přejde o jednu položku jukeboxu (soubor nebo složku) výše v hlavním seznamu. Globální obdoba je `Ctrl+Win+Shift+F3`, která položku také přehraje. |
| `Shift+F4` | Další kanál / část / položka | Na kartě Podcasty: přejde o jeden kanál níže v seznamu odběrů. Na kartě Audioknihy: přesune na další část aktuálně přehrávané knihy. Na kartě Jukebox: přejde o jednu položku jukeboxu níže v hlavním seznamu. Globální obdoba je `Ctrl+Win+Shift+F4`, která položku také přehraje. |
| `F5` | Snížení hlasitosti | Sníží hlasitost o 5 (minimálně 0). |
| `F6` | Zvýšení hlasitosti | Zvýší hlasitost o 5 (maximálně 200). |
| `F7` | Pozastavení / obnovení | Pozastaví přehrávání stanice; obnoví přehrávání, pokud je pozastaveno a je načteno médium. |
| `F8` | Stop | Úplně zastaví aktuální stanici a resetuje přehrávač. |
| `F9` | Přejmenovat | Otevře dialogové okno pro přejmenování zaměřené stanice na kartě oblíbené. |
| `F11` | Vybrat výstupní zařízení | Otevře výběr hlavního výstupního zařízení, pokud BASS rozpozná více než jedno fyzické výstupní zařízení. Aktuální zařízení je předem vybráno; Enter volbu použije a uloží. |
| `F12` | Přidat záložku | Přidá záložku na aktuální pozici přehrávání části audioknihy, epizody podcastu nebo skladby v jukeboxu — obdoba `Ctrl+Win+F12` uvnitř okna. Viz [Záložky](#záložky). |

#### Seznam a navigační zkratky

| Zkratka | Funkce | Popis |
|---|---|---|
| `→` | Další položka / Posun vpřed | V seznamu stanic (Všechny stanice / Oblíbené) přejde na další stanici a okamžitě ji přehraje; na konci seznamu se vrátí na začátek. V seznamech položek Podcasty, Audioknihy nebo Jukebox při načteném a přehrávaném obsahu místo toho posouvá vpřed — stejně jako globální příkaz `Ctrl+Win+K` (viz Odstupňované posouvání výše). Konkrétně v seznamu epizod Podcastů, pokud ještě není nic načteno, přejde na další epizodu a přehraje ji. Totéž platí pro seznamy záložek pod těmito seznamy (viz [Záložky](#záložky)). |
| `←` | Předchozí položka / Posun zpět | V seznamu stanic přejde na předchozí stanici a přehraje ji; na začátku přeskočí na konec. V seznamech položek Podcasty, Audioknihy nebo Jukebox při načteném a přehrávaném obsahu místo toho posouvá zpět — stejně jako globální příkaz `Ctrl+Win+J`. V seznamu epizod Podcastů, pokud ještě není nic načteno, přejde na předchozí epizodu a přehraje ji. Totéž platí pro seznamy záložek pod těmito seznamy (viz [Záložky](#záložky)). |
| `Shift+→` | Transponovat nahoru | V seznamech položek Podcasty, Audioknihy nebo Jukebox: zvýší výšku tónu aktuálního přehrávání o jeden krok (0,25 půltónu), stejně jako globální příkaz `Shift+Win+K`. Totéž platí pro seznamy záložek pod těmito seznamy (viz [Záložky](#záložky)). |
| `Shift+←` | Transponovat dolů | V seznamech položek Podcasty, Audioknihy nebo Jukebox: sníží výšku tónu aktuálního přehrávání o jeden krok (0,25 půltónu), stejně jako globální příkaz `Shift+Win+J`. Totéž platí pro seznamy záložek pod těmito seznamy (viz [Záložky](#záložky)). |
| `Page Up` | Zvýšit rychlost přehrávání | V seznamech položek Podcasty, Audioknihy nebo Jukebox: zvýší rychlost přehrávání, stejně jako globální příkaz `Ctrl+Win+Shift+K`. Totéž platí pro seznamy záložek pod těmito seznamy (viz [Záložky](#záložky)). |
| `Page Down` | Snížit rychlost přehrávání | V seznamech položek Podcasty, Audioknihy nebo Jukebox: sníží rychlost přehrávání, stejně jako globální příkaz `Ctrl+Win+Shift+J`. Totéž platí pro seznamy záložek pod těmito seznamy (viz [Záložky](#záložky)). |
| `Alt+→` | Jemné přetočení vpřed (1 sekunda) | Na libovolné kartě Prohlížeče stanic, je-li něco načteno: přetočí vpřed přesně o 1 sekundu, stejně jako globální příkaz `Ctrl+Win+Alt+K`. Viz [Jemné přetáčení (1 sekunda)](#jemné-přetáčení-1-sekunda). |
| `Alt+←` | Jemné přetočení zpět (1 sekunda) | Na libovolné kartě Prohlížeče stanic, je-li něco načteno: přetočí zpět přesně o 1 sekundu, stejně jako globální příkaz `Ctrl+Win+Alt+J`. |
| `Ctrl+→` | Další epizoda / kniha / skladba | Na kartě Podcasty: přejde na další epizodu a přehraje ji. Na kartě Audioknihy (zaměřen seznam knihovny): přejde na další knihu. Na kartě Jukebox (zaměřen seznam položek nebo skladeb): přejde na další skladbu ve vybrané položce jukeboxu a přehraje ji. |
| `Ctrl+←` | Předchozí epizoda / kniha / skladba | Na kartě Podcasty: přejde na předchozí epizodu a přehraje ji. Na kartě Audioknihy: přejde na předchozí knihu. Na kartě Jukebox: přejde na předchozí skladbu ve vybrané položce jukeboxu a přehraje ji. |
| `Enter` | Přehrát / Přidat | V seznamu stanic nebo epizod: začne okamžitě přehrávat vybranou položku. Ve výsledcích vyhledávání na kartě Jukebox: přidá vybraný soubor do jukeboxu. V seznamu položek nebo skladeb na kartě Jukebox: přehraje zaměřenou položku přímo. V seznamech Všechny stanice a Oblíbené `Shift+Enter` oznámí skladbu, kterou vybraná stanice právě vysílá, aniž by spustil přehrávání. |
| `Mezerník` | Přehrát / Pozastavit / Náhled | Pozastaví, pokud se něco přehrává; v opačném případě spustí přehrávání vybrané položky. Ve výsledcích vyhledávání na kartě Jukebox: přepne náhled (přehrát/zastavit) vybraného souboru. V seznamu položek nebo skladeb na kartě Jukebox: pozastaví, pokud se přehrává, jinak přehraje zaměřenou položku. |
| `Ctrl+Tab` | Další karta | Přepne na další kartu (Všechny stanice → Oblíbené → Nahrávání → Časovač → Oblíbené skladby → Podcasty → Audioknihy → Jukebox → Ekvalizér). |
| `Ctrl+Shift+Tab` | Předchozí karta | Přepne na předchozí kartu. |
| `Escape` | Skrýt | Skryje okno; doplněk pokračuje v přehrávání na pozadí. |

#### Klávesové zkratky pro hlasitost

| Zkratka | Funkce | Popis |
|---|---|---|
| `Ctrl+↑` | Zvýšení hlasitosti | Zvýší hlasitost o 5. Funguje pouze při otevřeném okně prohlížeče. |
| `Ctrl+↓` | Snížení hlasitosti | Sníží hlasitost o 5. Funguje pouze při otevřeném okně prohlížeče. |

#### Klávesové zkratky pro efekty

| Zkratka | Funkce | Popis |
|---|---|---|
| `Ctrl+1` | Přepnout Chorus | Zapne nebo vypne efekt Chorus a okamžitě jej použije na aktivní datový tok. |
| `Ctrl+2` | Přepnout Compressor | Zapne nebo vypne efekt Compressor a okamžitě jej použije na aktivní datový tok. |
| `Ctrl+3` | Přepnout Distortion | Zapne nebo vypne efekt Distortion a okamžitě jej použije na aktivní datový tok. |
| `Ctrl+4` | Přepnout Echo | Zapne nebo vypne efekt Echo a okamžitě jej použije na aktivní datový tok. |
| `Ctrl+5` | Přepnout Flanger | Zapne nebo vypne efekt Flanger a okamžitě jej použije na aktivní datový tok. |
| `Ctrl+6` | Přepnout Gargle | Zapne nebo vypne efekt Gargle a okamžitě jej použije na aktivní datový tok. |
| `Ctrl+7` | Přepnout Reverb | Zapne nebo vypne efekt Reverb a okamžitě jej použije na aktivní datový tok. |
| `Ctrl+8` | Přepnout EQ: Bass Boost | Zapne nebo vypne pásmo EQ: Bass Boost a okamžitě jej použije na aktivní datový tok. |
| `Ctrl+9` | Přepnout EQ: Treble Boost | Zapne nebo vypne pásmo EQ: Treble Boost a okamžitě jej použije na aktivní datový tok. |
| `Ctrl+0` | Přepnout EQ: Vocal Boost | Zapne nebo vypne pásmo EQ: Vocal Boost a okamžitě jej použije na aktivní datový tok. |

Každá zkratka odpovídá zaškrtnutí nebo odškrtnutí příslušné položky v seznamu **Efekty**: NVDA oznámí, zda byl efekt zapnut nebo vypnut, změna se automaticky uloží a ovládací prvek zesílení pro dané pásmo (pokud existuje) se podle toho zobrazí nebo skryje.

#### Zkratky ekvalizéru

| Zkratka | Funkce | Popis |
|---|---|---|
| `Ctrl+E` | Přepnout ekvalizér | Na každé kartě: zapne nebo vypne jedenáctipásmový ekvalizér, aniž byste opustili aktuální kartu. NVDA oznámí, zda byl zapnut, nebo vypnut. |
| `Ctrl+P` | Vybrat předvolbu | Na každé kartě: otevře dialog s předvolbami ekvalizéru. Výběr předvolby ji použije, zapne ekvalizér, pokud byl vypnutý, a oznámí její název. Viz [Jedenáctipásmový ekvalizér](#jedenáctipásmový-ekvalizér). |
| `Ctrl+S` | Uložit předvolbu | Na kartě Ekvalizér: uloží posuvníky do vybrané předvolby (Uložit předvolbu jako, pokud je vybrána **Vlastní**). |
| `Ctrl+Shift+S` | Uložit předvolbu jako | Na kartě Ekvalizér: požádá o název a uloží posuvníky jako novou předvolbu. |

#### Klávesové zkratky Alt

| Zkratka | Funkce | Popis |
|---|---|---|
| `Alt+R` | Přejít na vyhledávací pole | Přesune fokus na textové pole pro vyhledávání. Vyhledá v rádiovém prohlížeči text ve vyhledávacím poli; současně se vyhledává název, země a žánr. |
| `Alt+V` | Přidat / odebrat oblíbené | Přidá vybranou stanici do oblíbených; pokud již v seznamu je, odebere ji. |
| `Alt+1` | Všechny stanice | Přepne na kartu Všechny stanice. |
| `Alt+2` | Oblíbené | Přepne na kartu Oblíbené. |
| `Alt+3` | Nahrávání | Přepne na kartu Nahrávání. |
| `Alt+4` | Časovač | Přepne na kartu Časovač. |
| `Alt+5` | Oblíbené skladby | Přepne na kartu Oblíbené skladby. |
| `Alt+6` | Podcasty | Přepne na kartu Podcasty. |
| `Alt+7` | Audioknihy | Přepne na kartu Audioknihy. |
| `Alt+8` | Jukebox | Přepne na kartu Jukebox, zaměřenou na vyhledávací pole disku. |
| `Alt+9` | Ekvalizér | Přepne na kartu Ekvalizér. |
| `Alt+K` | Zavřít | Zavře okno; doplněk pokračuje v přehrávání na pozadí. |

## Oblíbené

Seznam oblíbených stanic je trvale uložená osobní sbírka stanic. Chcete-li přidat stanici, vyberte ji v seznamu a stiskněte tlačítko Přidat do oblíbených nebo použijte klávesovou zkratku `Alt+V`. Stejná klávesová zkratka odstraní stanici, která je již v seznamu, když je vybrána.

Oblíbené lze přehrávat pomocí kláves `Ctrl+Win+→` a `Ctrl+Win+←`; tyto klávesové zkratky fungují, i když není otevřeno okno prohlížeče.

Chcete-li stanici ze seznamu oblíbených odstranit, vyberte ji a stiskněte tlačítko **Odstranit stanici** nebo klávesu `Odstranit`. Po odstranění se zaměření a výběr automaticky přesunou na další stanici v seznamu. Pokud byla odstraněná stanice poslední, přesune se fokus na předchozí stanici. Pokud se seznam vyprázdní, fokus se přesune na tlačítko Play.

### Kategorie oblíbených

**Vše** je trvalý hlavní seznam oblíbených. Nové oblíbené se přidávají pouze
do seznamu Vše. Použijte seznam **Kategorie** a jeho kontextovou nabídku (klávesa Nabídka/Aplikace,
**Shift+F10** nebo pravé tlačítko myši) pro příkazy Nová, Přejmenovat, Odstranit, Posunout kategorii nahoru a
Posunout kategorii dolů. Tyto akce nemají samostatná tlačítka. Odstranění kategorie nikdy
neodstraní její stanice. Stanice může patřit do několika kategorií; každá kategorie
si udržuje vlastní pořadí. Stávající štítky skupin zůstávají samostatné a nepřevádějí se.

Se zaměřením v seznamu kategorií stiskněte **čárku** pro výběr vlastní kategorie,
šipkami zvolte její novou pozici a opětovným stisknutím **čárky** ji
na tuto pozici umístěte. Kategorie a její zapamatovaný kurzor stanice
zůstávají aktivní během výběru cíle. Klávesa Escape, opuštění seznamu nebo umístění
na stejnou pozici přesun zruší. Vše je pevně první a nelze je vybrat
ani použít jako cíl umístění. Pořadí se uloží okamžitě; členství v kategoriích
a kurzor stanice každé kategorie zůstávají beze změny.

V seznamu stanic označte stanice klávesou **`.`** a poté stiskněte **Ctrl+C**. Vyberte vlastní
kategorii, vraťte se do jejího seznamu stanic a stiskněte **Ctrl+V**. Tyto operace kopírují
odkazy, nikoli záznamy stanic; duplicity se přeskočí. Bez označení Ctrl+C
zkopíruje stanici se zaměřením. Kontextová nabídka seznamu stanic v Oblíbených nabízí
stejné akce Kopírovat/Vložit, včetně Vložit v prázdné vlastní kategorii.
Tyto akce nemají samostatná tlačítka.
Interní vyrovnávací paměť kopírování přežije skrytí okna, ale ne restart NVDA.
Stávající přehrávání pomocí Doleva/Doprava, Mezerník, Enter, označování rozsahu a přesun stanic čárkou
(výběr/umístění) zůstávají k dispozici. V seznamu stanic čárka mění pořadí pouze v aktuální kategorii.
Delete ve vlastní kategorii po potvrzení odebere členství; Delete ve
Vše po potvrzení odstraní oblíbenou stanici a její členství v kategoriích.

**Ctrl+Win+PageUp / PageDown** přepíná mezi kategoriemi včetně Vše. Uvnitř aktivní
stránky Oblíbené to aktualizuje seznam a obnoví jeho kurzor bez přehrávání.
Mimo ni se začne přehrávat první stanice; prázdná kategorie ponechá přehrávání
beze změny. Tyto zkratky oznamují pouze název kategorie. Přímé procházení
seznamu kategorií oznamuje její název a počet stanic. **Ctrl+Win+Doleva/Doprava**
poté navigují v rámci vybrané kategorie. Navigace přehráváním synchronizuje
výběr v Oblíbených bez přesunu zaměření klávesnice; filtr, který tuto stanici skrývá,
se zruší. Dialog uložení profilu identifikuje vybranou cílovou stanici.

Po odebrání z vlastní kategorie zůstane zaměření v seznamu stanic a
vybere se další zbývající stanice, nebo předchozí, pokud žádná další není.
Hromadné odebrání a filtry zachovávají kotvu zbývajícího kurzoru. Pokud se
kategorie vyprázdní, zaměření přejde na Play, stejně jako ve Vše.

Při prvním běžném vstupu do seznamu v každé kategorii v rámci znovu použitého okna
proběhne nativní hlášení seznamu/stanice NVDA dříve než krátká nápověda ke klávesnici. Běžná navigace,
obnovení a opakované návraty nápovědu neopakují. Stiskem **Nahoru** bez
modifikátorů na první stanici ji vyžádáte znovu bez přesunu výběru.
Nahoru jinde zachovává nativní chování. Nápověda ve Vše vynechává Vložit, které
tam není k dispozici. Nápověda používá zprávy NVDA s normální prioritou po nativním zpracování
zaměření položky, bez pevných časových prodlev a bez nahrazení hlášení stanice.

Poslední kategorie, každý kurzor a obě pořadí kategorií/členů se ukládají do
`favoriteCategories.json` vedle `freeAudio_favorites.json`. Jejich obnovení
nespouští přehrávání. Původní soubor oblíbených zůstává zpětně kompatibilní.
Kategorie odkazují na UUID, u starších stanic bez UUID na hash adresy URL;
změna takové starší adresy URL může vyžadovat opětovné přidání jejích členství. UUID musí
stanice identifikovat jednoznačně, stejně jako ve stávající architektuře oblíbených.
Chybějící/odstraněné odkazy se odstraní. Neplatná metadata kategorií se vrátí na
Vše a před prvním přepisem se zálohují. Zálohujte **oba** soubory:
stávající exporty JSON/M3U stále exportují Vše bez metadat kategorií. Starší
verze doplňku kategorie ignorují. Názvy uživatelských kategorií se nepřekládají.

### Označení a odstranění více položek

Oblíbené, oblíbené skladby, knihovna audioknih a seznam jukeboxu podporují označení několika položek a jejich společné odstranění v jednom kroku:

- Stiskněte **`.`** (tečku) na zvýrazněné položce pro její označení nebo zrušení označení. Oblíbené stanice jednou použijí stávající přeloženou zprávu „Označeno: …“ nebo „Označení zrušeno: …“, bez přidaného počtu vybraných položek a bez druhého syntetického přečtení řádku. Řádek označené položky je označen jako „(označeno)“, aby byl její stav jasný při procházení seznamu.
- Stisknutím **`Shift+Home`** označíte nebo odznačíte všechny položky od aktuální až po první položku v seznamu, nebo **`Shift+End`** totéž dolů po poslední položku. Zda bude rozsah označen nebo odznačen, se rozhoduje podle aktuálního stavu aktuální položky, takže se celý rozsah vždy v jednom kroku pohybuje stejným směrem. Fokus se poté přesune na vzdálenější konec rozsahu a NVDA oznámí, kolik položek se změnilo.
- Stiskněte **`Delete`** pro odstranění všech označených položek najednou. Pokud není nic označeno, `Delete` stále odstraní pouze aktuálně vybranou položku, jako dříve; v knihovně Audioknih freeAudio nejprve požádá o potvrzení.
- Kontextová nabídka pravého tlačítka (klávesa Nabídka / `Shift+F10`) každého seznamu obsahuje příkaz **Odstranit vybrané**, aktivní pouze tehdy, je-li označena alespoň jedna položka, který dělá totéž.
- Před jakýmkoli odstraněním se zobrazí jedno potvrzovací dialogové okno shrnující, kolik položek bude odstraněno.

Označení jsou specifická pro každý seznam a po odstranění položek (nebo jejich jednotlivém odznačení) se vymažou; mezi relacemi se neukládají.

Seznamy záložek na kartách Podcasty, Audioknihy a Jukebox používají stejné označování klávesou `.` a označené záložky jsou ty, na které působí příkazy **Odstranit vybrané**, **Opakovat mezi označenými záložkami** a **Uložit zvukový úryvek mezi označenými záložkami** — viz [Záložky](#záložky).

### Export a import oblíbených stanic

Záložka Oblíbené obsahuje dvě tlačítka pro zálohu a obnovu seznamu stanic:

**Exportovat oblíbené…** — uloží celý seznam oblíbených do souboru. V dialogu uložení si můžete vybrat ze dvou formátů:

- **JSON** (`.json`) — úplná záloha zachovávající názvy stanic, adresy URL streamů a veškerá metadata. Doporučeno pro pozdější obnovu seznamu nebo jeho přenos na jiný počítač.
- **Playlist M3U** (`.m3u`) — standardní formát playlistu kompatibilní s většinou mediálních přehrávačů a rozhlasových aplikací. Upozorňujeme, že M3U neukládá všechna metadata stanice, takže obnova z M3U může mít méně podrobností než záloha JSON.

**Importovat oblíbené…** — načte stanice z dříve exportovaného souboru JSON nebo M3U. Po výběru souboru se zobrazí dotaz, jak stanice přidat:

- **Ano (sloučit)** — přidá importované stanice do stávajícího seznamu bez odebrání aktuálních oblíbených. Duplicitní stanice se nepřidávají dvakrát.
- **Ne (nahradit)** — zcela vymaže aktuální seznam oblíbených a nahradí ho obsahem importovaného souboru.
- **Zrušit** — vrátí se do prohlížeče bez provedení jakýchkoli změn.

Po úspěšném importu se automaticky obnoví seznam oblíbených, seznam stanic naplánovaných nahrávání a seznam stanic časovače.

### Organizace oblíbených do skupin

Oblíbené mohou patřit do složky/skupiny, což se v seznamu zobrazuje jako přípona „— Skupina" za názvem stanice (například „NPR Newscast — NPR").

- **Import z M3U** — pokud soubor používá značku `group-title` (konvence používaná programem DVBViewer a většinou ostatních editorů a přehrávačů M3U) k organizaci stanic do složek, freeAudio ji přečte a při importu zachová skupinu každé stanice. Export oblíbených zpět do M3U zapíše stejnou značku, takže struktura složek přežije cestu tam i zpět přes freeAudio.
- **Ruční přiřazení nebo odebrání skupiny** — označte jednu nebo více oblíbených stanic pomocí `.` (viz [Označení a odstranění více položek](#označení-a-odstranění-více-položek) výše), poté zvolte **Přiřadit ke skupině…** z kontextové nabídky (klávesa Nabídka / `Shift+F10`) a zadejte název skupiny. Ponechte pole prázdné, chcete-li označené oblíbené ze skupiny odebrat. Pokud není nic označeno, příkaz se použije na aktuálně vybranou oblíbenou stanici.
- **Filtrování podle skupiny** — pole Filtr nad seznamem oblíbených odpovídá také názvům skupin a přijímá více slov, z nichž každé může odpovídat jinému poli. Například zadání `Houston Classical` najde „Houston Public Media Classical", i když se tato přesná fráze nikde nevyskytuje — „Houston" odpovídá skupině a „Classical" odpovídá názvu stanice.

### Změna pořadí oblíbených stanic

Když je na kartě Oblíbené vybrána stanice, stisknutím tlačítka `čárka` přejděte do režimu přesunu - ozve se pípnutí. Pomocí šipek přejděte na cílovou pozici a znovu stiskněte `čárku`. Stanice se umístí na zvolenou pozici a nové nastavení se okamžitě uloží. Dalším stisknutím `čárky` na stejné pozici se přesun zruší.

### Přímé klávesové zkratky pro oblíbené stanice

Každá stanice v seznamu oblíbených je zaregistrována jako samostatný skript v dialogovém okně Vstupní gesta NVDA, v kategorii **freeAudio Stations**. Libovolné stanici můžete přiřadit klávesovou zkratku a stisknout ji odkudkoli — bez nutnosti otevírat okno prohlížeče.

Přiřazení klávesové zkratky:

1. Otevřete nabídku NVDA → Předvolby → Vstupní gesta.
2. Rozbalte kategorii **freeAudio Stations**.
3. Vyhledejte stanici podle názvu, vyberte ji a stiskněte **Přidat**.
4. Stiskněte požadovanou kombinaci kláves a potvrďte.

Po stisknutí zkratky se stanice okamžitě spustí. Pokud stanici odeberete z oblíbených, její položka z kategorie zmizí a případná přiřazená zkratka se automaticky odstraní. Když do oblíbených přidáte novou stanici, ihned se v kategorii zobrazí — není třeba znovu otevírat dialog Vstupní gesta.

### Přidání vlastní stanice

Chcete-li přidat stanici, která se nenachází v Prohlížeči rádií, použijte tlačítko Přidat vlastní stanici. V zobrazeném dialogovém okně zadejte název stanice a adresu URL streamu a přidejte ji přímo mezi oblíbené. Vlastní stanice lze přehrávat a měnit jejich pořadí stejně jako ostatní oblíbené stanice.

V tomto dialogovém okně jsou k dispozici dvě další tlačítka:

- **Otestovat adresu URL** — před přidáním stanice zkontroluje zadanou adresu URL streamu a oznámí, zda je dostupná. Užitečné pro zachycení překlepu nebo nefunkčního odkazu dříve, než skončí ve vašem seznamu oblíbených.
- **Přidat do adresáře Radio Browser…** — otevře [stránku pro odeslání do Radio Browser](https://www.radio-browser.info/add) ve výchozím prohlížeči, abyste mohli stanici po ověření její funkčnosti sdílet se širší komunitou Radio Browser. Co formulář pro odeslání očekává, najdete výše v části Přidání stanice do aplikace Radio Browser.

### Zvukový profil stanice

**Uložit zvukový profil pro tuto stanici** identifikuje vybranou cílovou stanici
a nabízí šest nezávisle slučovaných voleb:

| Volba | Aktualizovaná nastavení |
| --- | --- |
| Pouze hlasitost | Hlasitost přehrávání |
| Pouze efekty | Aktivní efekty a jejich parametry zesílení |
| Hlasitost a efekty | Obojí z výše uvedeného |
| Pouze ekvalizér | Grafický EQ zap./vyp. a všech jedenáct zesílení pásem |
| Hlasitost a ekvalizér | Hlasitost a grafický EQ |
| Hlasitost, ekvalizér a efekty | Všechny tři skupiny |

Nevybrané skupiny a neznámá starší pole se zachovají. Při změně stanice
se chybějící skupiny řídí globální konfigurací, nikoli přepsáními
předchozí stanice. Použití profilu aktualizuje přehrávač a zobrazené hodnoty,
aniž by tyto hodnoty zapisovalo do globální konfigurace. Stanice má jeden profil sdílený
ve Vše i ve všech vlastních kategoriích. Ostatní média zachovávají své volby rychlosti/transpozice.

Starší `volume`, `fx` a `eq_gains` se nadále načítají bez destruktivní migrace.
Staré `eq_gains` jsou parametry efektů zesílení Basy/Výšky/Vokály, **nikoli** jedenáct
grafických pásem; zůstávají v Efektech. Nové `graphic_eq` ukládá `enabled` a jedenáct
seřazených `gains`. Starší profil bez něj používá globální grafický EQ. Starší verze
doplňku bez grafického EQ stanice toto pole ignorují, ale zachovají původní pole profilu. Čtečky desetipásmových profilů jedenáctipásmovým profilům nerozumí a vrátí se ke globálnímu EQ. Pokud se můžete vrátit ke starší verzi, zálohujte profily stanic před jejich přepsáním. Stávající devítipásmové a desetipásmové profily se načtou s novými pásmy na nule, bez přepsání uložených dat.

Ruční ovládací prvky EQ aktualizují odpovídající globální výchozí hodnoty jako dříve,
přičemž zachovávají ostatní aktuálně zobrazená pásma stanice. Tlačítko Uložit
na stránce EQ ukládá celou zobrazenou křivku jako globální konfiguraci, nikoli jako
profil stanice. Uložit zvukový profil zachytí aktuální nastavení přehrávače.
**Vymazat zvukový profil** odstraní celý profil stanice; další přehrávání
použije globální výchozí hodnoty. Není zavedeno žádné samostatné vymazání jedné skupiny.
Obě tlačítka profilu vyžadují vybranou oblíbenou stanici.

Pokud nelze načíst hlavní soubor oblíbených, odkazy na kategorie se zachovají a soubor je po zbytek relace chráněn proti zápisu. Zkontrolujte protokol NVDA, soubor obnovte nebo opravte a před dalším ukládáním oblíbených restartujte NVDA. Soubory oblíbených v UTF-8 s BOM jsou přijímány.

## Jedenáctipásmový ekvalizér

Karta **Ekvalizér** je poslední kartou v prohlížeči stanic (`Alt+9`, když jsou povoleny všechny moduly). Pomocí **Ekvalizér zap./vyp.** ho zapnete nebo vypnete. Vypnutím zůstanou nastavení pásem zachována. `Ctrl+E` dělá totéž z kterékoli karty.

Jedenáct posuvníků ovládá pásma **32, 64, 125, 250, 500, 1000, 2000, 4000, 8000, 12000 a 16000 Hz**, od **−20 do +20 dB** v krocích po 1 dB. K posuvníku se dostanete pomocí Tab a Shift+Tab a poté jej upravujete jako vlastní posuvníky hlasu NVDA: `↑` a `Page Up` hodnotu zvyšují, `↓` a `Page Down` ji snižují, `Page Up` a `Page Down` ji mění o 3 dB najednou a `Home` a `End` skočí na nejvyšší a nejnižší hodnotu. NVDA oznámí frekvenci, když pásmo získá fokus, včetně navigace klávesou Tab. Úpravy šipkami oznamují pouze hodnotu se znaménkem v dB prostřednictvím nativního přístupného posuvníku, bez druhé zprávy ve frontě. Změny se projeví během přehrávání.

Seznam **Předvolba** je mezi zaškrtávacím polem a posuvníky. Výběr předvolby nastaví všech jedenáct posuvníků na její křivku a pokud je ekvalizér vypnutý, zapne ho. Vestavěné předvolby jsou Plochá, Klasika, Klub, Dance, Zesílení basů, Zesílení výšek, Sluchátka, Živě, Party, Pop, Reggae, Rock, Ska, Jemná, Techno a Řeč (méně dunění a srozumitelnější hlasy, užitečné pro podcasty a audioknihy), následované předvolbami, které si sami přidáte. Jsou to výchozí body: vestavěné křivky jsou mírné a žádné pásmo nepřesahuje +9 dB. **Vlastní** znamená, že posuvníky nepatří k žádné předvolbě; opětovný výběr vrátí vaši poslední ručně vytvořenou křivku. Pohyb posuvníku při vybrané předvolbě ponechá předvolbu vybranou a označí ji „(upraveno)“, dokud ji neuložíte nebo nevyberete jinou. Volbou **Plochá** nastavíte všech jedenáct pásem zpět na 0 dB.

Předvolby lze upravovat, mazat a přidávat:

- **`Ctrl+S`** uloží posuvníky do vybrané předvolby, včetně vestavěných. Při vybrané **Vlastní** funguje jako Uložit předvolbu jako.
- **`Ctrl+Shift+S`** požádá o název a uloží posuvníky jako novou předvolbu. Pokud je název již použit, budete před nahrazením dotázáni.
- Kontextová nabídka seznamu předvoleb (klávesa Aplikace, `Shift+F10` nebo pravé tlačítko myši) nabízí **Uložit předvolbu**, **Uložit předvolbu jako**, **Smazat předvolbu** a **Obnovit výchozí předvolby**. Smazat odstraní vybranou předvolbu po potvrzení, i vestavěnou. Obnovit výchozí předvolby vrátí smazané vestavěné předvolby a zahodí vaše změny v nich; předvolby, které jste vytvořili, zůstanou zachovány.
- Vaše změny se ukládají do souboru `freeAudio_eq_presets.json` ve složce konfigurace NVDA. Vestavěné předvolby, které jste nikdy nezměnili, tak mohou být aktualizacemi doplňku dále vylepšovány.
- Předvolba pouze vyplní posuvníky. Chcete-li zachovat křivku pro jednu stanici, uložte ji do zvukového profilu stanice (viz [Zvukový profil stanice](#zvukový-profil-stanice)).

`Ctrl+E` (zapnout/vypnout ekvalizér) a `Ctrl+P` (výběr předvolby v dialogu) fungují na každé kartě Prohlížeče stanic, takže můžete měnit předvolby bez přepínání karet.

Hodnoty posuvníků se používají a zapisují do konfigurace NVDA průběžně, jak je měníte, a při spuštění NVDA se obnovují. Ekvalizér poskytuje globální výchozí hodnoty pro stanice a další média; položka s uloženým profilem grafického ekvalizéru tyto výchozí hodnoty přepíše. Úprava nebo přepnutí načtené křivky stanice zachová její ostatní pásma. Stávající nastavení zesílení zachovávají pozice pásem, včetně 16000 Hz. Dřívější zesílení 62 Hz nyní ovládá 64 Hz. Nové 32 Hz začíná na 0 dB; starší devítipásmová nastavení dostanou také plochý pás 12000 Hz.

Při všech pásmech na 0 dB ekvalizér zachovává původní hlasitost. Každý posuvník upravuje svůj zvýrazňovací filtr, aniž by automaticky měnil celkovou hlasitost. Přehrávané streamy a DSP callbacky používají 32bitový float, takže hodnoty EQ nad plnou úrovní se zachovají až do závěrného míchání hlasitosti kanálů. Nižší hlasitost přehrávání proto brání zbytečnému vnitřnímu ořezání PCM16; dostatečně velká zesílení však mohou stále přetížit konečný výstup. Neexistuje pevný předzesilovač, automatická normalizace ani nový limiter. Efekt Podivný zachovává svůj původní přenos v doméně PCM16 prostřednictvím explicitního převodu float bufferu.

Chcete-li ekvalizér přepínat při zavřeném prohlížeči, přiřaďte gesto příkazu **Zapnout/vypnout ekvalizér** v nabídce NVDA → Předvolby → Vstupní gesta → **freeAudio**. Tento příkaz nemá výchozí gesto. Stávající efekty zesílení basů, výšek a vokálů zůstávají dostupné vedle jedenáctipásmového ekvalizéru.

## Efekt Podivný

**Podivný** se zobrazuje v seznamu efektů v prohlížeči stanic i v nastavení freeAudia hned za **Reverb**. Zaškrtnutím nebo odškrtnutím zapnete či vypnete jeho usměrněný, nelineární zvuk. Lze ho kombinovat s ekvalizérem a dalšími efekty.

Chcete-li jeho stav uložit pro oblíbenou stanici, použijte **Uložit zvukový profil** a zvolte **Pouze efekty** nebo **Hlasitost a efekty**. Uložený stav zapnuto/vypnuto se obnoví spolu s ostatními efekty stanice. Stanice bez profilu používají globální nastavení efektů. **Zapnout/vypnout Podivný** je dostupné také v dialogu Vstupní gesta NVDA v kategorii **freeAudio**, bez výchozího gesta.

## Rozpoznávání hudby

Třikrát stisknete klávesy `Ctrl+Win+I`, čímž spustíte rozpoznávání hudby založené na technologii Shazam pro aktuálně přehrávaný stream. Rozpoznávání se spustí pouze v případě, že nejsou k dispozici metadata ICY (informace o skladbě vysílané stanicí); pokud jsou metadata přítomna, zkopírují se místo toho do schránky. Čtyřnásobné stisknutí `Ctrl+Win+I` vynutí rozpoznání, i když stanice posílá metadata, což pomáhá, když jsou tato metadata chybná.

Rozpoznávání probíhá takto: pomocí ffmpeg se ze streamu zachytí krátký zvukový vzorek (ffmpeg se představuje jako přehrávač médií, takže odpovídají i stanice, které neznámé programy odmítají), použije se algoritmus otisků Shazam a výsledek se odešle na servery Shazam. Pokud je rozpoznání úspěšné, NVDA oznámí název skladby, interpreta, album a rok vydání a automaticky je zkopíruje do schránky. Je-li zapnutá volba **Uložení oblíbených skladeb do textového souboru**, výsledek rozpoznání se navíc připojí do souboru `likedSongs.txt`.

Rozpoznávání vzorkuje zvuk, který skutečně posloucháte. Pokud jste živou stanici přetočili zpět pomocí časového posunu, vzorek se odebere z místa, které posloucháte, ne z živého okraje; u epizod podcastů, audioknih a skladeb jukeboxu se odebere z aktuální pozice přehrávání.

Pokud ffmpeg stream nedokáže přečíst přímo — například proto, že stanice jeho připojení odmítne, nebo proto, že adresa streamu končí na `.nsv` (typické pro servery SHOUTcast), což způsobí, že ffmpeg chybně rozpozná formát zvuku — freeAudio sám zaznamená krátký vzorek ze streamu a nechá ffmpeg dekódovat tento soubor. Děje se to automaticky; není pro to žádné nastavení.

**Zvuková zpětná vazba:** Při zahájení rozpoznávání zazní dvě stoupající pípnutí a při jeho ukončení dvě klesající pípnutí. Během procesu se každé 2 sekundy ozve krátké pípnutí.

**Požadavky:** Je vyžadován soubor ffmpeg.exe. Automaticky se použije soubor ffmpeg.exe umístěný ve složce doplňku; pokud je v jiném umístění, cestu k němu lze nastavit v Nastavení. Stáhněte si soubor ffmpeg ze stránek [ffmpeg.org](https://ffmpeg.org/download.html).

**Poznámka ke stanicím vkládajícím reklamy:** některé stanice přehrávají krátkou reklamu při každém novém připojení ke svému streamu, oddělenou od vysílání, které již posloucháte. Rozpoznávání se vyhýbá vzorkování této reklamy tím, že místo otevření nového připojení znovu použije stávající připojení FreeRadia k datovému toku na pozadí (stejné, jaké se používá pro Časový posun) — díky tomu rozpozná to, co skutečně hraje, a ne reklamu. Toto funguje automaticky a nevyžaduje žádné nastavení.

## Zrcadlo zvuku

Klávesová zkratka `Ctrl+Win+M` zrcadlí aktuálně přehrávaný datový tok na druhé výstupní zvukové zařízení současně. To je užitečné pro poslech na dvou různých zařízeních současně, například na reproduktorech a sluchátkách.

Při prvním stisknutí se zobrazí dialogové okno výběru se seznamem dostupných výstupních zařízení. Po výběru zařízení se zahájí zrcadlení a hlavní přehrávání pokračuje bez přerušení. Dalším stisknutím zkratky se zrcadlení zastaví.

**Případy použití:**

- **Reproduktory + sluchátka** - Nechte hosta sledovat stejné vysílání na sluchátkách, zatímco vy budete poslouchat přes reproduktory počítače.
- **Nastavení nahrávání** - Hlavní výstup nasměrujte do reproduktorů a druhý výstup do externího rekordéru nebo zvukového rozhraní pro externí nahrávání.
- **Více místností** - Přehrávejte současně přes reproduktor Bluetooth a vestavěný reproduktor; k přenosu zvuku do jiné místnosti není třeba žádný další software.
- **Vzdálené monitorování** - Při sdílení obrazovky nebo relaci vzdálené plochy může místní i vzdálená strana slyšet stejný stream současně.

## Režim hudby na pozadí (Obligato)

Klávesová zkratka `Ctrl+Win+Shift+M` přehrává oblíbenou stanici tiše na pozadí, a to na zcela samostatném zvukovém enginu odděleném od hlavního přehrávače - jako jemná hudební kulisa běžící pod tím, co právě děláte.

Při prvním stisknutí se otevře dialogové okno se třemi ovládacími prvky:

- **Stanice na pozadí** - seznam vašich oblíbených stanic, ze kterého vyberete, která se bude na pozadí opakovaně přehrávat. Vyžaduje alespoň jednu oblíbenou položku; pokud je váš seznam oblíbených prázdný, freeAudio vás vyzve, abyste nejprve přidali stanici (`Ctrl+Win+V` během přehrávání stanice).
- **Zvukový výstup** - přes které zařízení se stanice na pozadí přehrává: **Stejné jako hlavní výstup** (výchozí), **Výchozí zařízení systému**, nebo libovolné konkrétní zařízení, které freeAudio dokáže rozpoznat.
- **Hlasitost na pozadí** - jak hlasitě se stanice na pozadí přehrává, vyjádřeno jako procento aktuální hlasitosti hlavního přehrávače (25 %, 50 %, 75 %, 100 %, 125 % nebo 150 %). Vaše volby se uloží pro příště.

Po spuštění pokračuje stanice na pozadí v přehrávání nezávisle na hlavním přehrávači - přepnutí stanice, podcastu nebo audioknihy v hlavním přehrávači, nebo jeho úplné zastavení, režim Obligato nijak nepřeruší. Automaticky zůstávají s hlavním přehrávačem propojené dvě věci:

- **Hlasitost** - hlasitost na pozadí je průběžně udržována na zvoleném procentu aktuální hlasitosti hlavního přehrávače, takže zvýšení nebo snížení hlavní hlasitosti (`Ctrl+Win+↑`/`↓`) stejným poměrem změní i hudbu na pozadí.
- **Pozastavení** - pozastavení hlavního přehrávače (`Ctrl+Win+P`) pozastaví i stanici na pozadí a obnovení hlavního přehrávače ji zase obnoví. Úplné zastavení hlavního přehrávače se za pozastavení nepovažuje, takže stanice na pozadí hraje dál.

Kdykoli režim Obligato zastavíte opětovným stisknutím `Ctrl+Win+Shift+M`.

## Nahrávání

Nahrávky se ve výchozím nastavení ukládají do složky `Dokumenty\freeAudio Recordings\`. Název souboru obsahuje název stanice (nebo název skladby v režimu nahrávání skladeb) a čas zahájení nahrávání. Složku nahrávek lze kdykoli změnit v nabídce NVDA → Předvolby → Nastavení → freeAudio → **Složka nahrávek**.

Nastavení **Výstupní formát nahrávky** určuje, jak se dokončené nahrávky ukládají:

- **Původní formát streamu** zapíše stream přesně tak, jak byl přijat. Vysílání HLS tak může vytvořit soubor `.ts`.
- **Pouze zvuk, původní kodek** odstraní vrstvu videa/kontejneru, aniž by přeekódoval zvuk. Například zvuk AAC z nahrávky HLS `.ts` se obvykle uloží jako `.m4a` při zachování kvality vysílání.
- **MP3** převede zvuk po nahrání pomocí zvoleného datového toku. Převod používá `ffmpeg.exe` dodávaný s FreeRadiem a probíhá na pozadí, aby NVDA zůstalo responzivní. Pokud převod selže, zachová se původní nahrávka.

**Okamžité nahrávání:** Během přehrávání stanice stiskněte jednou klávesy `Ctrl+Win+E`. Dalším stisknutím nahrávání zastavíte. Přehrávání pokračuje po celou dobu bez přerušení.

**Nahrávání skladby (aktuální skladba):** Při přehrávání stanice, která vysílá metadata ICY, rychle stiskněte `Ctrl+Win+E` **dvakrát** po sobě. Nahrávání začne chvíli po druhém stisknutí — freeAudio krátce počká pro případ, že stisknete potřetí — a pojmenuje se podle názvu aktuální skladby. Když stanice oznámí další skladbu, nahrávání se v tom místě zastaví a NVDA oznámí název uloženého souboru. Chcete-li nahrávání ukončit dříve, stiskněte `Ctrl+Win+E` znovu dvakrát. Pokud aktuální stanice metadata ICY nevysílá, nahrávání skladby není k dispozici a NVDA vás na to upozorní.

**Nahrávání každé skladby:** Rychle stiskněte `Ctrl+Win+E` **třikrát** po sobě, abyste nahrávali každou skladbu, kterou stanice hraje, dokud nahrávání nezastavíte. freeAudio drží jedno připojení otevřené a při každé změně skladby začne nový soubor, takže mezi skladbami se nic neztratí. Každá skladba se uloží jako samostatný soubor pojmenovaný podle názvu skladby a času, kdy začala. Když nahrávání začne, NVDA oznámí, že se nahrává každá skladba, a řekne aktuální název. Zastavíte jej dvojitým stisknutím `Ctrl+Win+E`; NVDA oznámí, kolik skladeb bylo uloženo.

Několik podrobností o nahrávání každé skladby:

- První skladba (nahraná od okamžiku, kdy jste stiskli klávesy) a poslední skladba (useknutá při zastavení) jsou neúplné, proto jejich názvy souborů obsahují **(partial)** — například `Artist - Title (partial) - 2026-10-09 10-15.mp3`.
- Úseky kratší než 15 sekund — znělky, reklamní předěly nebo název, který přeskakuje mezi dvěma hodnotami — se zahodí a neukládají.
- Vyžaduje, aby stanice posílala názvy skladeb uvnitř samotného zvukového streamu (metadata ICY). Stanice HLS (`.m3u8`) a servery, které názvy tímto způsobem neposílají, nelze rozdělit na skladby; NVDA vám to oznámí a nic se nenahraje.
- Během nahrávání `Ctrl+Win+I` oznamuje skladbu, která se právě nahrává, nikoli tu, kterou nahrávání začalo.

**Naplánované nahrávání:** V prohlížeči otevřete kartu Nahrávání. Vyberte stanici z oblíbených, zadejte čas začátku ve formátu HH:MM a dobu trvání v minutách, vyberte jeden nebo více aktivních dnů a nastavte režim opakování a nahrávání:

Pole **Filtr** nad seznamem stanic vám umožní v reálném čase zúžit seznam oblíbených, takže rychle najdete stanici, kterou chcete naplánovat.

**Aktivní dny:** Zaškrtněte jeden nebo více dní v týdnu. V jednorázovém režimu se pro každý vybraný den vytvoří samostatná položka plánování; každá položka se nastaví na nejbližší příští výskyt daného dne. V opakujícím se režimu se nahrávání opakuje pouze ve vybraných dnech. Pokud nejsou vybrány žádné dny, nahrávání není omezeno na konkrétní dny.

**Režim opakování:**

- **Nahrát jednou** — vytvoří jednorázové nahrávání pro každý vybraný den. Každá položka se nastaví na nejbližší příští výskyt daného dne; pokud dnešní čas již uplynul, položka se automaticky přesune na příští týden.
- **Opakovat každý týden** — opakuje se každý týden ve vybraných aktivních dnech, dokud není odstraněno ze seznamu plánování.

**Uložit nahrávku do:** Pro každé naplánované nahrávání si můžete vybrat uložení do výchozí složky nahrávek nebo do vlastní složky. Pomocí tlačítka **Procházet...** vyberte složku interaktivně. Pokud se zvolená složka stane nedostupnou, nahrávka se uloží do výchozí složky a budete o tom informováni.

**Režim nahrávání:**

- **Nahrávat při poslechu** — přehrává a nahrává současně prostřednictvím backendu BASS.
- **Pouze nahrávání** — nahrává tiše na pozadí bez jakéhokoli zvukového výstupu; nahrávací engine se připojuje přímo ke streamu.

Po přidání plánu se zobrazí v seznamu níže. Pomocí tlačítka **Odebrat vybrané** smažete plán, nebo **Upravit vybrané** upravíte jeho čas, trvání, opakování, aktivní dny, režim nahrávání nebo výstupní složku.

NVDA oznámí, kdy nahrávání začne a kdy skončí. Pokud je NVDA restartována v průběhu plánovaného nahrávání, nahrávání se při spuštění automaticky obnoví.

**Jak se nahrávání připojují:** Okamžité nahrávání, nahrávání skladby a nahrávání každé skladby otevírají vlastní připojení ke stanici místo kopírování toho, co posloucháte, takže okamžité nahrávání nebo nahrávání každé skladby pokračuje, i když přehrávání pozastavíte nebo přepnete na jinou stanici — pokračuje se stanicí, na které začalo. Zastavení přehrávání pomocí `Ctrl+Win+S` během nahrávání se nejprve zeptá na potvrzení, protože tím se ukončí i nahrávání. Daní za samostatné připojení je, že stanice, která každému novému připojení pustí krátkou reklamu, může tuto reklamu umístit na začátek souboru.

**Zachování vyrovnávací paměti časového posunu:** kromě výše popsaných režimů nahrávání umí freeAudio uložit vyrovnávací paměť časového posunu stanice jako běžnou nahrávku, když přepnete na jinou stanici nebo zastavíte přehrávání. Ve výchozím stavu je to vypnuto — viz [Ukládání vyrovnávací paměti při přepnutí stanice nebo zastavení](#ukládání-vyrovnávací-paměti-při-přepnutí-stanice-nebo-zastavení).

## Časový posun (přetočení živého rádia)

Časový posun umožňuje přetočit aktuálně poslouchanou stanici jako DVR nebo kazetový přehrávač — zastavte okamžik, vraťte se o několik minut zpět a dožeňte živé vysílání, kdy chcete. Přehrávání se přitom nemusí zastavit: přetočení zpět i dopředu probíhá okamžitě na stejném zvukovém streamu.

Tato funkce je **ve výchozím nastavení vypnutá**. Zapněte ji v NVDA Menu → Předvolby → Nastavení → freeAudio → **Zapnout vyrovnávací paměť časového posunu (přetočení živého rádia)**, nebo ji kdykoli okamžitě přepněte pomocí `Ctrl+Win+T`.

> **Poznámka:** freeAudio neustále udržuje malý záznam právě přehrávané stanice na pozadí — nejen když je toto nastavení zapnuté — protože [Rozpoznávání hudby](#rozpoznávání-hudby) se na něj spoléhá při vyhýbání se reklamám popsaném v této části. Když je toto nastavení **vypnuté**, záznam na pozadí se udržuje na zhruba posledních 45 sekundách a `Ctrl+Win+J`/`Ctrl+Win+K` zůstávají nedostupné — mění se jen velikost vyrovnávací paměti, nikoli to, zda běží. Zapnutí nastavení zvětší tentýž záznam na plnou vyrovnávací paměť pro přetáčení popsanou níže.

### Jak to funguje

Po zapnutí freeAudio nepřetržitě zachytává aktuálně přehrávanou stanici do místní průběžné vyrovnávací paměti na pozadí, nezávisle na běžném přehrávání. Vyrovnávací paměť uchovává nejnovější zvuk až do délky nastavené volbou **Trvání vyrovnávací paměti časového posunu**; starší zvuk se s příchodem nového automaticky zahazuje z počátku, takže vyrovnávací paměť vždy představuje „nedávnou minulost“ vzhledem k živému okraji.

- **`Ctrl+Win+J`** — Přetočit o 15 sekund zpět. První stisk přepne z živého přehrávání do přehrávání s časovým posunem, přičemž začíná 15 sekund za živou hranou. Každý další stisk posune o dalších 15 sekund zpět, až do limitu vyrovnávací paměti.
- **`Ctrl+Win+K`** — Přetočit o 15 sekund dopředu v režimu časového posunu. Po dosažení živé hrany se přehrávání automaticky přepne zpět na živý stream a NVDA oznámí „Zpět na živé vysílání".
- **`Ctrl+Win+Alt+J`** / **`Ctrl+Win+Alt+K`** — Stejné přetáčení zpět a vpřed, ale v krocích po 1 sekundě místo 15, pro jemné úpravy. Viz [Jemné přetáčení (1 sekunda)](#jemné-přetáčení-1-sekunda).
- **`Ctrl+Win+T`** — Celou funkci zapne nebo vypne. Vypnutí v režimu časového posunu okamžitě vrátí na živé vysílání a zastaví zachytávání na pozadí pro aktuální stanici.

Zachytávání na pozadí běží celou dobu, kdy je aktivní časový posun, takže živá hrana pokračuje dopředu, i když posloucháte něco z několik minut staré záznamu — přesně jako skutečný DVR.

### Zapnutí a zahřátí vyrovnávací paměti

Vyrovnávací paměť se začne plnit, jakmile stanice začne hrát (pokud je funkce zapnuta), nebo v okamžiku, kdy funkci zapnete za poslechu stanice. Proto je přetočení možné teprve po skutečném zachycení několika sekund zvuku — pokud stisknete `Ctrl+Win+J` ihned po přepnutí stanic, NVDA vás upozorní, že ve vyrovnávací paměti zatím není dostatek zvuku. Stačí chvíli počkat a zkusit znovu.

Přepnutí na jinou stanici vždy restartuje vyrovnávací paměť pro novou stanici; zvuk předchozí stanice je zahozen. Pokud je zapnuto ukládání vyrovnávací paměti, zvuk předchozí stanice se nezahodí, ale zachová se — viz [Ukládání vyrovnávací paměti při přepnutí stanice nebo zastavení](#ukládání-vyrovnávací-paměti-při-přepnutí-stanice-nebo-zastavení).

### Podporované streamy

Časový posun funguje se stejným rozsahem streamů, které freeAudio již podporuje:

- Obyčejné HTTP/HTTPS streamy (MP3, AAC, OGG atd.), včetně serverů ve stylu Shoutcast/Icecast.
- **HLS (`.m3u8`) streamy** — freeAudio přeloží hlavní playlist stanice, sleduje mediální playlist a stahuje segmenty na pozadí, aby udržela vyrovnávací paměť plnou.

V ojedinělém případě, kdy playlist stanice vůbec nelze přečíst (například poškozený nebo nedostupný manifest `.m3u8`), NVDA sdělí, že přetočení pro danou stanici není k dispozici.

### Ukládání vyrovnávací paměti při přepnutí stanice nebo zastavení

Ve výchozím nastavení se vyrovnávací paměť po opuštění stanice smaže. Pokud chcete její obsah zachovat, zapněte v nabídce NVDA → Předvolby → Nastavení → freeAudio volbu **Při přepnutí stanice nebo zastavení uložit vyrovnávací paměť časového posunu do složky nahrávek**. Volba je **ve výchozím stavu vypnutá** a lze ji použít jen tehdy, když je zapnuta samotná vyrovnávací paměť časového posunu (jinak je zaškrtávací políčko zešedlé).

Když je zapnutá:

- Když přepnete na jinou stanici nebo zastavíte přehrávání pomocí `Ctrl+Win+S`, freeAudio uloží vyrovnávací paměť opouštěné stanice, místo aby ji smazalo. Za přepnutí se počítá i přechod z živé stanice na epizodu podcastu, audioknihu nebo skladbu v jukeboxu. Jakmile je soubor na místě, NVDA oznámí „Vyrovnávací paměť časového posunu uložena:“ a název souboru.
- Soubor se uloží do složky nahrávek (ve výchozím stavu `Dokumenty\freeAudio Recordings\` nebo složka nastavená v Nastavení) a pojmenuje se jako okamžitá nahrávka: název stanice a datum a čas uložení. Pokud soubor se stejným názvem už existuje, přidá se číslo, například `(2)`.
- Nastavení **Výstupní formát nahrávky** se uplatní stejně jako u okamžitých nahrávek: původní stream, extrahovaný zvuk nebo MP3. Převod probíhá na pozadí, takže přepnutí stanice se nikdy nezdrží.
- Uloží se jen zvuk, který je ještě ve vyrovnávací paměti — nejvýše tolik, kolik určuje **Trvání vyrovnávací paměti časového posunu**, protože starší zvuk byl již zahozen.
- Vyrovnávací paměť s méně než 10 sekundami zvuku se neukládá, aby rychlé projíždění stanic nezaplnilo složku nahrávek drobnými soubory.

Vyrovnávací paměť se **neukládá**, když přehrávání skončí bez vašeho přičinění — například při trvalé ztrátě spojení se stanicí — ani když se NVDA zavře nebo restartuje. Neukládá se ani při pozastavení a obnovení či při opětovném připojení ke stejné stanici, protože vyrovnávací paměť v těchto případech pokračuje.

### Požadavky a omezení

- **Vyžaduje backend BASS**, který freeAudio vždy používá pro přehrávání (viz [Přehrávání](#přehrávání)).
- Délka vyrovnávací paměti se nastavuje volbou **Trvání vyrovnávací paměti časového posunu** — viz [Nastavení](#nastavení).
- Vyrovnávací paměť je na každou stanici zvlášť: přepnutí stanic, zastavení přehrávání nebo restart NVDA ji vynuluje. Výjimkou je zapnuté ukládání vyrovnávací paměti (viz [Ukládání vyrovnávací paměti při přepnutí stanice nebo zastavení](#ukládání-vyrovnávací-paměti-při-přepnutí-stanice-nebo-zastavení)): pak se vyrovnávací paměť zachová při přepnutí stanice nebo zastavení, ne však při restartu NVDA.
- Přehrávání s časovým posunem používá vlastní dočasný místní soubor vyrovnávací paměti. Ve výchozím stavu nevytváří uloženou nahrávku — zapněte ukládání vyrovnávací paměti (viz [Ukládání vyrovnávací paměti při přepnutí stanice nebo zastavení](#ukládání-vyrovnávací-paměti-při-přepnutí-stanice-nebo-zastavení)), aby se zachovala při přepnutí stanice nebo zastavení, nebo použijte Okamžité nahrávání (`Ctrl+Win+E`) a nahrávejte při poslechu.

## Časovač

Otevřete kartu Časovač v prohlížeči stanice (`Alt+4`). Lze přidat dva typy časovače:

Při výběru stanice pro časovač alarmu vám pole **Filtr** nad seznamem stanic umožní v reálném čase zúžit seznam oblíbených.

**Alarm - spuštění rádia:** Automaticky začne v zadaný čas přehrávat vybranou stanici z oblíbených. Vyberte stanici a zadejte čas ve formátu HH:MM.

**Sleep - zastavení rádia:** Zastaví přehrávání v zadaný čas. Po spuštění časovače se hlasitost postupně snižuje po dobu 60 sekund, než se přehrávání zastaví. Není třeba vybírat žádnou stanici, stačí zadat čas.

Platí pro oba typy, pokud zadaný čas již uplynul, je akce naplánována na následující den. Pokud již existuje časovač ve stejnou dobu (bez ohledu na typ), přidání nového časovače je zablokováno; uživatel je informován o konfliktu a vyzván k odebrání stávající položky. Na kartě jsou uvedeny čekající časovače; vyberte jeden z nich a stisknutím tlačítka Odebrat vybraný časovač jej zrušte.

**Opakované časovače:** V části **Opakování** zvolte **Opakovat každý týden** místo výchozí jednorázové možnosti, aby se časovač spouštěl každý týden, nikoli jednou. Seznam zaškrtávacích políček **Aktivní dny** vám pak umožní vybrat, ve které dny v týdnu se opakuje; pokud necháte všechny dny nezaškrtnuté, opakuje se každý den. Opakovaný časovač se spouští podle plánu, dokud jej neodstraníte ze seznamu čekajících časovačů — nejde o jednorázovou položku, která po spuštění zmizí.

## Podcasty

freeAudio obsahuje plnohodnotný přehrávač podcastů. Můžete se přihlásit k odběru libovolného RSS nebo Atom kanálu podcastu, procházet epizody, přehrávat je, stahovat je a pokračovat v přehrávání tam, kde jste skončili — to vše plně přístupně.

### Přístup na kartu Podcasty

Otevřete Průzkumníka stanic pomocí `Ctrl+Win+R` a přepněte na kartu **Podcasty** pomocí `Ctrl+Tab` nebo `Alt+6`. Karta je rozdělena do tří hlavních oblastí:

1. **Hledat a přidat** — horní část pro objevování nových podcastů, včetně seznamu náhledu, který zobrazuje epizody právě vybraného výsledku hledání.
2. **Odběry** — seznam kanálů, které odebíráte.
3. **Epizody** — seznam epizod vybraného kanálu s ovládacími prvky přehrávání. Seznam **Záložky** přímo pod ním zobrazuje záložky vybrané epizody — viz [Záložky](#záložky).

### Přidání kanálu podcastu

Kanál podcastu můžete přidat dvěma způsoby:

**Podle adresy URL:**

- **Hledat** vložte úplnou adresu URL kanálu RSS nebo Atom (např. `https://example.com/feed.xml`).
- Stiskněte Enter.
- freeAudio kanál načte, ověří a přidá jej do vašich odběrů. Pokud je kanál platný, uslyšíte potvrzení s názvem kanálu. Pokud se to nezdaří, chybová zpráva vysvětlí důvod.

**Vyhledáváním:**

- Do pole **Hledat** zadejte klíčové slovo (název podcastu, téma nebo jméno moderátora) a stiskněte Enter.
- freeAudio prohledá adresář podcastů iTunes a zobrazí odpovídající podcasty v seznamu **Výsledky hledání**.
- Výběrem výsledku se daný kanál na pozadí načte a jeho epizody se zobrazí v seznamu **Epizody vybraného výsledku** hned pod ním, takže si můžete prohlédnout, co pořad skutečně obsahuje, než se rozhodnete pro odběr — viz níže část Náhled epizod před přihlášením k odběru.
- Jakmile jste s tím, co vidíte, spokojeni, vyberte výsledek a buď stiskněte `Enter`, nebo otevřete jeho kontextovou nabídku (klávesa Nabídka / `Shift+F10`, případně kliknutí pravým tlačítkem) a zvolte **Přihlásit k odběru**, čímž jej přidáte do svých odběrů. Kanál se přidá okamžitě a zobrazí se v seznamu odběrů. Neexistuje samostatné tlačítko „Přidat vybrané z hledání" — jediným způsobem přihlášení k odběru z výsledků hledání je `Enter` nebo kontextová nabídka, což udržuje rozhraní jednoduché a přístupné.

> **Tip:** Do pole hledání můžete zadat i přímo adresu URL kanálu — pokud vypadá jako platná adresa URL, doplněk se ji pokusí přidat jako kanál bez hledání.

**Kontextová nabídka pro výsledky hledání:** Klepnutím pravým tlačítkem na výsledek hledání, případně jeho vybráním a stiskem klávesy Nabídka / `Shift+F10`, otevřete nabídku s jedinou akcí **Přihlásit k odběru**, totožnou se stisknutím `Enter` na daném výsledku.

### Náhled epizod před přihlášením k odběru

Před přihlášením k odběru si můžete poslechnout epizody podcastu přímo z výsledků hledání. Kdykoli vyberete podcast v seznamu **Výsledky hledání**, freeAudio daný kanál načte a jeho epizody — název a datum vydání — zobrazí v seznamu **Epizody vybraného výsledku** níže.

- Vyberte epizodu v tomto náhledovém seznamu a stiskněte `Enter`, nebo otevřete její kontextovou nabídku (klávesa Nabídka / `Shift+F10`, případně kliknutí pravým tlačítkem) a zvolte **Náhled**, čímž ji začnete přehrávat pomocí běžného přehrávače. Všechny obvyklé ovládací prvky přehrávání (pozastavení, hlasitost, časový posun atd.) na ní fungují stejně jako na jakékoli jiné stanici nebo epizodě.
- Když hraje epizoda ze seznamu náhledu, `←` / `→` přetáčejí a `Shift+←` / `Shift+→` transponují i tam, stejně jako v seznamu odebíraných epizod.
- Během náhledu epizody se ve stejné kontextové nabídce místo **Náhled** zobrazí **Zastavit náhled** — zvolte jej, nebo znovu stiskněte `Enter` na dané epizodě, čímž náhled zastavíte.
- Náhled vás k ničemu nepřihlašuje; slouží čistě k poslechu před rozhodnutím. Samotný seznam náhledu je dočasný — nahradí se, jakmile vyberete jiný výsledek hledání, a neukládá se nikam trvale tak jako vaše skutečné odběry.

### Správa odběrů

Jakmile přidáte několik kanálů, zobrazí se v seznamu **Odběry**. Každá položka zobrazuje název kanálu a počet dostupných epizod.

- **Vyberte kanál**, chcete-li zobrazit jeho epizody ve spodním seznamu. Textové pole pouze pro čtení **Podrobnosti o kanálu** pod seznamem odběrů zobrazuje název kanálu, autora, popis, počet epizod a adresu URL.
- **Obnovte kanál** — vyberte jej a stiskněte tlačítko **Obnovit kanál** (dostupné také přes kontextovou nabídku, viz níže), abyste načetli nejnovější epizody. Všechny kanály se také automaticky obnovují na pozadí při otevření karty Podcasty, takže obvykle vidíte nejnovější epizody bez ručního zásahu.
- **Odeberte kanál** — vyberte jej a stiskněte `Delete`, nebo jej odeberte ze svých odběrů pomocí kontextové nabídky. Před odebráním budete požádáni o potvrzení.

**Kontextová nabídka pro kanály:** Klepnutím pravým tlačítkem na kanál, případně jeho vybráním a stiskem klávesy Nabídka / `Shift+F10`, otevřete nabídku s těmito položkami:

- **Obnovit kanál** — nyní načte nové epizody.
- **Uložit zvukový profil pro tento podcast** / **Vymazat zvukový profil** — viz [Zvukový profil podcastu](#zvukový-profil-podcastu) níže.
- **Odebrat kanál** — smaže odběr.
- **Kopírovat adresu URL kanálu** — zkopíruje adresu URL kanálu do schránky.

### Procházení a přehrávání epizod

Vyberte kanál v seznamu odběrů; jeho epizody se zobrazí v seznamu **Epizody** níže. Každá epizoda zobrazuje:

- Své číslo epizody (1 = nejstarší epizoda v kanálu, číslováno vzestupně k nejnovější).
- Datum vydání (je-li k dispozici).
- Svůj název.
- Předponu **„Přehráno"**, pokud byla epizoda přehrána celá.
- Příponu s délkou: buď celkovou délku (pokud ještě nebyla přehrána), nebo uplynulý/celkový průběh (pokud byla přehrána částečně).

**Přehrávání:**

- Vyberte epizodu a stiskněte `Enter` nebo `Mezerník` pro zahájení přehrávání. Pokud byla epizoda dříve přehrána částečně, pokračuje tam, kde jste skončili.
- Řádek se během přehrávání epizody *neaktualizuje* — to je záměrné, aby NVDA opakovaně neohlašoval řádek, zatímco na něm setrváváte. Jeho příznak „Přehráno" a délka se aktualizují okamžitě ve chvíli, kdy epizodu pozastavíte nebo skončí přehrávání, takže zobrazení je vždy přesné právě ve chvíli, kdy na tom záleží; jen se neaktualizuje vteřinu po vteřině během přehrávání.
- Použijte `F3` / `F4` na kartě Podcasty pro přechod na předchozí / další epizodu a její okamžité přehrání. Můžete také použít `←` / `→`, když je zaměřen seznam epizod, nebo `Ctrl+←` / `Ctrl+→` kdekoli na kartě Podcasty — obojí funguje stejně.
- Použijte `Shift+F3` / `Shift+F4` pro přechod mezi kanály bez přehrávání epizod.
- Stiskněte `Mezerník` během přehrávání epizody pro pozastavení nebo obnovení přehrávání.

**Pokračování v přehrávání:** freeAudio automaticky ukládá vaši pozici v každé epizodě podcastu — okamžitě při pozastavení nebo dokončení epizody a dále každých 15 sekund na pozadí, dokud posloucháte, takže pád nebo neočekávané restartování nezpůsobí velkou ztrátu postupu. Pokud přehrávání zastavíte nebo pozastavíte a vrátíte se později, epizoda pokračuje od uložené pozice. Pokud epizodu přehrajete až do samého konce (v posledních 3 sekundách), označí se jako **„Přehráno"** a nebude pokračovat — příště začne od začátku a v seznamu se zobrazí předpona „Přehráno".

**Kontextová nabídka pro epizody:** Klepnutím pravým tlačítkem na epizodu, případně jejím vybráním a stiskem klávesy Nabídka / `Shift+F10`, otevřete nabídku s těmito položkami:

- **Přehrát epizodu** — zahájí přehrávání.
- **Stáhnout epizodu** — stáhne soubor epizody do vaší složky nahrávek.
- **Uložit zvukový profil pro tento podcast** / **Vymazat zvukový profil** — stejné příkazy jako ve vlastní kontextové nabídce kanálu, dostupné i zde pro pohodlí, abyste se nemuseli vracet do seznamu odběrů. Vždy ukládají jeden profil pro celý podcast, ne samostatný profil pro tuto epizodu — viz [Zvukový profil podcastu](#zvukový-profil-podcastu) níže.
- **Kopírovat adresu URL epizody** — zkopíruje přímou adresu URL zvuku do schránky.

### Stahování epizod

Vyberte epizodu a klikněte na tlačítko **Stáhnout epizodu** (nebo použijte kontextovou nabídku). Epizoda se stáhne do vaší složky nahrávek (`Dokumenty\freeAudio Recordings\` ve výchozím nastavení). Název souboru vychází z názvu epizody a zjištěné přípony souboru (`.mp3`, `.m4a`, `.ogg` atd.). NVDA oznámí zahájení a dokončení stahování. Pokud soubor již existuje, budete informováni a stahování se přeskočí.

### Filtrování epizod

Nad seznamem epizod je pole **Filtr**. Během psaní se seznam epizod okamžitě filtruje tak, aby zobrazoval epizody, jejichž název obsahuje zadaný text, nebo jejichž číslo epizody se s ním přesně shoduje — takže zadání `47` vás okamžitě přesune na epizodu 47, i když se „47" v jejím názvu nikde neobjevuje. NVDA po každé změně oznámí počet odpovídajících epizod. Stisknutím šipky dolů v poli filtru přesunete fokus přímo do filtrovaného seznamu.

### Podrobnosti o přehrávání podcastů

Epizody podcastů se přehrávají pomocí **backendu BASS** (stejný engine, který se používá pro rozhlasové streamy a od této verze jediný backend, který freeAudio používá). Protože se epizody stahují postupně a lze v nich posouvat, můžete při přehrávání podcastu použít klávesové zkratky časového posunu vzad/vpřed (`Ctrl+Win+J`/`Ctrl+Win+K`) k posouvání v rámci epizody. Pozice se automaticky ukládá, takže můžete později pokračovat.

**Odstupňované posouvání:** Na rozdíl od pevného 15sekundového přetočení u živého rádia se posouvání v rámci podcastu, audioknihy nebo skladby jukeboxu odstupňovává podle způsobu stisku klávesy, takže můžete provést malou opravu nebo skočit o velký kus bez opakovaného stiskávání:

- **Podržení klávesy** (automatické opakování) posouvá o **5 sekund** za opakování — stejné malé množství, jaké tato zkratka vždy používala u souborů.
- **Jedno záměrné stisknutí** posune o **12 sekund**.
- **Dvě stisknutí** za sebou v rychlém sledu posunou o **1 minutu**.
- **Tři a více stisknutí** posune o **5 minut**; další stisknutí ve stejné sérii už dál neeskalují.

Záměrné stisknutí se krátce podrží, než se posun skutečně provede, pro případ, že přijde další stisknutí - k posunu dojde pouze jednou za sérii stisknutí, o velikosti odpovídající celkovému počtu stisknutí, nikoli součtu jednotlivých hodnot. Po posunu NVDA oznámí výslednou uplynulou/zbývající pozici v epizodě, nikoli jen „X sekund vpřed/vzad".

### Jemné přetáčení (1 sekunda)

Pro drobné korekce — například když chcete znovu přehrát slovo, které vám právě uniklo — má freeAudio zvláštní dvojici příkazů, které se vždy posunou přesně o **1 sekundu**, bez ohledu na to, jak je stisknete:

- **`Ctrl+Win+Alt+J`** — 1 sekunda zpět, odkudkoli ve Windows.
- **`Ctrl+Win+Alt+K`** — 1 sekunda vpřed, odkudkoli ve Windows.
- **`Alt+←`** / **`Alt+→`** — tytéž dva příkazy uvnitř Prohlížeče stanic, na libovolné kartě.

U epizody podcastu, části audioknihy nebo skladby v jukeboxu fungují přesně jako běžné příkazy pro přetáčení, jen s krokem 1 sekundu: NVDA oznámí výslednou uplynulou/zbývající pozici a u audioknihy nebo složky jukeboxu se hranice částí a skladeb chovají tak, jak je popsáno u `Ctrl+Win+J` / `Ctrl+Win+K` (přetočení vpřed za konec přejde na další část nebo skladbu; přetočení zpět před začátek se nejprve zastaví na 0:00 a teprve druhé přetočení zpět do 10 sekund se vrátí na předchozí část nebo skladbu).

U živé rádiové stanice se posunou o 1 sekundu ve vyrovnávací paměti časového posunu. Stejně jako u `Ctrl+Win+J` musí být vyrovnávací paměť zapnutá v nastavení a první přetočení zpět přepne z živého přehrávání do přehrávání s časovým posunem. Přetočení vpřed, které skončí zhruba do 2 sekund od živé hrany, se vrátí na živé vysílání a oznámí „Zpět na živé vysílání“.

**Rychlost přehrávání:** Rychlost přehrávání epizod podcastů, audioknih a skladeb jukeboxu můžete upravit pomocí `Ctrl+Win+Shift+K` (rychleji) a `Ctrl+Win+Shift+J` (pomaleji). Rychlost se mění v krocích po 0,1× v rozsahu od 0,5× do 2,0×, se zachováním výšky tónu.

**Transpozice (posun výšky tónu):** Nezávisle na rychlosti přehrávání můžete posunout výšku tónu epizody podcastu, audioknihy nebo skladby jukeboxu nahoru nebo dolů pomocí `Shift+Win+K` / `Shift+Win+J` — viz [Transpozice (posun výšky tónu)](#transpozice-posun-výšky-tónu).

**Zvukový efekt při pokračování:** Kdykoli epizoda pokračuje z uložené pozice, freeAudio krátce přehraje na samostatném kanálu jemný zvukový efekt připomínající zavádění kazety, zatímco se posouvá zpět na vaše uložené místo, místo aby nechalo mezitím slyšitelně hrát vlastní zvuk epizody od 0:00. To je nezávislé na nastavení **Přechod při přepnutí stanice** - to nastavení ovlivňuje pouze přepínání mezi živými rozhlasovými stanicemi, nikoli pokračování podcastů nebo audioknih.

### Přechod na zadaný čas

Chcete-li skočit přímo na známou pozici místo posouvání po krocích, stiskněte **`Ctrl+Win+G`**, když je načtena epizoda podcastu, část audioknihy nebo skladba v jukeboxu. Otevře se malé okno **Přejít na čas** s předvyplněnou a označenou aktuální pozicí — stačí ji přepsat.

- Zadejte čas jako hodiny:minuty:sekundy, minuty:sekundy nebo jen sekundy — například `1:02:03`, `23:45` nebo `90`. První číslo může být větší než 59, takže `90:00` znamená devadesát minut, což se hodí u dlouhých audioknih.
- Je-li délka souboru známa, zobrazí se v okně. Pokud zadanému času nelze porozumět nebo leží na konci souboru či za ním, okno vysvětlí důvod a zůstane otevřené s vaším textem v poli, abyste ho mohli opravit.
- Klávesou `Enter` přejdete, klávesou `Escape` okno zavřete bez posunu. NVDA poté oznámí uplynulý a zbývající čas, stejně jako po jakémkoli jiném přetočení.
- Tlačítko **Přejít na začátek** (`Alt+P`) skočí rovnou na začátek aktuálního souboru, bez zadávání času.
- Přehrávání při otevřeném okně pokračuje. Skok míří přesně na zadaný čas, ať se přehrávání mezitím posunulo kamkoli.
- Na rozdíl od kláves pro přetáčení `Ctrl+Win+G` nikdy nepřejde na předchozí nebo další část audioknihy či skladbu v jukeboxu — vždy zůstane v aktuálním souboru. Nová pozice se pro obnovení přehrávání zapamatuje jako po každém přetočení.
- U živého rádia nebo když nic nehraje, NVDA oznámí, že přechod na čas je dostupný jen pro podcasty, audioknihy a soubory v jukeboxu.

### Zvukový profil podcastu

Klepněte pravým tlačítkem na podcast v seznamu Odběry, nebo klepněte pravým tlačítkem na kteroukoli z jeho epizod, a zvolte **Uložit zvukový profil pro tento podcast**, čímž uložíte aktuální hlasitost, efekty, zisk ekvalizéru a/nebo rychlost přehrávání jako profil svázaný s tímto podcastem. Kdykoli se přehraje jakákoli epizoda tohoto podcastu, uložená nastavení se automaticky použijí a přepíší globální výchozí hodnoty. Protože je příkaz dostupný jak z kontextové nabídky kanálu, tak z kontextové nabídky epizody, můžete se k němu dostat, aniž byste se museli vracet do seznamu odběrů - v obou případech se vždy ukládá jeden profil pro celý podcast, ne samostatný profil pro každou epizodu.

Dialogové okno s 15 možnostmi vám umožní vybrat přesně, co chcete uložit:

- **Pouze hlasitost**
- **Pouze efekty**
- **Hlasitost a efekty**
- **Hlasitost a rychlost přehrávání**
- **Efekty a rychlost přehrávání**
- **Pouze rychlost přehrávání**
- **Hlasitost, efekty a rychlost přehrávání**
- **Pouze transpozice**
- **Hlasitost a transpozice**
- **Efekty a transpozice**
- **Rychlost přehrávání a transpozice**
- **Hlasitost, efekty a transpozice**
- **Hlasitost, rychlost přehrávání a transpozice**
- **Efekty, rychlost přehrávání a transpozice**
- **Hlasitost, efekty, rychlost přehrávání a transpozice**

Do profilu se zapíší pouze vybrané položky; cokoli, co vynecháte, si ponechá to, co v něm již bylo uloženo. Například výběrem možnosti **Pouze rychlost přehrávání** u podcastu, který již má uložený profil hlasitosti/efektů, aktualizujete pouze rychlost a zbytek zůstane nedotčen.

**Vymazat zvukový profil** odstraní uložený profil z podcastu, z kterékoli z obou nabídek. Je aktivní pouze tehdy, když má podcast aktuálně uložený profil.

### Ukládání dat podcastů

Vaše odběry se ukládají do souboru `freeAudio_podcasts.json` ve složce uživatelské konfigurace NVDA. Pozice epizod se ukládají samostatně do souboru `podcast_positions.json` na stejném místě. Oba soubory jsou ve formátu prostého JSON a lze je zálohovat nebo přenést do jiného počítače.

## Audioknihy (GETEM, LibriVox, Project Gutenberg a Internet Archive)

freeAudio obsahuje přehrávač audioknih, který vyhledává, přehrává a stahuje knihy ze čtyř zdrojů:

- **[GETEM](https://getem.boun.edu.tr/)** - digitální knihovna provozovaná Centrem pro zrakově postižené Univerzity Boğaziçi. Ke streamování nebo stažení zvuku knihy vyžaduje bezplatné členství (procházení nikoli) - viz [Přihlášení](#přihlášení) níže.
- **[LibriVox](https://librivox.org/)** - projekt audioknih z veřejné domény čtených dobrovolníky. Není potřeba žádný účet ani přihlášení; celý jeho katalog, včetně samotných zvukových souborů, je veřejnou doménou a volně dostupný.
- **Kolekce otevřených audioknih Project Gutenberg** - audioknihy z veřejné domény namluvené lidmi i počítačem, hostované na [archive.org](https://archive.org/), doplněk textové knihovny Project Gutenberg. Stejně jako LibriVox nevyžaduje žádný účet ani přihlášení.
- **Internet Archive** — audioknihy nahrané na [archive.org](https://archive.org/) a označené „audiobook“ nebo „podcast“, které ještě nepokrývá LibriVox ani Project Gutenberg. Přináší to audioknihy v dalších jazycích, včetně tureckých. Není potřeba účet ani přihlášení. Jde o nahrávky jednotlivých lidí, takže úplnost částí a údajů knihy se může položku od položky lišit.

Výsledky ze všech čtyř zdrojů se zobrazují společně v jednom sloučeném seznamu **Výsledky hledání** a jednom sloučeném seznamu **Knihovna** - není zde žádná samostatná karta ani rozevírací nabídka pro přepínání mezi nimi. Zdroj každé knihy (GETEM, LibriVox, Project Gutenberg nebo Internet Archive) je zobrazen jako popisek vedle jejího názvu a v jejích podrobnostech, takže vždy poznáte, na kterou se díváte. Knihy z kteréhokoli zdroje můžete vyhledávat, prohlížet náhled, přidávat, přehrávat a stahovat úplně stejným způsobem; přehrávat vícedílná díla s automatickým pokračováním napříč díly; a stahovat knihy pro poslech offline - to vše plně přístupně.

Kterýkoli ze zdrojů lze vypnout jednotlivě v **NVDA Menu → Předvolby → Nastavení → freeAudio** pomocí seznamu zaškrtávacích políček **Zdroje audioknih**, pokud chcete prohledávat pouze některé z nich. Všechny čtyři jsou ve výchozím nastavení zapnuté.

> **Poznámka:** Poslech knihy z GETEM vyžaduje bezplatné členství v GETEM. Procházení katalogu GETEM účet nevyžaduje, ale přeložení a přehrání zvuku knihy z GETEM ano - viz [Přihlášení](#přihlášení) níže. Knihy z LibriVox, Project Gutenberg a Internet Archive nikdy nevyžadují účet.

### Přístup na kartu Audioknihy

Otevřete Průzkumníka stanic pomocí `Ctrl+Win+R` a přepněte na kartu **Audioknihy** pomocí `Ctrl+Tab` nebo `Alt+7`. Karta má tři hlavní oblasti:

1. **Hledat** - textové pole pro prohledání všech zapnutých katalogů najednou, se seznamem výsledků, který se zobrazí po spuštění hledání.
2. **Knihovna** - seznam knih, které jste přidali z kteréhokoli zdroje, kde je přehráváte, stahujete a spravujete. Seznam **Záložky** přímo pod ním zobrazuje záložky vybrané knihy — viz [Záložky](#záložky).
3. **Podrobnosti** - pole pouze pro čtení zobrazující zdroj, název, autora, vypravěče, vydavatele, formát, počet dílů, popis a adresu URL katalogu vybrané knihy, v kterémkoli ze seznamů.

### Přihlášení

GETEM vyžaduje registrované členství pro streamování nebo stahování skutečného zvuku knihy, ačkoli samotný katalog lze volně prohledávat. Zadejte své uživatelské jméno a heslo GETEM jednou v **NVDA Menu → Předvolby → Nastavení → freeAudio**; uloží se zašifrovaně na disk (prostřednictvím Windows Data Protection API, svázané s vaším uživatelským účtem Windows) a poté se automaticky znovu použijí. Pokud se pokusíte přehrát nebo stáhnout knihu z GETEM před zadáním přihlašovacích údajů, freeAudio vás vyzve, abyste je nejprve přidali v Nastavení.

LibriVox, Project Gutenberg a Internet Archive nevyžadují žádný krok přihlášení - jejich výsledky a zvuk lze okamžitě vyhledávat, poslechnout jako náhled, přehrávat a stahovat, bez zadávání jakýchkoli přihlašovacích údajů.

### Vyhledávání audioknih

Zadejte hledaný výraz do pole hledání a stiskněte `Enter`. freeAudio prohledá zdroje zapnuté v Nastavení a sloučí výsledky do jednoho seznamu:

- **GETEM** se prohledává podle názvu, autora, vypravěče, tématu a vydavatele najednou, protože vlastní vyhledávací formulář GETEM podporuje zúžení podle všech těchto polí dohromady, nikoli jediné hledání napříč jedním z nich. Zobrazují se pouze díla skutečně dostupná ve zvukové podobě (lidské nebo počítačové čtení, audiopopis, rozhlasová hra, mluvené knihy DAISY atd.); braillské, velkotiskové a jiné nezvukové formáty se automaticky vyfiltrují.
- **LibriVox** se prohledává podle názvu nebo autora/čtenáře ve svém katalogu veřejné domény.
- **Project Gutenberg** se prohledává podle názvu nebo autora v kolekci otevřených audioknih na archive.org.
- **Internet Archive** se vyhledává podle názvu nebo autora mezi zvukovými položkami označenými „audiobook“ nebo „podcast“ na archive.org. Tituly z LibriVox a Project Gutenberg jsou z těchto výsledků vynechány, takže se žádná kniha neobjeví dvakrát.

Vyhledávání v LibriVox, Project Gutenberg a Internet Archive nejprve zkusí přesně zadaná slova. Teprve když nic nenajde, přejde na tolerantnější shodu: název jako „Moonstone, The“ se zkouší i jako „The Moonstone“, autor zapsaný jako „Doyle, Arthur Conan“ i jako „Arthur Conan Doyle“, tituly a interpunkce se ignorují a nakonec se každé slovo hledá zvlášť v názvu a u autora.

Vložení adresy URL stránky katalogu/podrobností knihy přímo do pole hledání (stránka katalogu GETEM nebo stránka „details“ archive.org pro knihu z LibriVox, Project Gutenberg nebo Internet Archive) vyřeší tuto jednu knihu přímo namísto spuštění vyhledávání podle klíčových slov. Pokud stránka archive.org není audiokniha, freeAudio to oznámí.

NVDA oznámí, kolik audioknih bylo celkem nalezeno.

Výběrem výsledku se zobrazí jeho podrobnosti - autor, vypravěč, vydavatel, formát a počet dílů - v poli podrobností níže.

**Náhled:** Vyberte výsledek a stiskněte `Mezerník`, nebo otevřete jeho kontextovou nabídku (klávesa Nabídka / `Shift+F10`, případně kliknutí pravým tlačítkem) a zvolte **Náhled**, čímž ji začnete přehrávat od prvního dílu, aniž byste ji přidali do knihovny. Během náhledu knihy se ve stejné kontextové nabídce místo toho zobrazí **Zastavit náhled** - zvolte jej, nebo znovu stiskněte `Mezerník`, čímž náhled zastavíte. Náhled neukládá vaši pozici poslechu, protože ta se sleduje pouze u knih již ve vaší knihovně.

**Přidání do knihovny:** Vyberte výsledek a stiskněte `Enter`, nebo použijte jeho kontextovou nabídku a zvolte **Přidat do knihovny**. freeAudio vás informuje, pokud tam kniha již je.

### Vaše knihovna

Knihy, které jste přidali, se zobrazují v seznamu **Knihovna**, s názvem, autorem a formátem. Výběrem jedné se zobrazí její podrobnosti níže.

- Stiskněte `Enter` nebo `Mezerník` pro přehrání vybrané knihy. Pokud není nic načteno, `Mezerník` ji spustí; pokud již něco hraje, `Mezerník` to místo toho pozastaví, v souladu se zbytkem přehrávače.
- Použijte `F3` / `F4` na kartě Audioknihy pro přechod na předchozí / další **knihu** ve vaší knihovně a její spuštění. `Ctrl+←` / `Ctrl+→` dělají totéž, když je zaměřen seznam knihovny.
- Použijte `Shift+F3` / `Shift+F4` pro přechod mezi **díly** aktuálně přehrávané knihy - opak karty Podcasty, kde F3/F4 přecházejí mezi epizodami a Shift+F3/F4 mezi kanály. Je to proto, že kniha je jedinou položkou knihovny i tehdy, když má více dílů, takže jemnější navigace „po dílech" je zde umístěna na klávesách se Shift.
- Při zavřeném prohlížeči stanic dělají totéž `Ctrl+Win+F3` / `Ctrl+Win+F4` (předchozí / další kniha) a `Ctrl+Win+Shift+F3` / `Ctrl+Win+Shift+F4` (předchozí / další část) — viz [Přeskakování položek při zavřeném prohlížeči stanic](#přeskakování-položek-při-zavřeném-prohlížeči-stanic).

**Kontextová nabídka pro položky knihovny:** Klepnutím pravým tlačítkem na knihu, případně jejím vybráním a stiskem klávesy Nabídka / `Shift+F10`, otevřete nabídku s těmito položkami:

- **Přehrát médium** - zahájí přehrávání, totéž co `Enter`.
- **Stáhnout knihu** - stáhne všechny díly knihy; viz [Stahování audioknih](#stahování-audioknih) níže.
- **Kopírovat adresu URL** - zkopíruje adresu URL stránky katalogu knihy do schránky (stránku katalogu GETEM u knihy z GETEM, nebo stránku podrobností archive.org u knihy z LibriVox, Project Gutenberg nebo Internet Archive).
- **Uložit zvukový profil pro tuto knihu** / **Vymazat zvukový profil** - viz [Zvukový profil audioknihy](#zvukový-profil-audioknihy) níže.
- **Odebrat z knihovny** - smaže knihu z vaší knihovny.

Můžete také označit několik knih najednou a odstranit je všechny společně — viz [Označení a odstranění více položek](#označení-a-odstranění-více-položek) v části Oblíbené.

### Přehrávání a pokračování

Vícedílné dílo je v přehrávači považováno za jedinou položku, ne za samostatný řádek pro každý díl - stejně jako je epizoda podcastu jedinou položkou bez ohledu na to, jak je doručena. freeAudio si pamatuje, který díl jste naposledy poslouchali, a při příštím přehrání této knihy v něm automaticky pokračuje, dokonce i po restartu NVDA.

Když jeden díl skončí, freeAudio automaticky spustí další díl téže knihy - nemusíte jej vybírat ručně. To se stane, i když je v danou chvíli okno Průzkumníka stanic zavřené; díl „nyní hraje" zobrazený v seznamu Knihovna se automaticky znovu synchronizuje při příštím otevření okna.

Přehrávání probíhá prostřednictvím malého lokálního relé namísto stažení celého dílu předem, takže poslech začne, jakmile dorazí první bajty - stejné chování okamžitého startu jako u podcastů. Všechny obvyklé ovládací prvky přehrávače (pozastavení, hlasitost, časový posun, rychlost přehrávání, transpozice, výstupní zařízení atd.) fungují u audioknihy stejně jako u stanice nebo epizody podcastu.

Stejně jako u podcastů přehraje pokračování knihy z uložené pozice krátký zvukový efekt zavádění kazety, zatímco freeAudio posouvá zpět na vaše uložené místo - viz poznámka **Zvukový efekt při pokračování** v [Podrobnosti o přehrávání podcastů](#podrobnosti-o-přehrávání-podcastů).

### Zvukový profil audioknihy

Klepněte pravým tlačítkem na knihu v seznamu Knihovna a zvolte **Uložit zvukový profil pro tuto knihu**, čímž uložíte aktuální hlasitost, efekty, zisk ekvalizéru a/nebo rychlost přehrávání jako profil svázaný s touto knihou. Kdykoli se kniha (nebo kterýkoli z jejích dílů) přehraje, uložená nastavení se automaticky použijí a přepíší globální výchozí hodnoty. Funguje to úplně stejně jako [Zvukový profil podcastu](#zvukový-profil-podcastu) výše, včetně stejné sady možností uložení (hlasitost, efekty a/nebo rychlost přehrávání, v jakékoli kombinaci) a stejného chování dílčí aktualizace.

**Vymazat zvukový profil** odstraní uložený profil z knihy; je aktivní pouze tehdy, když má kniha aktuálně uložený profil.

### Stahování audioknih

Vyberte knihu ve své knihovně a zvolte **Stáhnout knihu** z její kontextové nabídky, čímž uložíte každý díl do vlastní složky (pojmenované podle knihy) uvnitř vaší složky nahrávek (ve výchozím nastavení `Dokumenty\freeAudio Recordings\`). Soubory jsou očíslovány tak, aby se díly vždy řadily zpět do pořadí poslechu, bez ohledu na to, jak je pojmenovává samotný GETEM. NVDA po dokončení stahování oznámí, kolik dílů bylo uloženo; pokud se některý díl nezdaří, spolu s počtem se oznámí i poslední chyba.

### Přímé klávesové zkratky pro audioknihy

Každá kniha ve vaší knihovně audioknih — ať pochází z GETEM, LibriVox, Project Gutenberg nebo Internet Archive — je zaregistrována jako samostatný skript v dialogovém okně Vstupní gesta NVDA, v kategorii **freeAudio Audio Books**, přesně jako v částech [Přímé klávesové zkratky pro oblíbené stanice](#přímé-klávesové-zkratky-pro-oblíbené-stanice) a [Přímé klávesové zkratky pro položky jukeboxu](#přímé-klávesové-zkratky-pro-položky-jukeboxu). Libovolné knize můžete přiřadit libovolnou klávesovou zkratku a stisknout ji odkudkoli — nemusíte nejprve otevírat okno prohlížeče. Ve výchozím stavu není přiřazena žádná zkratka.

Přiřazení klávesové zkratky:

1. Otevřete nabídku NVDA → Předvolby → Vstupní gesta.
2. Rozbalte kategorii **freeAudio Audio Books**.
3. Vyhledejte knihu podle názvu (každá položka se jmenuje „*název* playback shortcut“), vyberte ji a stiskněte **Přidat**.
4. Stiskněte požadovanou kombinaci kláves a potvrďte.

Zkratka knihu okamžitě spustí a naváže na část, kterou jste naposledy poslouchali; pozice uvnitř části se obnoví stejně jako při přehrání knihy ze seznamu knihovny. Pokud seznam částí knihy ještě nebyl načten, NVDA oznámí „Načítání: *název*“ a přehrávání začne, jakmile bude připraven (kniha z GETEM vyžaduje uložené přihlášení — viz [Přihlášení](#přihlášení)). Když část skončí, další se spustí automaticky — ať je prohlížeč stanic otevřený, nebo zavřený.

Když do knihovny knihu přidáte nebo z ní odeberete, kategorie **freeAudio Audio Books** se okamžitě aktualizuje — dialogové okno Vstupní gesta není třeba znovu otevírat. Pokud je kniha odebrána, její položka zmizí a případná přiřazená zkratka se automaticky odstraní; pokud by se zastaralá zkratka přesto spustila, NVDA oznámí, že audiokniha již v knihovně není.

### Ukládání dat audioknih

Každý zdroj si vede vlastní soubor knihovny, i když se na kartě Audioknihy zobrazují sloučené. Vaše knihovna GETEM (přidané knihy a postup poslechu) se ukládá do `freeAudio_getem_library.json`, vaše knihovna LibriVox se ukládá samostatně do `freeAudio_librivox_library.json` a vaše knihovna Project Gutenberg se ukládá samostatně do `freeAudio_gutenberg_library.json` a vaše knihovna Internet Archive se ukládá samostatně do `freeAudio_archive_audiobooks_library.json` — všechny tři ve složce uživatelské konfigurace NVDA. Vaše zašifrované přihlašovací údaje GETEM se ukládají samostatně do `freeAudio_getem_credentials.bin` na stejném místě a lze je dešifrovat pouze stejným uživatelským účtem Windows, který je uložil. LibriVox, Project Gutenberg a Internet Archive nemají žádný soubor s přihlašovacími údaji, protože ani jeden nevyžaduje účet.

## Místní jukebox

Karta **Jukebox** ve FreeRadiu vám dává dva způsoby přehrávání zvukových souborů, které již máte v počítači: prohledávání všech připojených disků podle názvu souboru, nebo vytvoření trvalé osobní knihovny souborů a složek. Cokoli odtud přehrajete, dostane stejné zacházení jako podcast nebo audiokniha — automatické pokračování, odstupňované přetáčení vpřed/vzad, rychlost přehrávání, transpozice výšky tónu a zvukové profily pro jednotlivé položky fungují úplně stejně.

### Přístup na kartu Jukebox

Otevřete prohlížeč stanic pomocí `Ctrl+Win+R` a přepněte na kartu **Jukebox** pomocí `Ctrl+Tab` nebo `Alt+8`, nebo ji otevřete přímo odkudkoli globální zkratkou `Ctrl+Win+U`. Karta je rozdělena do tří hlavních oblastí:

1. **Hledat na disku** — textové pole, které prohledává všechny místně připojené, připravené disky a hledá zvukové soubory, jejichž název obsahuje zadaný text. Stisknutím `Enter` spustíte hledání.
2. **Výsledky hledání** — seznam, který se zobrazí po spuštění hledání a zobrazuje odpovídající soubory. Do té doby je skrytý, takže karta zůstává přehledná, když není co hledat.
3. **Jukebox a skladby** — trvalý seznam položek, které jste přidali, následovaný seznamem skladeb ve vybrané položce (u položky souboru pouze tento jeden soubor; u položky složky každý zvukový soubor v ní nalezený). Za seznamem skladeb následuje seznam **Záložky**, který zobrazuje záložky vybrané skladby — viz [Záložky](#záložky).

Tlačítka **Přidat soubor…**, **Přidat složku…**, **Odebrat**, **Exportovat jukebox…** a **Importovat jukebox…** se nacházejí ve spodní části karty.

### Hledání souborů na disku

Zadejte libovolnou část názvu souboru do pole **Hledat na disku** a stiskněte `Enter`. freeAudio prochází všechny místně připojené disky — pevné disky, USB disky, paměťové karty — a hledá zvukové soubory (`.mp3`, `.wav`, `.ogg`, `.flac`, `.m4a`, `.m4b`, `.aac`, `.wma`, `.opus` a několik dalších), jejichž název souboru obsahuje hledaný text. Hledání probíhá na pozadí, takže NVDA zůstává responzivní. Síťové disky se ve výchozím nastavení přeskakují, protože prohledávání síťového sdílení může změnit jednosekundové hledání na takové, které trvá minuty, nebo se zasekne, pokud sdílení není dostupné. Chcete-li je zahrnout, zapněte v nastavení volbu **Zahrnout síťové disky při hledání v jukeboxu**.

Vyhledávání na velkém disku může chvíli trvat. Přibližně každých 10 sekund NVDA oznámí, že vyhledávání stále probíhá, a kolik souborů bylo dosud zkontrolováno. Každý výsledek zobrazuje název souboru a za ním složku, ve které se nachází, například `song.mp3 – D:\Music\Album`.

- **Mezerník** na výsledku hledání jej zobrazí jako náhled — spustí přehrávání přes normální přehrávač. Opětovným stisknutím **Mezerníku** na stejném souboru náhled zastavíte.
- **Enter** na výsledku hledání jej přidá do vašeho jukeboxu.
- Kontextová nabídka (klávesa Nabídka / `Shift+F10`, případně kliknutí pravým tlačítkem) nabízí stejné dvě akce: **Náhled** / **Zastavit náhled** a **Přidat do jukeboxu**.
- Spuštění nového hledání zruší jakékoli dosud běžící hledání, takže pomalé hledání na velkém disku nikdy nezdrží nové.

### Budování vašeho jukeboxu

Seznam Jukebox je vaše trvalá osobní knihovna. Lze přidat dva druhy položek:

- **Přidat soubor…** — otevře výběr souborů, který vám umožní přidat jeden nebo více jednotlivých zvukových souborů. Všechny vybrané soubory se přidají najednou.
- **Přidat složku…** — otevře výběr složek, který vám umožní vybrat více složek najednou. Každý zvukový soubor nalezený v každé zvolené složce, včetně jejích podsložek, je považován za jednu ze **skladeb** této složky. Každá složka se přidá jako vlastní samostatná položka v seznamu Jukebox; soubory v ní jsou uvedeny v seznamu Skladby, když je složka vybrána. NVDA po zavření výběru oznámí, kolik složek bylo přidáno.
- **Odebrat** — smaže aktuálně vybranou položku z vašeho jukeboxu. Odebrání položky složky neodstraní žádné soubory z disku; pouze zapomene složku. Můžete také označit několik položek najednou a odstranit je všechny společně — viz [Označení a odstranění více položek](#označení-a-odstranění-více-položek) v části Oblíbené.

Seznam Jukebox se ukládá automaticky, takže přežije restartování NVDA. Obsah složky se skenuje na vyžádání a ukládá do mezipaměti, takže přidání složky je okamžité i u velmi velkých sbírek — úplné skenování proběhne při prvním výběru této složky. Pokud přidáte soubory do složky mimo freeAudio, použijte položku **Znovu prohledat složku** v kontextové nabídce složky, abyste je zachytili.

### Přidávání položek z Průzkumníka Windows

Dva další příkazy, dostupné pouze tehdy, když je v seznamu souborů Průzkumníka Windows (seznam Podrobnosti/ikony — nikoli adresní řádek, strom složek, pás karet nebo vyhledávací pole) zaměřen soubor nebo složka, vám umožní zcela přeskočit dialogy Přidat soubor…/Přidat složku… výše:

- **Přehrát zaměřený soubor ve freeAudio** — přehraje zvýrazněný zvukový soubor přímo, aniž by musel být již ve vašem seznamu Jukebox. Funguje pouze na soubory; při použití na složku vám sdělí, abyste složku přidali do jukeboxu místo toho.
- **Přidat zaměřenou položku do jukeboxu freeAudio** — přidá zvýrazněný soubor nebo složku do vašeho seznamu Jukebox, přesně jako kdybyste použili **Přidat soubor…** nebo **Přidat složku…** výše.

Ani jeden z příkazů nemá ve výchozím stavu přiřazenou klávesu. Přiřaďte ji z nabídky NVDA → Předvolby → Vstupní gesta → freeAudio **při zaměření uvnitř okna Průzkumníka souborů**.

### Přehrávání z jukeboxu

- **Enter** na položce Jukebox ji přehraje přímo: u položky souboru soubor samotný; u položky složky složku po pořadě — od skladby zvýrazněné v seznamu Skladby, nebo pokud žádná zvýrazněna není, od místa, kde byla složka naposledy ukončena (od první skladby, pokud nebyla nikdy přehrána). Když skladba skončí, další skladba ve složce se spustí automaticky.
- **Mezerník** na položce Jukebox pozastaví přehrávání, pokud něco hraje; v opačném případě přehraje zaměřenou položku.
- **Enter** nebo **Mezerník** v seznamu Skladby přehraje zaměřenou skladbu. **Mezerník** nejprve pozastaví, pokud již něco hraje. Takto spuštěná skladba hraje samostatně a po skončení nepřejde na další; pro nepřetržité přehrávání použijte `F3` / `F4` nebo přehrajte samotnou položku složky.
- **F3 / F4** na kartě Jukebox přecházejí mezi skladbami v aktuálně vybrané položce a přehrávají okamžitě. U položky složky se skladba přehraje jako součást složky, takže další skladby po jejím skončení stále startují automaticky.
- **Shift+F3 / Shift+F4** přecházejí mezi položkami v seznamu Jukebox (soubory a složky), což odpovídá tomu, jak tyto klávesy přecházejí mezi kanály na kartě Podcasty.
- **Ctrl+← / Ctrl+→** při zaměření seznamu položek nebo skladeb dělají totéž co F3/F4 v seznamu skladeb — předchozí / další skladba, ve složce s automatickým pokračováním.
- Při zavřeném prohlížeči stanic dělají totéž `Ctrl+Win+F3` / `Ctrl+Win+F4` (předchozí / další skladba) a `Ctrl+Win+Shift+F3` / `Ctrl+Win+Shift+F4` (předchozí / další položka) — viz [Přeskakování položek při zavřeném prohlížeči stanic](#přeskakování-položek-při-zavřeném-prohlížeči-stanic).

### Podrobnosti o přehrávání v jukeboxu

Každá skladba přehraná z jukeboxu dostane plné zacházení místního média:

- **Pokračování:** freeAudio si pamatuje vaši pozici v každé skladbě, ukládá ji při pozastavení a pravidelně během přehrávání, a při dalším přehrání z ní pokračuje — dokonce i po restartu NVDA.
- **Automatická další skladba:** Když skončí skladba přehrávaná jako součást složky, další skladba v této složce se spustí sama, ať je prohlížeč stanic otevřený, nebo zavřený, a dělá to i po přeskočení skladeb pomocí `F3` / `F4` nebo `Ctrl+Win+F3` / `Ctrl+Win+F4`. Když skončí poslední skladba, uložená pozice složky se vymaže a příště začne znovu od první skladby. Ruční stisknutí „další“ na poslední skladbě ji nevymaže.
- **Odstupňované posouvání:** `Ctrl+Win+J` / `Ctrl+Win+K` posouvají v rámci skladby se stejným škálováním stisknutí/podržení jako podcasty a audioknihy — podržení na 5 sekund za opakování, jedno stisknutí na 12 sekund, dvě stisknutí na 1 minutu, tři nebo více stisknutí na 5 minut. `Ctrl+Win+Alt+J` / `Ctrl+Win+Alt+K` přetáčejí přesně o 1 sekundu — viz [Jemné přetáčení (1 sekunda)](#jemné-přetáčení-1-sekunda).
- **Přechod na čas:** `Ctrl+Win+G` se zeptá na čas (hodiny:minuty:sekundy, minuty:sekundy nebo sekundy) a skočí přímo na něj v aktuální skladbě — viz [Přechod na zadaný čas](#přechod-na-zadaný-čas).
- **Rychlost přehrávání:** `Ctrl+Win+Shift+J` / `Ctrl+Win+Shift+K` upravují rychlost v krocích po 0,1× od 0,5× do 2,0×, se zachováním výšky tónu.
- **Transpozice:** `Shift+Win+J` / `Shift+Win+K` mění výšku tónu bez změny rychlosti — viz [Transpozice (posun výšky tónu)](#transpozice-posun-výšky-tónu).


> **Poznámka:** Vyrovnávací paměť časového posunu (používaná pro přetáčení živého rádia) se pro skladby jukeboxu záměrně **nespouští** — jsou to již lokální soubory s možností posouvání, takže zachytávání na pozadí nemá žádný účel a pouze by spotřebovávalo místo na disku. Přetáčení vpřed i vzad stále funguje, protože působí přímo na přehrávaný soubor.

### Přejmenování položek jukeboxu

Zvolte **Přejmenovat…** v kontextové nabídce položky jukeboxu (klávesa Nabídka / `Shift+F10`), chcete-li jí přiřadit vlastní zobrazovaný název. Vlastní název nahradí název souboru nebo složky v seznamu jukeboxu a při exportu položky do M3U se zapíše do řádku `#EXTINF` (viz [Export a import knihovny jukeboxu](#export-a-import-knihovny-jukeboxu) níže). Ponechte pole prázdné, chcete-li vlastní název zrušit a vrátit se k původnímu názvu souboru nebo složky.

### Organizace jukeboxu do skupin

Položky jukeboxu mohou patřit do skupiny, což se v seznamu zobrazuje jako přípona „— Skupina“ za názvem položky, přesně jako v části [Organizace oblíbených do skupin](#organizace-oblíbených-do-skupin):

- Označte jednu nebo více položek pomocí `.` (viz [Označení a odstranění více položek](#označení-a-odstranění-více-položek) výše), poté zvolte **Přiřadit ke skupině…** z kontextové nabídky a zadejte název skupiny. Ponechte pole prázdné, chcete-li označené položky ze skupiny odebrat. Pokud není nic označeno, příkaz se použije na aktuálně vybranou položku.
- Pole Filtr nad seznamem jukeboxu také odpovídá názvům skupin, stejně jako u oblíbených.

### Změna pořadí v jukeboxu

Když je v seznamu jukeboxu vybrána položka, stisknutím klávesy `čárka` přejděte do režimu přesunu — ozve se pípnutí. Pomocí šipek přejděte na cílovou pozici a znovu stiskněte `čárku`. Položka se umístí na zvolenou pozici a nové pořadí se okamžitě uloží. Dalším stisknutím `čárky` na stejné pozici se přesun zruší.

### Export a import knihovny jukeboxu

Karta Jukebox obsahuje ve spodní části karty dvě tlačítka pro zálohu a obnovu vaší knihovny:

**Exportovat jukebox…** — uloží celý seznam jukeboxu do souboru. V dialogu uložení si můžete vybrat ze dvou formátů:

- **JSON** (`.json`) — úplná záloha zachovávající cestu, vlastní název, skupinu a uložený zvukový profil každé položky. Doporučeno pro pozdější obnovu knihovny nebo její přenos na jiný počítač.
- **Playlist M3U** (`.m3u`) — lehčí formát kompatibilní s většinou mediálních přehrávačů, který uvádí cestu každé položky a její vlastní název (pokud existuje) v předcházejícím řádku `#EXTINF`. Skupiny a zvukové profily M3U neobsahuje, takže obnova z M3U tyto podrobnosti ztratí.

**Importovat jukebox…** — načte položky z dříve exportovaného souboru JSON nebo M3U. Po výběru souboru se zobrazí dotaz, jak položky přidat:

- **Ano (sloučit)** — přidá importované položky do stávající knihovny bez odebrání aktuálních položek. Položky, jejichž cesta odpovídá položce již v knihovně, se nepřidávají dvakrát.
- **Ne (nahradit)** — zcela vymaže aktuální seznam jukeboxu a nahradí ho obsahem importovaného souboru.
- **Zrušit** — vrátí se do prohlížeče bez provedení jakýchkoli změn.

### Přímé klávesové zkratky pro položky jukeboxu

Každá položka v seznamu jukeboxu je zaregistrována jako samostatný skript v dialogovém okně Vstupní gesta NVDA, v kategorii **freeAudio Jukebox**, přesně jako v části [Přímé klávesové zkratky pro oblíbené stanice](#přímé-klávesové-zkratky-pro-oblíbené-stanice). Libovolné položce můžete přiřadit klávesovou zkratku a stisknout ji odkudkoli — bez nutnosti nejprve otevírat okno prohlížeče.

Přiřazení klávesové zkratky:

1. Otevřete nabídku NVDA → Předvolby → Vstupní gesta.
2. Rozbalte kategorii **freeAudio Jukebox**.
3. Vyhledejte položku podle názvu, vyberte ji a stiskněte **Přidat**.
4. Stiskněte požadovanou kombinaci kláves a potvrďte.

Po stisknutí zkratky se položka okamžitě přehraje — u souboru samotný soubor, u složky skladba, na které byla složka naposledy ukončena (první skladba, pokud nebyla nikdy přehrána); poté další skladby hrají automaticky, i když je prohlížeč stanic zavřený. Pokud položku později z jukeboxu odeberete, její záznam z kategorie zmizí a případná přiřazená zkratka se automaticky odstraní. Když přidáte novou položku, objeví se v kategorii okamžitě — dialogové okno Vstupní gesta není třeba znovu otevírat.

## Záložky

Záložky umožňují označit místo v **části audioknihy**, **epizodě podcastu** nebo **skladbě v jukeboxu** a později se k němu vrátit. Nejsou dostupné u živých rádiových stanic, které nemají pevné pozice, ke kterým by se dalo vrátit.

### Přidání záložky

- Stiskněte **`Ctrl+Win+F12`** odkudkoli ve Windows, nebo **`F12`**, když je aktivní Prohlížeč stanic, a přidáte záložku na aktuální pozici přehrávání.
- NVDA oznámí název a pozici záložky, například „Záložka přidána: Záložka 2, 12:30“.
- Pokud nic nehraje nebo hraje živá rádiová stanice, freeAudio vám to řekne a záložka se nepřidá.

Výchozí název záložky je její **pořadové číslo** mezi záložkami dané položky, od nejstarší: „Záložka 1“, „Záložka 2“ a tak dále. Protože číslo vychází z pozice v položce, přidáním dřívější záložky se přečíslují pozdější záložky, které mají stále výchozí název. Záložky, které jste přejmenovali, si svůj název ponechají.

### Seznam záložek

Každá z karet Podcasty, Audioknihy a Jukebox má seznam **Záložky** hned vedle položky, ke které patří:

- **Podcasty** — přímo pod seznamem Epizody; zobrazuje záložky vybrané epizody.
- **Audioknihy** — přímo pod seznamem Knihovna; zobrazuje záložky všech částí vybrané knihy. Má-li kniha několik částí, každý řádek začíná názvem části.
- **Jukebox** — přímo pod seznamem skladeb; zobrazuje záložky vybrané skladby.

Každý řádek ukazuje název a pozici záložky. Má-li záložka textovou nebo hlasovou poznámku, přidá se značka **[text]** nebo **[hlasová poznámka]**, a když ji označíte klávesou `.`, přidá se **(označeno)**. Seznam sleduje výběr nad ním a obnoví se i tehdy, když při otevřeném okně přidáte záložku pomocí `Ctrl+Win+F12`.

Má-li fokus seznam záložek, fungují v něm i klávesy přehrávání karty nad ním: `←` / `→` přetáčejí, `Shift+←` / `Shift+→` transponují, `Page Up` / `Page Down` mění rychlost přehrávání, `Ctrl+←` / `Ctrl+→` přepínají na předchozí nebo další epizodu, knihu či skladbu a `Alt+←` / `Alt+→` přetáčejí o 1 sekundu.

| Klávesa | Akce |
|---|---|
| `.` | Označí nebo odznačí záložku s fokusem. Viz [Označení a odstranění více položek](#označení-a-odstranění-více-položek). |
| `Enter` | Přehraje od záložky s fokusem. |
| `Space` | Pozastaví, pokud něco hraje; jinak přehraje od záložky s fokusem. |
| `Delete` | Odstraní všechny označené záložky, nebo záložku s fokusem, pokud není žádná označena. Nejprve se zobrazí potvrzovací dialog. |
| klávesa Nabídka / `Shift+F10` | Otevře kontextovou nabídku záložky. |

### Kontextová nabídka záložky

- **Přehrát od záložky** — je-li položka již načtena, přehrávání skočí na záložku; jinak se položka začne přehrávat od této pozice.
- **Přejmenovat…** — dá záložce vlastní název. Ponecháte-li pole prázdné, vrátí se výchozí název.
- **Odstranit vybrané** — odstraní označené záložky, nebo záložku s fokusem, pokud není žádná označena.
- **Přidat nebo upravit text…** — otevře víceřádkové pole pro textovou poznámku. Ponecháte-li je prázdné, text se odstraní.
- **Přidat hlasovou poznámku…** — otevře dialog, který začne nahrávat z výchozího mikrofonu ihned po zobrazení. Stisknutím **Zastavit a uložit** nahrávku k záložce připojíte, stisknutím **Zrušit** ji zahodíte. Přidání nové hlasové poznámky nahradí předchozí.
- **Vymazat poznámky** — odstraní textovou i hlasovou poznámku záložky s fokusem. Dostupné jen tehdy, má-li záložka poznámku.
- **Opakovat mezi označenými záložkami** — viz níže. Dostupné, jsou-li označeny alespoň dvě záložky.
- **Zastavit opakování** — vypne režim opakování. Dostupné, když je opakování aktivní.
- **Uložit zvukový úryvek mezi označenými záložkami** — uloží úsek mezi označenými záložkami jako zvukový soubor — viz [Uložení úseku mezi záložkami jako zvukového úryvku](#uložení-úseku-mezi-záložkami-jako-zvukového-úryvku). Dostupné, jsou-li označeny alespoň dvě záložky.

### Co se stane, když přehrávání dorazí k záložce

Při běžném přehrávání, když pozice dosáhne záložky, freeAudio přehraje **dvě rychlá pípnutí**. Pokud záložka nemá poznámku, přehrávání jednoduše pokračuje.

Má-li záložka textovou a/nebo hlasovou poznámku, přehrávání se **pozastaví**, text přečte aktuální syntezátor NVDA, přehraje se hlasová poznámka a poté přehrávání **pokračuje tam, kde skončilo**. Pokud během poznámky přehrávání zastavíte nebo spustíte něco jiného, přehrávání se neobnoví.

Záložky se rozpoznávají při běžném přehrávání. Přetočení nebo přeskočení přes záložku ji nespustí.

### Opakování úseku mezi záložkami

Označte klávesou `.` dvě nebo více záložek **téže položky** a poté zvolte **Opakovat mezi označenými záložkami**. Přehrávání skočí na nejstarší označenou záložku a opakuje se mezi nejstarší a nejnovější označenou záložkou; NVDA oznámí obě pozice. To se hodí k opakování obtížně srozumitelného úseku, fráze při učení jazyka nebo skladby, kterou nacvičujete. Volbou **Zastavit opakování** se vrátíte k běžnému přehrávání. Opakování se mezi relacemi neukládá, a pokud se začne přehrávat jiná položka, rozsah opakování se ignoruje a po zhruba 20 sekundách se zahodí.

### Uložení úseku mezi záložkami jako zvukového úryvku

Označte klávesou `.` dvě nebo více záložek **téže položky** a poté v kontextové nabídce záložek zvolte **Uložit zvukový úryvek mezi označenými záložkami**. Příkaz vyřízne přesně ten úsek, který by v režimu opakování běžel ve smyčce — od nejstarší po nejnovější označenou záložku — a uloží jej jako zvukový soubor. Klávesová zkratka pro něj neexistuje; je dostupný pouze z kontextové nabídky. Položka se přehrávat nemusí.

- **Kam se ukládá:** do složky nahrávek (nastavené v nastavení freeAudio, ve výchozím stavu `Documents\freeAudio Recordings`), do nové podsložky pojmenované podle média: u podcastu podle názvu epizody, u audioknihy podle názvu knihy, u skladby v jukeboxu podle názvu souboru. Znaky, které Windows v názvech nepovoluje, se nahradí a složka se v případě potřeby vytvoří.
- **Název souboru:** názvy první a poslední označené záložky následované dvěma pozicemi, například `Záložka 1 - Záložka 2 (1.23-4.56).mp3`. Pozice používají tečky místo dvojteček, protože Windows v názvech souborů dvojtečky nepovoluje. U knihy s více částmi se na začátek přidá název části. Existující soubor se nikdy nepřepíše; místo toho se přidá číslo, například `(2)`.
- **Formát:** úryvek si zachová původní formát položky (MP3 zůstane MP3, M4A zůstane M4A) a stříhá se bez překódování, takže nedochází ke ztrátě kvality. Střih proto připadne na nejbližší zvukový snímek, který se může od přesných pozic záložek lišit o zlomek sekundy.
- **Odkud se zvuk bere:** skladba z jukeboxu se vystřihne z jejího souboru. Epizoda podcastu nebo část audioknihy, kterou jste již stáhli, se vystřihne ze staženého souboru; jinak se čte z webové adresy. Části z GETEM vyžadují přihlášenou relaci, proto se nejprve stáhnou do dočasného souboru, který se poté opět smaže. Pokud čtení z webové adresy selže, freeAudio přejde na stažení celé položky.
- **Oznámení:** NVDA řekne „Ukládá se úryvek…“ při zahájení a „Úryvek uložen: *název souboru*“ po dokončení. Ukládání probíhá na pozadí, takže můžete dál poslouchat nebo pracovat; dlouhé položky čtené z webu mohou chvíli trvat. Pokud se stejný úsek již ukládá, příkaz to oznámí místo spuštění druhé kopie.
- **Požadavky:** k ukládání úryvků se používá ffmpeg, který je součástí freeAudio. Pokud jej nelze najít, NVDA to oznámí; nastavení **Cesta k souboru ffmpeg.exe** může freeAudio nasměrovat na jinou kopii. Pokud jsou označené záložky od sebe méně než půl sekundy, nic se neuloží.

### Uložení dat záložek

Záložky se ukládají do souboru `freeAudio_bookmarks.json` ve složce uživatelské konfigurace NVDA a hlasové poznámky jako soubory `.wav` ve složce `freeAudio_bookmark_audio` vedle něj. Obojí lze zálohovat nebo přenést na jiný počítač. Odstraněním záložky se smaže i soubor její hlasové poznámky. Všechny záložky a hlasové poznámky lze odstranit najednou položkou **Záložky** v dialogu vyčištění — viz [Vyčištění: obnovení nastavení a smazání uložených dat](#vyčištění-obnovení-nastavení-a-smazání-uložených-dat).

Každá záložka patří k vlastnímu klíči pokračování položky — adrese URL epizody, stabilní katalogové adrese části audioknihy nebo cestě k souboru skladby v jukeboxu. Soubor jukeboxu přesunutý nebo přejmenovaný mimo freeAudio se proto považuje za jinou položku a staré záložky nezobrazuje.

## Transpozice (posun výšky tónu)

Transpozice posouvá **výšku tónu** přehrávaného obsahu nahoru nebo dolů bez změny jeho **rychlosti** — opak „efektu čipmanka", který byste získali pouhým zrychlením skladby. Je užitečná pro přizpůsobení přirozeného rozsahu konkrétního vypravěče, transponování hudby do příjemnějšího klíče, nebo jen úpravu nahrávky, aby vám pohodlněji seděla v uších.

Transpozice je k dispozici pro **podcasty**, **audioknihy** a **skladby jukeboxu** — stejné „lokální, posouvatelné médium schopné tempa", na které se již vztahují zkratky rychlosti přehrávání. Není k dispozici pro živé rozhlasové stanice, které nemají pevnou výšku tónu k posunu.

- **`Shift+Win+K`** — Zvýší výšku tónu o jeden krok.
- **`Shift+Win+J`** — Sníží výšku tónu o jeden krok.

Každý krok je **osmina celého tónu** — tedy **0,25 půltónu** (celý tón jsou 2 půltóny, takže 8 kroků tvoří celý tón a 48 kroků tvoří oktávu). Rozsah je **−12,00 až +12,00 půltónu**, tj. jedna celá oktáva nahoru nebo dolů. NVDA po každém kroku oznámí novou hodnotu, například „**+1,25 půltónu**"; návrat na 0,0 oznámí „**Normální výška tónu**".

Transpozice se pamatuje napříč skladbami, stejně jako rychlost přehrávání: nastavení jednou při přehrávání skladby znamená, že další skladba schopná tempa, kterou přehrajete, začne se stejným posunem, pokud to její vlastní uložený zvukový profil nepřepíše. Přehrání skladby bez uložené hodnoty transpozice resetuje posun zpět na 0,0 (Normální výška tónu), stejně jako stejné pravidlo již platí pro rychlost.

## Oblíbené skladby

Pokud je povolena možnost **Uložit oblíbené skladby do textového souboru**, informace o skladbě zkopírované do schránky trojím stisknutím kláves `Ctrl+Win+I` se také přidají po řádcích do souboru `Dokumenty\freeAudio Recordings\likedSongs.txt`.

U stanic, které vysílají metadata ICY, se název skladby a interpret uloží přímo. Na stanicích bez metadat ICY se do stejného souboru uloží výsledek rozpoznání Shazam - oba zdroje sdílejí stejný seznam. Soubor se vytvoří automaticky, pokud neexistuje; každý záznam se připojí na konec souboru a předchozí záznamy se nikdy nemažou.

## Karta Oblíbené skladby

Karta **Oblíbené skladby** v prohlížeči stanic zobrazuje všechny stopy uložené v `likedSongs.txt`. Seznam se automaticky znovu načte ze souboru pokaždé, když se karta otevře. Klepnutím pravým tlačítkem na skladbu, případně jejím vybráním a stiskem klávesy Nabídka / `Shift+F10`, otevřete kontextovou nabídku se stejnými akcemi popsanými níže.

Pole **Filtr** nad seznamem umožňuje v reálném čase zúžit zobrazené stopy. Zadejte libovolnou část názvu skladby nebo jména interpreta a seznam se okamžitě aktualizuje po každém stisknutí klávesy. NVDA po každé změně oznamuje počet nalezených výsledků. Stisknutím šipky `dolů` v poli filtru přesunete fokus přímo do seznamu.

Po výběru stopy ze seznamu jsou k dispozici následující akce:

- **Přehrát na Spotify:** Pokusí se přímo otevřít desktopovou aplikaci Spotify. Pokud aplikace není nainstalována, přejde na web Spotify a automaticky přehraje první výsledek.
- **Přehrát na YouTube (`Alt+O`):** Vyhledá vybranou stopu na YouTube a otevře výsledky ve výchozím prohlížeči.
- **Zobrazit text písně:** Načte a zobrazí text vybrané skladby. Text písně je načítán z [lrclib.net](https://lrclib.net) (zdarma, bez nutnosti účtu). Během probíhajícího vyhledávání na pozadí je oznámena krátká zpráva „Načítání textu písně…". Pokud je text nalezen, otevře se v dialogu pouze pro čtení, kde jej můžete číst pomocí NVDA a zkopírovat do schránky. Pokud text není nalezen, NVDA to oznámí. Tlačítko je po dobu probíhající akce dočasně deaktivováno, aby se zabránilo duplicitním požadavkům.
- **Odebrat (`Alt+M`):** Odstraní vybranou stopu z `likedSongs.txt` a aktualizuje seznam. Klávesa `Delete` toto tlačítko také spustí, je-li fokus na seznamu. Můžete také označit několik skladeb najednou a odstranit je všechny společně — viz [Označení a odstranění více položek](#označení-a-odstranění-více-položek) v části Oblíbené.
- **Obnovit (`Alt+E`):** Znovu načte seznam ze souboru.

Tlačítka Spotify, YouTube, Zobrazit text písně a Odebrat jsou aktivní pouze tehdy, když je v seznamu vybrána skutečná skladba.

### Služba textů písní

freeAudio používá [lrclib.net](https://lrclib.net) k načítání textů písní — bezplatná, otevřená databáze nevyžadující klíč API ani účet. Proces vyhledávání analyzuje řetězec stopy uložený v `likedSongs.txt` a postupně zkouší volnější dotazy, dokud nenajde text písně:

1. Přesná shoda s celým jménem interpreta a vyčištěným názvem (rušivé přípony jako „Remastered", „Live" nebo roční tagy se před vyhledáváním odstraní).
2. Přesná shoda s celým jménem interpreta a původním názvem (pokud čištění název změnilo).
3. Přesná shoda pouze s prvním jménem interpreta a vyčištěným názvem (pro řetězce s více interprety, např. „Interpret A & Interpret B").
4. Fuzzy vyhledávání s prvním jménem interpreta a vyčištěným názvem.
5. Fuzzy vyhledávání se surým řetězcem stopy jako poslední možnost.

Jsou-li dostupné textové verze textu, zobrazí se tak, jak jsou. Jsou-li dostupné pouze časově synchronizované LRC texty, odstraní se časová razítka a zobrazí se prostý text. O instrumentálních skladbách se hlásí, že text nebyl nalezen.

## Nastavení

Následující možnosti lze konfigurovat v nabídce NVDA → Předvolby → Nastavení → freeAudio:

| Volba | Popis |
|---|---|
| Hlas pro změnu skladby | Zvolte, zda se automaticky oznamované změny skladeb vyslovují pomocí syntetizátoru NVDA nebo vybraného hlasu SAPI5. |
| Hlas SAPI5 | Když je **Hlas pro změnu skladby** nastaven na SAPI5, vybere, který nainstalovaný hlas SAPI5 se používá k oznamování změn skladeb. Seznam se naplňuje na pozadí z hlasů nainstalovaných v systému. |
| Zvukové výstupní zařízení | Nastavuje zvukové výstupní zařízení pro přehrávání rádia. Seznam obsahuje všechna zařízení kompatibilní s BASS v systému a možnost "Výchozí systém". Změny se použijí okamžitě po uložení; pokud je vybrané zařízení odpojeno, doplněk se automaticky vrátí k výchozímu nastavení systému a oznámí změnu. |
| Režim obnovení zvukových zařízení | Řídí, jak freeAudio obnovuje čísla výstupních zařízení BASS. Režim **Spolehlivý** (výchozí) zkoumá zařízení živě a přesněji sleduje změny Bluetooth/USB, ale může mírně zpomalit změny zařízení. Režim **Rychlý** používá aktuální seznam zařízení BASS a je rychlejší, ale čísla zařízení mohou zůstat zastaralá, dokud není BASS nebo NVDA restartováno. |
| Hlasitost | Nastavuje počáteční hlasitost doplňku (0–100). Během přehrávání může `Ctrl+Win+↑` zvýšit hlasitost až na 200, ale zde uložená počáteční hlasitost je omezena na 100. |
| Zvukové efekty | Nastavuje, které efekty (Chorus, Compressor, Distortion, Echo, Flanger, Gargle, Reverb, Weird a tři zesílení EQ) jsou aktivní při spuštění NVDA nebo zahájení přehrávání stanice. Lze zaškrtnout více efektů současně, v souladu se seznamem Efekty v Prohlížeči stanic. |
| Zesílení EQ (basy / výšky / vokál) | Nastavuje úroveň zesílení v dB pro každé pásmo EQ (od −15 do +15). Tyto hodnoty se použijí, když je příslušný EQ efekt aktivní, a ukládají se globálně. Pro každou stanici lze nastavit vlastní hodnoty pomocí tlačítka **Uložit zvukový profil** na záložce Oblíbené. |
| Přechod mezi stanicemi | Ovládá chování přechodu při přepínání mezi **živými rozhlasovými stanicemi**. **Instant cut** (výchozí nastavení) zastaví předchozí stanici bezprostředně před spuštěním nové. **Krátký přechod (1 sekunda)** a **Normální přechod (2 sekundy)** spustí novou stanici okamžitě bez mezery a poté postupně ukončí předchozí stanici na pozadí, jakmile je potvrzena aktivita nového streamu. **Zvukový efekt ladění stanice** okamžitě zastaví předchozí stanici a před spuštěním nové přehraje zvukový efekt ladění stanice. Nemá žádný účinek a žádný vliv na výkon, pokud je nastaveno na okamžitý střih. Nevztahuje se na podcasty, audioknihy ani skladby jukeboxu — jejich pokračování vždy přehraje vlastní krátký zvukový efekt kazety bez ohledu na toto nastavení; viz [Podrobnosti o přehrávání podcastů](#podrobnosti-o-přehrávání-podcastů). |
| Obnovit poslední stanici při spuštění NVDA | Je-li tato funkce povolena, při každém spuštění NVDA se automaticky obnoví naposledy přehrávaná stanice. |
| Automatické oznamování změn skladeb (metadata ICY) | Je-li povoleno, NVDA automaticky načte nový název skladby při každé změně na stanici, která vysílá metadata ICY. Při přepnutí na novou stanici se také okamžitě ohlásí první stopa. Ve výchozím nastavení zakázáno. |
| Ztlumení oznámení | Je-li povoleno, NVDA neoznamuje změny stanic, změny stavu přehrávání (přehrávání, pozastavení, zastavení) ani události nahrávání (spuštěno, zastaveno, ukončeno). Chybová hlášení, zpětná vazba oblíbených položek, výsledky rozpoznávání hudby a oznámení o aktualizacích nejsou ovlivněny. Lze přepínat i za běhu pomocí nepřiřazeného vstupního gesta. Ve výchozím nastavení vypnuto. |
| Zobrazovat zprávy freeAudio na brailleském řádku | Je-li povoleno, freeAudio také odesílá svá oznámení přímo na braillský displej. To je užitečné pro názvy skladeb, změny stanic, stav přehrávání a změny hlasitosti. Ve výchozím nastavení vypnuto. |
| Zapnout vyrovnávací paměť časového posunu (přetočení živého rádia) | Zapíná nebo vypíná ovládací prvky přetáčení (`Ctrl+Win+J`/`Ctrl+Win+K`) a zvětšuje záznam na pozadí z přibližně 45 sekund až na hodnotu **Trvání vyrovnávací paměti časového posunu**. Malý záznam právě přehrávané stanice na pozadí běží vždy, i když je tato volba vypnutá — viz poznámka v části **Časový posun (přetočení živého rádia)** výše. Lze ji také okamžitě přepnout pomocí `Ctrl+Win+T`. Ve výchozím nastavení je vypnuto — úplné podrobnosti viz část **Časový posun (přetočení živého rádia)** výše. Nemá vliv na podcasty a audioknihy. |
| Trvání vyrovnávací paměti časového posunu | Nastavuje maximální délku vyrovnávací paměti pro přetáčení. Možnosti se pohybují od 10 minut do 5 hodin. Delší vyrovnávací paměti spotřebovávají více dočasného místa na disku. |
| Při přepnutí stanice nebo zastavení uložit vyrovnávací paměť časového posunu do složky nahrávek | Při zapnuté vyrovnávací paměti časového posunu uloží vyrovnávací paměť opouštěné stanice do složky nahrávek místo jejího smazání; soubor se pojmenuje jako okamžitá nahrávka a uplatní se **Výstupní formát nahrávky**. Platí při přepnutí stanice a při zastavení pomocí `Ctrl+Win+S` a je dostupné jen při zapnuté vyrovnávací paměti časového posunu. Vyrovnávací paměti kratší než 10 sekund se neukládají. Ve výchozím stavu vypnuto — viz [Ukládání vyrovnávací paměti při přepnutí stanice nebo zastavení](#ukládání-vyrovnávací-paměti-při-přepnutí-stanice-nebo-zastavení). |
| Uložení oblíbených skladeb do textového souboru | Pokud je tato funkce povolena, informace o skladbě zkopírované do schránky trojím stisknutím kláves `Ctrl+Win+I` se také připojí do souboru `Dokumenty\freeAudio Recordings\likedSongs.txt`. Pokud nejsou k dispozici žádná metadata ICY, uloží se výsledek rozpoznání Shazam do stejného souboru. Ve výchozím nastavení vypnuto. |
| Při stisknutí klávesové zkratky Ctrl+Win+P bez aktivního přehrávání | Určuje, co se stane, když je tato klávesová zkratka stisknuta a nic se nepřehrává: spustí poslední stanici nebo otevře seznam oblíbených. |
| Při dvojím stisknutí klávesové zkratky Ctrl+Win+P | Určuje, co se stane, když je tato klávesová zkratka stisknuta dvakrát za sebou: nic nedělat, otevřít seznam oblíbených položek, otevřít kartu nahrávání nebo otevřít kartu časovače. Pokud je vybrána možnost "nedělat nic", první stisknutí reaguje okamžitě bez zpoždění. |
| Při trojím stisknutí klávesové zkratky Ctrl+Win+P | Vybírá, co se stane při trojím stisknutí klávesové zkratky v rychlém sledu za sebou: neudělat nic, otevřít seznam oblíbených položek, otevřít kartu vyhledávání, otevřít kartu záznamu nebo otevřít kartu časovače. |
| Automaticky kontrolovat aktualizace při spuštění | Je-li tato volba povolena, spustí se při každém spuštění aplikace NVDA kontrola aktualizací na pozadí; pokud je nalezena nová verze, jste o tom informováni. Pokud je zakázána, automatická kontrola se zastaví, ale ruční kontrola zůstane k dispozici. |
| Zkontrolovat aktualizace nyní | Tlačítko, které okamžitě zkontroluje, zda je k dispozici nová verze, i když jsou automatické kontroly vypnuté. Během kontroly je na tlačítku napsáno „Kontroluje se...“. |
| Cesta k souboru ffmpeg.exe | Cesta k souboru ffmpeg.exe, který se používá pro rozpoznávání hudby a pro ukládání zvukových úryvků mezi záložkami. Pokud zůstane prázdná, použije se automaticky soubor ffmpeg.exe ve složce doplňku. |
| Složka nahrávek | Nastaví složku, do které se ukládají nahrané soubory. Pokud zůstane prázdná, použije se výchozí umístění `Documents\freeAudio Recordings\`. Tlačítko Procházet umožňuje interaktivní výběr složky. Změny se projeví okamžitě po uložení. |
| Moduly | Seznam zaškrtávacích políček s volitelnými částmi freeAudio: **Podcasty**, **Audioknihy** a **Jukebox**. Všechny tři jsou ve výchozím nastavení zapnuté. Zrušením zaškrtnutí se odstraní příslušná karta z Prohlížeče stanic a její příkazy z dialogu Vstupní gesta NVDA, aniž by se smazalo cokoli, co jste tam uložili (odběry, knihovna, seznam Jukeboxu); opětovným zaškrtnutím se vše vrátí. Změny se projeví při dalším otevření Prohlížeče stanic. |
| Zahrnout síťové disky při hledání v jukeboxu | Je-li zapnuto, **Hledat na disku** v Jukeboxu prohledává i síťové disky. Ve výchozím nastavení je vypnuto, protože prohledávání síťového sdílení může trvat minuty nebo se zasekne, pokud sdílení není dostupné. |
| Zdroje audioknih | Seznam zaškrtávacích políček vybírající, které zdroje audioknih (**GETEM**, **LibriVox**, **Project Gutenberg**, **Internet Archive**) se prohledávají a zobrazují na kartě Audioknihy. Všechny čtyři jsou ve výchozím nastavení zapnuté. Odškrtnutím zdroje skryjete jeho knihy ze sloučených výsledků hledání a seznamu knihovny, aniž byste smazali cokoli, co jste z něj již přidali — viz [Audioknihy (GETEM, LibriVox, Project Gutenberg a Internet Archive)](#audioknihy-getem-librivox-project-gutenberg-a-internet-archive). |
| Uživatelské jméno GETEM / Heslo GETEM | Vaše přihlašovací údaje pro členství v audioknihách [GETEM](https://getem.boun.edu.tr/), potřebné ke streamování nebo stažení zvuku knihy — viz [Přihlášení](#přihlášení). Ukládají se zašifrovaně na disk prostřednictvím Windows Data Protection API, svázané s vaším uživatelským účtem Windows; nikdy se neukládají jako prostý text. Ponecháním obou polí prázdných a uložením odstraníte všechny uložené přihlašovací údaje. LibriVox a Project Gutenberg nevyžadují žádný účet a nemají žádné ekvivalentní pole. |
| Výstupní formát nahrávky | Zachová původní stream, extrahuje zvuk beze změny kodeku nebo převede dokončené nahrávky na MP3. Výchozí hodnotou je původní formát streamu. |
| Datový tok nahrávání MP3 | Nastaví datový tok použitý, když je výstupní formát nahrávky MP3. Výchozí hodnota je 128 kb/s. |
| Zakázat kontrolu připojení k internetu před přehráváním | Doporučeno pro uživatele, u kterých dochází ke zpoždění před zahájením přehrávání stanice. Užitečné také v případě blokování DNS. |
| Vyčištění: obnovit nastavení a smazat uložená data... | Tlačítko, které otevře dialog pro obnovení nastavení freeAudio a smazání dat, která uložil — viz [Vyčištění: obnovení nastavení a smazání uložených dat](#vyčištění-obnovení-nastavení-a-smazání-uložených-dat). |

### Vyčištění: obnovení nastavení a smazání uložených dat

Tlačítko **Vyčištění: obnovit nastavení a smazat uložená data...** v dolní části stránky nastavení freeAudio otevře dialog **Obnovit nastavení / smazat uložená data**. Jako zaškrtávací políčka vypisuje vše, co freeAudio ukládá ve složce konfigurace NVDA. **Ve výchozím stavu není zaškrtnuto nic.** U každé položky se zobrazí, kolik místa zabírá, nebo „nic uloženo“:

- **Nastavení** — obnoví se na výchozí hodnoty. Složka nahrávek a volba **Uložení oblíbených skladeb do textového souboru** zůstanou zachovány.
- **Oblíbené stanice**
- **Mezipaměť seznamu stanic** — v případě potřeby se stáhne znovu.
- **Odběry podcastů**
- **Knihovny audioknih** — GETEM, LibriVox, Project Gutenberg a Internet Archive.
- **Uložené přihlášení GETEM** — uložené uživatelské jméno a heslo.
- **Seznam Jukeboxu** — vaše hudební soubory se nesmažou.
- **Uložené pozice pro pokračování** — podcasty, audioknihy a složky Jukeboxu.
- **Záložky** — každá záložka včetně textové a hlasové poznámky.
- **Časovače vypnutí a budíky**
- **Plány naplánovaných nahrávání** — samotné nahrávky se nemažou.

**Vybrat vše** zaškrtne každou položku. **Obnovit / smazat vybrané** provede váš výběr; pokud není nic zaškrtnuto, freeAudio řekne „Není nic vybráno.“ **Zrušit** (nebo `Escape`) zavře dialog, aniž by se cokoli provedlo.

Než se cokoli změní, freeAudio vypíše zaškrtnuté položky, upozorní, že to nelze vrátit zpět, a požádá o potvrzení; výchozí odpověď je **Ne**. Poté zpráva oznámí „Hotovo.“ nebo vypíše položky, které se nepodařilo odstranit — obvykle proto, že je soubor používán. Je-li při mazání uložených dat otevřený Prohlížeč stanic, zavře se a při dalším otevření se znovu sestaví ze zbylých dat.

Nahrávky, složka nahrávek a textový soubor s oblíbenými skladbami se **nikdy** nedotknou a obnovení nastavení nezpůsobí, že freeAudio znovu naimportuje data ze staršího doplňku FreeRadio.

Po obnovení nastavení se hodnoty, které jsou stále vidět na stránce nastavení, po stisknutí OK neuloží, takže obnovení nemohou vrátit zpět. Doporučuje se restartovat NVDA, aby se všechna nastavení projevila.

## Ztlumit oznámení

Pokud je v Nastavení povoleno **Ztlumit oznámení**, NVDA ztiší následující automatická oznámení:

- Název stanice, když se začne přehrávat nová stanice
- Změny stavu přehrávání: přehrávání, pozastavení, zastavení
- Režim Obligato: spuštěn / zastaven
- Události nahrávání: zahájeno, zastaveno, dokončeno (okamžitá nahrávání, nahrávání skladby, nahrávání každé skladby a plánovaná nahrávání)
- Oznámení o změně skladby ICY, i když je povolena také funkce **Automatické oznamování změn skladeb**.
- Oznámení, že se stanice přehrává ve zvláštním režimu kompatibility (viz [Přehrávání](#přehrávání))

Záměrně nejsou **ovlivněna** následující oznámení: chybová hlášení, zpětná vazba oblíbených položek (přidáno / již v seznamu), výsledky rozpoznávání hudby a oznámení o aktualizacích.

Nastavení lze přepnout v nabídce NVDA → Předvolby → Nastavení → freeAudio nebo kdykoli okamžitě prostřednictvím nepřiřazeného vstupního gesta (přiřaďte je v nabídce NVDA → Předvolby → Vstupní gesta → freeAudio). Při přepínání NVDA jednou oznámí "Notifications muted" (Oznámení ztlumena) nebo "Notifications unmuted" (Oznámení odtlumena), aby potvrdila změnu.

## Automatické oznamování změn stopy

Pokud je v Nastavení povolena možnost **Auto-announce track changes**, freeAudio přibližně každých 5 sekund na pozadí kontroluje tok metadat ICY aktivní stanice. Když se skladba změní, nový název se automaticky načte pomocí NVDA - není nutné stisknout klávesu.

Při přepnutí na novou stanici se informace o první skladbě oznámí ihned po navázání spojení. Pokud přepnete na stanici, která nevysílá metadata ICY, systém zůstane zticha a informace o skladbě předchozí stanice se neopakují.

Tato funkce je ve výchozím nastavení vypnutá a lze ji přepnout v nabídce NVDA → Předvolby → Nastavení → freeAudio.

## Přehrávání

freeAudio používá **BASS** jako svůj jediný backend přehrávání pro vše — internetové rádio, podcasty, audioknihy a skladby jukeboxu. Není nutná samostatná instalace; je dodáván spolu s doplňkem. freeAudio nepoužívá VLC, PotPlayer ani Windows Media Player.

BASS odesílá zvuk přímo do zvukového zásobníku systému Windows a zobrazuje se ve směšovači hlasitosti systému Windows jako nezávislý zdroj zvuku s názvem "pythonw.exe", odděleně od NVDA. To znamená, že zvuk FreeRadia proudí na zcela odděleném kanálu od řeči NVDA: rádio se během řeči NVDA nevypíná, nemísí se s ním ani není ovlivněno vlastním nastavením zvuku NVDA. Uživatel může nastavit hlasitost rádia nezávisle na NVDA ve směšovači hlasitosti systému Windows. Podporuje protokoly HTTP, HTTPS a většinu formátů vložených streamů.

Epizody podcastů, kapitoly audioknih a skladby jukeboxu se přehrávají přes BASS, protože dokáže otevřít stream jako soubor, ve kterém lze posouvat (i během stahování), což umožňuje přesné sledování pozice, odstupňované přetáčení vpřed/vzad, rychlost přehrávání, transpozici výšky tónu a pokračování. Zrcadlení zvuku, časový posun a posouvání/pokračování podcastů/audioknih/jukeboxu všechny závisí na BASS a jsou vždy k dispozici.

**Stanice HLS, které potřebují režim kompatibility:** několik stanic HLS (`.m3u8`) balí svůj zvuk způsobem, který BASS neumí číst plynule — stále znovu otevírá stream, což zní jako neustálé drhnutí. U nich (v současnosti rádiové streamy ABC Australia) freeAudio automaticky přebalí stejný zvuk, bez překódování, do běžného uspořádání pomocí malého serveru, který běží pouze na vašem počítači, a přehrává ten. Nic se nemusí nastavovat. Když po spuštění NVDA poprvé přehrajete takovou stanici, NVDA oznámí „Tato stanice používá zvláštní režim přehrávání, aby se zabránilo drhnutí.“ Toto oznámení se řídí nastavením **Ztlumení oznámení**.

## Kontrola aktualizací

freeAudio automaticky kontroluje nové verze prostřednictvím služby GitHub.

**Automatická kontrola:** Probíhá tiše na pozadí 15 sekund po spuštění NVDA. Pokud je nalezena nová verze, jste o tom informováni; pokud není nalezena žádná, nezobrazí se žádná zpráva.

**Ruční kontrola:** Lze spustit na vyžádání z NVDA Nástroje → freeAudio → **Zkontrolovat aktualizace...**. Při spuštění tímto způsobem se výsledek oznámí i v případě, že je verze aktuální.

**Když je nalezena aktualizace:** Otevře se dialogové okno zobrazující číslo verze a vaši nainstalovanou verzi.

- Pokud je na GitHub release k dispozici přímo stažitelný soubor `.nvda-addon`, zobrazí se tlačítko **Stáhnout a nainstalovat**. Po potvrzení se soubor stáhne na pozadí, NVDA oznámí zahájení stahování a automaticky se otevře vlastní instalační obrazovka NVDA.
- Pokud není k dispozici přímý odkaz ke stažení, zobrazí se tlačítko **Otevřít stránku** a v výchozím prohlížeči se otevře stránka release na GitHubu.

**Vypnutí automatických kontrol:** Vypněte možnost **Automaticky kontrolovat aktualizace při spuštění** v NVDA Menu → Předvolby → Nastavení → freeAudio.

## Poděkování a zásluhy

* **Původní základ a koncepty:** Upřímné díky **Gary Mp** ([GaryMp/freeradio](https://github.com/GaryMp/freeradio)) za původní koncepty rádiového doplňku a základní struktury pro správu oblíbených, které posloužily jako výchozí základ tohoto projektu.
* **Nástroje AI a LLM:** Vděčné poděkování moderním nástrojům velkých jazykových modelů (LLM), včetně Claude, ChatGPT a Gemini, za pomoc během vývoje, refaktoringu kódu a implementace funkcí.
* **Adresářová služba:** Adresář stanic je poháněn pomocí [Radio Browser API](https://www.radio-browser.info/).
* **Komunita:** Upřímné díky všem členům komunity NVDA a překladatelům za jejich trvalou podporu, zpětnou vazbu a příspěvky k lokalizaci.

## Licence

GPL v2