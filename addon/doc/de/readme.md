# freeAudio — NVDA-Add-on

freeAudio ist ein vollwertiges Add-on für Internetradio, Podcasts, Hörbücher und eine lokale Jukebox für den Screenreader NVDA. Was als einfache Möglichkeit begann, Internetradio zu hören, ist inzwischen eine komplette, durchgängig barrierefreie Hörzentrale geworden — jedes Fenster, jeder Dialog und jedes Bedienelement ist von Grund auf für Tastatur und Screenreader entworfen, eine Maus wird an keiner Stelle gebraucht.

## Was freeAudio kann

- **Internetradio** — Über 50.000 Sender aus dem Verzeichnis von [Radio Browser](https://www.radio-browser.info/) durchstöbern und durchsuchen, ergänzt um Treffer von TuneIn und iHeartRadio. Favoriten speichern, neu anordnen und von überall in Windows per globalem Tastenbefehl direkt aufrufen — siehe [Das Verzeichnis von Radio Browser](#das-verzeichnis-von-radio-browser) und [Favoriten](#favoriten).
- **Podcasts** — Beliebige RSS- oder Atom-Feeds abonnieren oder das Podcast-Verzeichnis von Apple durchsuchen und Folgen schon vor dem Abonnieren anhören. Die Wiedergabeposition wird automatisch gespeichert, das Hören geht an der zuletzt gehörten Stelle weiter — siehe [Podcasts](#podcasts).
- **Hörbücher** — Bücher aus vier Quellen suchen, streamen und herunterladen: [GETEM](https://getem.boun.edu.tr/), die digitale Bibliothek der Boğaziçi-Universität für Sehbehinderte; [LibriVox](https://librivox.org/), das Projekt mit von Freiwilligen gelesenen gemeinfreien Werken; die Project Gutenberg Open Audiobook Collection; und Hörbücher im [Internet Archive](https://archive.org/), darunter viele in anderen Sprachen. Nur GETEM braucht ein Konto. Mehrteilige Werke laufen automatisch an der zuletzt gehörten Stelle weiter — siehe [Hörbücher (GETEM, LibriVox, Project Gutenberg und Internet Archive)](#hörbücher-getem-librivox-project-gutenberg-und-internet-archive).
- **Lokale Jukebox** — Auf allen angeschlossenen Laufwerken nach Audiodateien suchen oder eine eigene Bibliothek aus Dateien und Ordnern anlegen und diese mit denselben Werkzeugen zum Fortsetzen, Springen, für Tempo und Tonhöhe abspielen, die auch Podcasts und Hörbücher nutzen — siehe [Lokale Jukebox](#lokale-jukebox).
- **Lesezeichen** — An der aktuellen Position eines Hörbuchteils, einer Podcast-Folge oder eines Jukebox-Titels ein Lesezeichen setzen und später dorthin zurückspringen. Ein Lesezeichen kann eine Textnotiz oder eine aufgenommene Sprachnotiz tragen, die beim Erreichen abgespielt wird, und mit zwei Lesezeichen lässt sich der Abschnitt dazwischen wiederholen oder als Audioausschnitt speichern — siehe [Lesezeichen](#lesezeichen).
- **Aufnehmen** — Das Laufende sofort mitschneiden, einen einzelnen Titel von Anfang bis Ende aufnehmen, jeden Titel eines Senders bis zum Stoppen in eine eigene Datei aufnehmen oder einmalige und wiederkehrende Aufnahmen planen — alles, ohne die Wiedergabe zu unterbrechen — siehe [Aufnehmen](#aufnehmen).
- **Timeshift (Live-Radio zurückspulen)** — Einen laufenden Sender wie mit einem Festplattenrekorder anhalten und zurückspulen und jederzeit wieder zum Live-Signal aufschließen — siehe [Timeshift (Live-Radio zurückspulen)](#timeshift-live-radio-zurückspulen). Den Puffer können Sie beim Senderwechsel oder beim Stoppen auf Wunsch als Aufnahme behalten.
- **Musikerkennung und Lieblingstitel** — Titel ohne Metadaten per Shazam-Erkennung bestimmen, Lieblingstitel in einer Textdatei sammeln und deren Songtexte nachschlagen — siehe [Musikerkennung](#musikerkennung) und [Lieblingstitel](#lieblingstitel).
- **Audioprofile und Effekte** — Lautstärke, Effekte, EQ und Wiedergabetempo je Sender, je Podcast, je Hörbuch oder je Jukebox-Titel getrennt speichern und Effekte in Echtzeit anwenden (Chorus, Hall, EQ-Anhebungen und mehr), bereitgestellt vom BASS-Backend — siehe [Audioprofil für einen Sender](#audioprofil-für-einen-sender).
- **Transponieren (Tonhöhe verschieben)** — Die Tonhöhe von Podcasts, Hörbüchern und Jukebox-Titeln nach oben oder unten verschieben, ohne das Tempo zu ändern, mithilfe der mitgelieferten Komponente `bass_fx` — siehe [Transponieren (Tonhöhe verschieben)](#transponieren-tonhöhe-verschieben).
- **Audio-Spiegelung** — Denselben Stream gleichzeitig auf zwei Ausgabegeräte legen, etwa auf Lautsprecher und Kopfhörer zugleich — siehe [Audio-Spiegelung](#audio-spiegelung).
- **Obligato-Modus (Hintergrundmusik)** — Einen ausgewählten Lieblingssender leise im Hintergrund laufen lassen, mit eigenem Ausgabegerät und eigener Lautstärke, unabhängig davon, was als Hauptmedium läuft (oder eben nicht läuft) — siehe [Obligato-Modus](#obligato-modus).
- **Timer** — Einen Lieblingssender zu einer bestimmten Zeit starten oder die Wiedergabe zu einer bestimmten Zeit beenden lassen — siehe [Timer](#timer).
- **Befehlsebene** — Ein optionaler Tastaturmodus, in dem einzelne Tasten ohne Zusatztasten freeAudio von überall in Windows steuern, mit einer Transportsteuerung im Winamp-Stil (`Z` `X` `C` `V` `B`) und allen Fenster-Tastenbefehlen, ohne dass das Fenster geöffnet werden muss — siehe [Befehlsebene](#befehlsebene).
- **Durchgängiger Tastatur- und Braillezugriff** — Jede Funktion ist vollständig über die Tastatur erreichbar, mit globalen Tastenbefehlen, die überall in Windows greifen (darunter `Strg+Windows+F3` / `Strg+Windows+F4`, um ohne Öffnen des Fensters zwischen Sendern, Folgen, Büchern und Titeln zu springen), mit eigenen Tastenbefehlen für einzelne Lieblingssender, Jukebox-Einträge und Hörbücher und wahlweise mit Brailleausgabe für sämtliche gesprochenen Meldungen von freeAudio.

## Das Verzeichnis von Radio Browser

freeAudio bezieht seinen Senderkatalog aus der offenen Datenbank von [Radio Browser](https://www.radio-browser.info/). Radio Browser ist ein kostenloses, von der Community gepflegtes Verzeichnis mit mehr als 50.000 Internetradiosendern aus aller Welt. Eine Registrierung oder ein Konto ist nicht nötig, die API steht allen offen. Zu jedem Sender gehören Adresse, Land, Genre, Sprache und Bitrate; die Reihung ergibt sich aus den Stimmen der Nutzerschaft. freeAudio erreicht diese API über Spiegelserver in Deutschland, den Niederlanden und Österreich; ist ein Server nicht erreichbar, wird automatisch auf den nächsten gewechselt.

Damit der Browser flüssig bleibt und nicht bei jeder Suche oder jedem Länderwechsel die API belastet, hält freeAudio den Senderkatalog lokal in einem Zwischenspeicher auf der Festplatte. Dieser wird in regelmäßigen Abständen automatisch im Hintergrund erneuert, die angezeigte Liste ist also in aller Regel schon aktuell, ganz ohne Zutun. Mit der Schaltfläche **Senderliste aktualisieren** lässt sich jederzeit auch sofort ein neuer Abgleich anstoßen — siehe [Senderbrowser](#senderbrowser) weiter unten.

## Einen Sender bei Radio Browser eintragen

Fehlt ein gesuchter Sender im Verzeichnis von Radio Browser, kann er unter [https://www.radio-browser.info/add](https://www.radio-browser.info/add) selbst eingetragen werden. Ein Konto oder eine Registrierung ist dafür nicht nötig.

Das Formular auf dieser Seite fragt Folgendes ab:

- **Stream-Adresse** *(Pflichtfeld)* — die direkte Adresse des Audiostreams, meist endend auf `.mp3`, `.aac`, `.ogg` oder Ähnliches. Gemeint ist nicht die Adresse der Senderwebsite, sondern die reine Stream-Adresse, wie sie in einen Medienplayer eingefügt würde. Die meisten Sender veröffentlichen sie auf ihrer Website oder im Bereich „Live hören“.
- **Sendername** *(Pflichtfeld)* — der Name, unter dem der Sender im Verzeichnis erscheinen soll.
- **Homepage** — die Adresse der Senderwebsite.
- **Land und Sprache** — Land und Sendesprache aus den Auswahllisten wählen.
- **Tags** — Genre- oder Themenbegriffe, durch Kommas getrennt, zum Beispiel `news`, `jazz`, `classical`. Sie dienen dem Suchen und Filtern.
- **Logo-Adresse** — ein direkter Link zum Senderlogo, sofern vorhanden.

Nach dem Absenden wird der Sender geprüft und ins öffentliche Verzeichnis aufgenommen. Sobald er dort steht, erscheint er automatisch in der Suche und in den Länderlisten von freeAudio, denn das Verzeichnis wird laufend über die API aktualisiert.

## Voraussetzungen

- NVDA 2025.1 oder neuer
- Windows 10 oder neuer
- Internetverbindung

## Installation

Die Datei mit der Endung `.nvda-addon` herunterladen, mit der Eingabetaste öffnen und NVDA nach Aufforderung neu starten.

## Tastenbefehle

Sämtliche Tastenbefehle lassen sich unter NVDA-Menü → Optionen → Tastenzuordnungen → freeAudio neu belegen. Sie greifen von überall, unabhängig davon, welches Fenster gerade den Fokus hat.

Einige dieser Tastenbefehle überschneiden sich mit solchen, die Windows selbst verwendet. Soll der Windows-eigene Tastenbefehl erhalten bleiben, ohne den von freeAudio neu zu belegen, unmittelbar vor der Tastenkombination `NVDA+F2` drücken (Nächste Taste durchreichen) — NVDA reicht diese eine Tastenkombination dann direkt an Windows weiter, statt sie für freeAudio abzufangen.

| Tastenbefehl | Funktion | Beschreibung |
|---|---|---|
| `Strg+Windows+R` | Senderbrowser öffnen | Öffnet das Browserfenster, oder holt es in den Vordergrund, falls es bereits offen ist. |
| `Strg+Windows+F` | Registerkarte „Favoriten“ öffnen | Öffnet den Senderbrowser oder stellt ihn wieder her, wählt „Favoriten“ aus und setzt den Fokus auf die Senderliste. |
| `Strg+Windows+O` | Registerkarte „Podcasts“ öffnen | Öffnet den Senderbrowser (falls geschlossen) oder holt ihn in den Vordergrund und wechselt direkt zur Registerkarte **Podcasts**. |
| `Strg+Windows+L` | Registerkarte „Hörbücher“ öffnen | Öffnet den Senderbrowser (falls geschlossen) oder holt ihn in den Vordergrund und wechselt direkt zur Registerkarte **Hörbücher**. |
| `Strg+Windows+U` | Registerkarte „Jukebox“ öffnen | Öffnet den Senderbrowser (falls geschlossen) oder holt ihn in den Vordergrund und wechselt direkt zur Registerkarte **Jukebox**, mit dem Fokus im Suchfeld für Datenträger. |
| `Strg+Windows+P` | Pause / Fortsetzen | Hält den laufenden Sender an; setzt eine Pause wieder fort. Läuft nichts, wird je nach Einstellung der zuletzt gehörte Sender gestartet oder die Favoritenliste geöffnet. Zweimal kurz hintereinander gedrückt, springt es direkt zu einer frei wählbaren Registerkarte. Dreimal gedrückt, kann es je nach Einstellung eine weitere Aktion auslösen. Eine Jukebox-Datei oder ein Jukebox-Ordner, die bzw. den Sie aus der Jukebox entfernt haben, wird zum Fortsetzen nicht mehr angeboten. |
| `Strg+Windows+S` | Stopp | Beendet den laufenden Sender vollständig und setzt den Player zurück. Ist in den Einstellungen das Speichern des Puffers eingeschaltet (siehe [Puffer beim Senderwechsel oder Stopp speichern](#puffer-beim-senderwechsel-oder-stopp-speichern)), wird der Puffer des Senders vorher im Aufnahmeordner gesichert. |
| `Strg+Windows+→` | Nächster Favorit | Wechselt zum nächsten Sender der Favoritenliste. Am Ende der Liste geht es wieder von vorn los. |
| `Strg+Windows+←` | Vorheriger Favorit | Wechselt zum vorherigen Sender der Favoritenliste. Am Anfang springt es ans Ende. |
| `Strg+Windows+F3` | Vorheriger Eintrag | Die Taste `F3` des Senderbrowsers, auch bei geschlossenem Fenster nutzbar. Was sie bewirkt, hängt von der laufenden Wiedergabe ab: **Radio** — vorheriger Sender; **Podcast** — vorherige Folge; **Hörbuch** — vorheriges Buch; **Jukebox** — vorheriger Titel im Ordner. Am Anfang einer Liste wird „Bereits beim ersten …“ angesagt. Läuft nichts, wird die Taste unverändert durchgereicht. Siehe [Elemente überspringen bei geschlossenem Senderbrowser](#elemente-überspringen-bei-geschlossenem-senderbrowser). |
| `Strg+Windows+F4` | Nächster Eintrag | Die Taste `F4` des Senderbrowsers, auch bei geschlossenem Fenster nutzbar: je nach laufender Wiedergabe nächster Sender, nächste Podcast-Folge, nächstes Hörbuch oder nächster Jukebox-Titel. |
| `Strg+Windows+Umschalt+F3` | Vorheriger Feed / Teil / Eintrag | Die Taste `Umschalt+F3` des Senderbrowsers, auch bei geschlossenem Fenster nutzbar: **Radio** — vorheriger Sender (wie `Strg+Windows+F3`); **Podcast** — vorheriger abonnierter Podcast; **Hörbuch** — vorheriger Teil des Buchs; **Jukebox** — vorheriger Jukebox-Eintrag (Datei oder Ordner). |
| `Strg+Windows+Umschalt+F4` | Nächster Feed / Teil / Eintrag | Die Taste `Umschalt+F4` des Senderbrowsers, auch bei geschlossenem Fenster nutzbar: je nach laufender Wiedergabe nächster Sender, nächster abonnierter Podcast, nächster Hörbuchteil oder nächster Jukebox-Eintrag. |
| `Strg+Windows+↑` | Lauter | Erhöht die Lautstärke um 5; Höchstwert 200. |
| `Strg+Windows+↓` | Leiser | Verringert die Lautstärke um 5; Mindestwert 0. |
| `Strg+Windows+V` | Zu den Favoriten / Medium herunterladen | Nimmt den laufenden Sender in die Favoritenliste auf oder lädt die laufende Podcast-Folge bzw. das laufende Hörbuch herunter. Sagt an, wenn der Sender bereits in der Liste steht oder das Medium schon heruntergeladen wurde. Bei einem laufenden Jukebox-Titel nicht anwendbar: freeAudio weist dann darauf hin, dass der Tastenbefehl nur für Sender, Podcasts oder Hörbücher gilt. |
| `Strg+Windows+Umschalt+K` | Schneller abspielen | Erhöht das Wiedergabetempo einer Podcast-Folge, eines Hörbuchs oder eines Jukebox-Titels um 0,1× (tonhöhenerhaltend). Bereich: 0,5× bis 2,0×. |
| `Strg+Windows+Umschalt+J` | Langsamer abspielen | Verringert das Wiedergabetempo einer Podcast-Folge, eines Hörbuchs oder eines Jukebox-Titels um 0,1×. |
| `Umschalt+Windows+K` | Tonhöhe anheben | Hebt die Tonhöhe einer Podcast-Folge, eines Hörbuchs oder eines Jukebox-Titels in Schritten von 1/8 Ganzton (0,25 Halbtöne) an, ohne das Tempo zu ändern. Bereich: −12,00 bis +12,00 Halbtöne. Siehe [Transponieren (Tonhöhe verschieben)](#transponieren-tonhöhe-verschieben). |
| `Umschalt+Windows+J` | Tonhöhe absenken | Senkt die Tonhöhe in Schritten von 1/8 Ganzton ab, ohne das Tempo zu ändern. |
| `Strg+Windows+F12` | Lesezeichen setzen | Setzt ein Lesezeichen an der aktuellen Wiedergabeposition eines Hörbuchteils, einer Podcast-Folge oder eines Jukebox-Titels. Bei Live-Radiosendern nicht verfügbar. Siehe [Lesezeichen](#lesezeichen). |
| `Strg+Windows+I` | Senderinfo | Sagt den Namen des laufenden Senders, der Podcast-Folge, des Hörbuchs oder des Jukebox-Titels an. Zweimal gedrückt, zeigt es Details wie Land, Genre und Bitrate in einem Dialog. Dreimal gedrückt, kopiert es die aktuellen Titelinfos (ICY-Metadaten) in die Zwischenablage, sofern vorhanden; liegen keine Metadaten vor, startet stattdessen die Musikerkennung über Shazam. Viermal gedrückt, erzwingt es die Musikerkennung — praktisch bei falschen ICY-Metadaten. Läuft gerade eine Aufnahme, wird auch deren Name angesagt; bei einer Aufnahme aller Titel ist das der Titel, der gerade aufgenommen wird. |
| `Strg+Windows+M` | Audio-Spiegelung | Gibt den laufenden Stream bzw. das laufende Medium zusätzlich auf einem weiteren Audiogerät aus. Erneut gedrückt, beendet es die Spiegelung. |
| `Strg+Windows+Umschalt+M` | Obligato-Modus (Hintergrundmusik) | Lässt einen ausgewählten Lieblingssender leise im Hintergrund laufen, mit eigenem Ausgabegerät und eigener Lautstärke, unabhängig vom Hauptmedium. Beim ersten Druck öffnet sich ein Dialog zur Wahl von Sender, Ausgabegerät und relativer Lautstärke. Erneut gedrückt, beendet es den Modus. |
| `Strg+Windows+E` | Aufnahme (sofort / Titel / alle Titel) | Einmal gedrückt, startet die Aufnahme des laufenden Senders; erneut gedrückt, beendet sie. **Zweimal** gedrückt, nimmt es den **aktuellen Titel** auf: Die Datei wird nach dem Titel benannt, und die Aufnahme endet von selbst beim Titelwechsel. **Dreimal** gedrückt, nimmt es **alle Titel** bis zum Stoppen auf: Jeder Titel landet in einer eigenen Datei. Zweimaliges Drücken während einer laufenden Titelaufnahme oder Aufnahme aller Titel beendet sie. Die Wiedergabe läuft in allen Aufnahmearten ununterbrochen weiter. Titelaufnahme und Aufnahme aller Titel funktionieren nur bei Sendern, die Titelangaben (ICY-Metadaten) im Stream mitsenden, und die Aufnahme aller Titel funktioniert nicht bei HLS-Sendern (`.m3u8`). Siehe [Aufnehmen](#aufnehmen). |
| `Strg+Windows+W` | Aufnahmeordner öffnen | Öffnet den Ordner mit den aufgenommenen Dateien im Explorer. |
| `Strg+Windows+J` | Timeshift zurück / in Podcast, Hörbuch und Jukebox zurückspringen | Beim Live-Radio: 15 Sekunden zurück. Der erste Druck aktiviert den Timeshift-Modus, jeder weitere geht 15 Sekunden weiter zurück, bis die in den freeAudio-Einstellungen festgelegte Puffergrenze erreicht ist. Setzt voraus, dass der Timeshift-Puffer in den Einstellungen aktiviert ist. Bei einer Podcast-Folge, einem Hörbuch oder einem Jukebox-Titel springt diese Taste stattdessen innerhalb der Datei, und zwar abgestuft nach Art des Drückens: **gedrückt gehalten** geht es pro Wiederholung 5 Sekunden zurück, genau wie bisher; ein **einzelner bewusster Tastendruck** springt 12 Sekunden zurück; **zwei Tastendrücke** kurz hintereinander 1 Minute; **drei oder mehr** 5 Minuten. Pro Tastenfolge erfolgt nur ein Sprung, dessen Weite sich aus der Zahl der Tastendrücke ergibt — sie addieren sich nicht. Funktioniert unabhängig von der Timeshift-Einstellung. |
| `Strg+Windows+K` | Timeshift vor / in Podcast, Hörbuch und Jukebox vorspringen | Beim Live-Radio: 15 Sekunden vor, solange die Wiedergabe zeitversetzt läuft. Ist das Live-Signal erreicht, kehrt die Wiedergabe automatisch dorthin zurück und die Taste bleibt wirkungslos, bis wieder zurückgespult wird. Bei einer Podcast-Folge, einem Hörbuch oder einem Jukebox-Titel springt sie innerhalb der Datei vorwärts, mit derselben Abstufung wie `Strg+Windows+J` (gehalten = 5 Sekunden pro Wiederholung; 1 Druck = 12 Sekunden; 2 Drücke = 1 Minute; ab 3 Drücken = 5 Minuten). Funktioniert unabhängig von der Timeshift-Einstellung. |
| `Strg+Windows+Alt+J` | Fein zurückspringen (1 Sekunde) | Springt genau 1 Sekunde zurück, für kleine Korrekturen. Bei einer Podcast-Folge, einem Hörbuch oder einem Jukebox-Titel geht es in der Datei 1 Sekunde zurück; beim Live-Radio 1 Sekunde zurück im Timeshift-Puffer (der Timeshift-Puffer muss aktiviert sein, und der erste Druck startet wie `Strg+Windows+J` den Timeshift-Modus). Siehe [Feines Springen (1 Sekunde)](#feines-springen-1-sekunde). |
| `Strg+Windows+Alt+K` | Fein vorspringen (1 Sekunde) | Springt genau 1 Sekunde vor. Bei einer Podcast-Folge, einem Hörbuch oder einem Jukebox-Titel geht es in der Datei 1 Sekunde vor; beim Live-Radio 1 Sekunde vor, solange die Wiedergabe zeitversetzt läuft. Siehe [Feines Springen (1 Sekunde)](#feines-springen-1-sekunde). |
| `Strg+Windows+G` | Zu einer Zeit springen | Öffnet bei einer Podcast-Folge, einem Hörbuchteil oder einem Jukebox-Titel ein kleines Dialogfeld, in dem Sie die Zielzeit eingeben: Stunden:Minuten:Sekunden (`1:02:03`), Minuten:Sekunden (`23:45`) oder nur Sekunden (`90`). Das Feld enthält zunächst die aktuelle Position, bereits markiert, sodass Sie sie einfach überschreiben können, und die Länge der Datei wird angezeigt, sofern bekannt. Die Schaltfläche **Zum Anfang springen** springt direkt an den Dateianfang. Mit `Eingabetaste` springen Sie; NVDA sagt die neue verstrichene und verbleibende Zeit an. Eine Zeit, die nicht verstanden wird oder am bzw. hinter dem Dateiende liegt, wird im Dialog erklärt und lässt sich korrigieren, ohne neu zu tippen. Beim Live-Radio nicht verfügbar. Siehe [Zu einer Zeit springen](#zu-einer-zeit-springen). |
| `Strg+Windows+T` | Timeshift-Puffer umschalten | Aktiviert oder deaktiviert den Timeshift-Puffer im laufenden Betrieb, entsprechend dem Kontrollfeld in den Einstellungen. Beim Deaktivieren kehrt eine zeitversetzte Wiedergabe sofort zum Live-Signal zurück und die Hintergrundaufzeichnung endet. Ohne Wirkung auf Podcasts, Hörbücher und Jukebox-Titel. |
| *(nicht belegt)* | Ausgabegerät wählen | Öffnet bei Bedarf eine Liste der verfügbaren Haupt-Ausgabegeräte. Die Liste erscheint nur, wenn BASS mehr als ein physisches Ausgabegerät erkennt. Ein Tastenbefehl lässt sich unter NVDA-Menü → Optionen → Tastenzuordnungen → freeAudio zuweisen. |
| *(nicht belegt)* | Befehlsebene umschalten | Schaltet die [Befehlsebene](#befehlsebene) ein oder aus. In der Ebene steuern einzelne Tasten wie `Z`, `X`, `C`, `V` und `B` die Wiedergabe. Ein Tastenbefehl lässt sich unter NVDA-Menü → Optionen → Tastenzuordnungen → freeAudio zuweisen. |
| *(nicht belegt)* | Meldungen stummschalten | Schaltet die Einstellung „Meldungen stummschalten“ im laufenden Betrieb um. Ein Tastenbefehl lässt sich unter NVDA-Menü → Optionen → Tastenzuordnungen → freeAudio zuweisen. |
| *(nicht belegt)* | Lieblingssender direkt starten | Jeder Sender der Favoritenliste erscheint als eigener Eintrag unter NVDA-Menü → Optionen → Tastenzuordnungen → **freeAudio-Sender**. Wird einem Sender dort ein Tastenbefehl zugewiesen, startet er von überall sofort, ohne dass der Browser geöffnet werden muss. |
| *(nicht belegt)* | Jukebox-Eintrag direkt starten | Jede Datei und jeder Ordner der Jukebox-Liste erscheint als eigener Eintrag unter NVDA-Menü → Optionen → Tastenzuordnungen → **freeAudio-Jukebox**. Siehe [Eigene Tastenbefehle für Jukebox-Einträge](#eigene-tastenbefehle-für-jukebox-einträge). |
| *(nicht belegt)* | Hörbuch direkt starten | Jedes Buch der Hörbuchbibliothek — ob von GETEM, LibriVox, Project Gutenberg oder Internet Archive — erscheint als eigener Eintrag unter NVDA-Menü → Optionen → Tastenzuordnungen → **freeAudio-Hörbücher**. Wird einem Buch ein beliebiger Tastenbefehl zugewiesen, setzt es von überall sofort fort, ohne dass der Browser geöffnet werden muss. Siehe [Eigene Tastenbefehle für Hörbücher](#eigene-tastenbefehle-für-hörbücher). |

`Strg+Windows+→` / `Strg+Windows+←` bewegen sich nur durch die Favoritenliste, nicht durch die Liste aller Sender — um durch die Liste zu gehen, aus der der aktuelle Sender gestartet wurde, dienen `Strg+Windows+F4` / `Strg+Windows+F3` (siehe unten). Liegt im Browserfenster der Fokus auf einer Liste, übernehmen die Pfeiltasten links und rechts dieselbe Aufgabe — siehe Tastenbefehle im Dialog.

### Elemente überspringen bei geschlossenem Senderbrowser

Im Senderbrowser tun `F3`, `F4`, `Umschalt+F3` und `Umschalt+F4` je nach aktiver Registerkarte Unterschiedliches. Die globalen Gegenstücke — `Strg+Windows+F3`, `Strg+Windows+F4`, `Strg+Windows+Umschalt+F3` und `Strg+Windows+Umschalt+F4` — funktionieren überall in Windows, ob das Fenster geöffnet ist oder nicht. Da es keine Registerkarte gibt, an der man sich orientieren könnte, entscheidet freeAudio danach, **was gerade wiedergegeben wird**:

| Wiedergabe | `Strg+Windows+F3` / `Strg+Windows+F4` | `Strg+Windows+Umschalt+F3` / `Strg+Windows+Umschalt+F4` |
|---|---|---|
| Radiosender | Vorheriger / nächster Sender in der Liste, aus der er zuletzt gestartet wurde (Ergebnisse unter „Alle Sender“ oder Favoriten); am Ende der Liste geht es von vorn los. Ist der Sender nicht in dieser Liste, wird die Favoritenliste verwendet. | Wie ohne `Umschalt`. |
| Podcast-Folge | Vorherige / nächste Folge desselben Feeds. | Vorheriger / nächster abonnierter Podcast. Da es keine Liste gibt, in der ein Feed markiert werden könnte, wird seine erste aufgeführte Folge abgespielt. |
| Hörbuch | Vorheriges / nächstes Buch der Bibliothek, fortgesetzt an der zuletzt gehörten Stelle. | Vorheriger / nächster Teil des aktuellen Buchs. |
| Jukebox-Titel | Vorheriger / nächster Titel des laufenden Ordners. | Vorheriger / nächster Eintrag der Jukebox-Liste; ein Ordner setzt dort fort, wo er zuletzt aufgehört hat. |

Das ist gut zu wissen:

- Läuft nichts, wird die Tastenkombination unverändert an Windows weitergereicht, genau wie bei `Strg+Windows+→` / `Strg+Windows+←`.
- Am Anfang bzw. Ende einer Liste (außer beim Radio, das von vorn beginnt) sagt NVDA „Bereits beim ersten …“ bzw. „Bereits beim letzten …“ an, und es ändert sich nichts. Ein Jukebox-Titel, der nicht als Teil eines Ordners gestartet wurde, hat keine Nachbarn und meldet dasselbe.
- **Der automatische Wechsel wird nicht unterbrochen.** Nach einem Sprung innerhalb eines Jukebox-Ordners oder eines Hörbuchs startet der nächste Titel bzw. Teil weiterhin von selbst, wenn der aktuelle endet — bei geöffnetem wie bei geschlossenem Senderbrowser. Ein Druck auf „Nächster“ beim letzten Titel eines Ordners setzt die gespeicherte Position des Ordners nicht zurück.
- **Mehrfaches Drücken einer Sprungtaste arbeitet Schritt für Schritt.** Jeder Tastendruck springt ein Element weiter als der vorherige, auch wenn dieses noch nicht zu spielen begonnen hat; nur das letzte wird abgespielt. Das gilt auch für einen Sprachbefehl oder ein Makro, das einen Befehl wiederholt, etwa „nächster Sender“ viermal.
- Die Folgenliste eines Podcasts wird nur für die laufende NVDA-Sitzung im Speicher gehalten. Ist sie noch nicht geladen — etwa direkt nach dem Start von NVDA —, bittet NVDA darum, den Senderbrowser zu öffnen und diesen Podcast einmal auszuwählen; danach funktionieren die Tasten auch bei geschlossenem Fenster.
- Ist der Senderbrowser geöffnet, aktualisiert ein per Tastatur übersprungenes Hörbuch auch das „Aktuelle Wiedergabe“ des Fensters (Buch und Teil), sodass dessen automatischer Wechsel an der richtigen Stelle weitermacht.

Wie jeder freeAudio-Befehl lassen sich auch diese unter NVDA-Menü → Optionen → Tastenzuordnungen → freeAudio neu belegen.

## Befehlsebene

Die Befehlsebene ist ein Tastaturmodus, in dem einfache Tasten ohne das Präfix `Strg+Windows` freeAudio von überall in Windows steuern. Sie ist fürs entspannte Zuhören gedacht: einmal einschalten und dann mit einzelnen Tasten bedienen, bis man fertig ist.

Die Ebene hat keinen Standardtastenbefehl. Weisen Sie dem Befehl **freeAudio-Befehlsebene ein- oder ausschalten** unter NVDA-Menü → Optionen → Tastenzuordnungen → freeAudio einen Tastenbefehl zu. NVDA gibt beim Start der Ebene einen aufsteigenden und beim Ende einen absteigenden Ton aus. Die Meldungen „Befehlsebene ein“ und „Befehlsebene aus“ folgen der Einstellung **Meldungen stummschalten**.

### Verhalten der Ebene

- **Die Ebene bleibt eingeschaltet**, solange Sie Wiedergabebefehle wie `Z`, `X`, `C`, `V`, die Pfeiltasten oder die Lautstärketasten verwenden; Sie können sie beliebig oft drücken.
- **Die Ebene schaltet sich selbst aus**, wenn ein Befehl ein neues Fenster, eine Auswahl oder einen Ordner öffnet, damit das neue Fenster die Tastatur ganz normal erhält. Das betrifft `R`, `F`, `L`, `O`, `U`, `W`, `G`, `Eingabetaste`, `F1`, `F9`, `F11`, `Strg+P`, `Strg+M` und `Umschalt+M`. Auch `Escape` schaltet sie aus.
- **Jede Taste, die die Ebene nicht verwendet,** schaltet die Ebene aus und tut dann das, was sie sonst tut: Ein Buchstabe wird getippt, `Alt+Tab` wechselt das Fenster, ein NVDA-Befehl wird ausgeführt und so weiter. Die Ebene verschluckt nie eine Taste.
- **Drei Dinge lassen die Ebene eingeschaltet:** Zusatztasten, die für sich allein gedrückt werden (damit `Umschalt+V` und ähnliche Kombinationen funktionieren), die Lautstärke- und Medientasten des Systems (Lauter, Leiser, Stumm, Wiedergabe/Pause, Stopp, Nächster und Vorheriger), die wie gewohnt arbeiten, sowie `NVDA+F12`, sodass Sie Uhrzeit und Datum hören können (zweimal drücken für das Datum), ohne die Ebene zu verlassen.
- **Der Tastenbefehl, den Sie der Ebene zugewiesen haben,** funktioniert immer, auch wenn es eine einfache Taste ist; so können Sie die Ebene damit wieder ausschalten.
- Solange die Eingabehilfe von NVDA eingeschaltet ist, wird die Ebene umgangen, sodass Sie Tasten wie gewohnt erkunden können.
- Alle `Nummernblock`-Tastenbefehle der Befehlsebene funktionieren gleich, ob Num Lock ein- oder ausgeschaltet ist. Die Tasten des Nummernblocks behalten ihre eigenen Befehle, auch wenn sie bei ausgeschaltetem Num Lock Navigationstasten wie `Pos1`, `Ende`, `Einfg` oder `Bild auf` senden. Die einzige Ausnahme ist die mit `Num Lock` gestartete Nummerneingabe, beschrieben unter [Einen Eintrag per Nummer abspielen](#einen-eintrag-per-nummer-abspielen).

### Transporttasten (im Winamp-Stil)

| Taste | Funktion |
|---|---|
| `Z` oder `Nummernblock 4` | Vorheriger Eintrag (wie `Strg+Windows+F3`) |
| `X` | Von vorn abspielen: Eine Podcast-Folge, ein Hörbuchteil oder ein Jukebox-Titel beginnt neu, ob laufend, pausiert oder gestoppt. Radio hat keinen Anfang: Es setzt eine Pause fort, startet nach einem Stopp den zuletzt gehörten Sender und sagt sonst „Die Wiedergabe läuft bereits“. |
| `C`, `Leertaste` oder `Nummernblock 0` | Pause / Fortsetzen (wie `Strg+Windows+P`) |
| `V` | Nur den laufenden Eintrag stoppen: Aufnahmen laufen weiter, es wird nichts gefragt und nichts angesagt, und die Liste der Wiedergabe bleibt erhalten. Siehe [Nach dem Stoppen mit V](#nach-dem-stoppen-mit-v). |
| `Umschalt+V` | Ausblenden und stoppen, wie `V`: Die Lautstärke sinkt in etwa zwei Sekunden auf null, die Wiedergabe stoppt, und die Lautstärke wird wiederhergestellt |
| `B` oder `Nummernblock 6` | Nächster Eintrag (wie `Strg+Windows+F4`) |
| `Nummernblock 1` / `Nummernblock 3` | 10 Einträge zurück / vor springen, innerhalb der laufenden Liste: Sender, Podcast-Folgen, Hörbücher oder Jukebox-Titel. Der Sprung endet beim ersten oder letzten Eintrag und sagt das an. |
| `←` / `→` | Zurück- / Vorspringen (wie `Strg+Windows+J` / `Strg+Windows+K`) |
| `Alt+←` / `Alt+→` oder `Nummernblock /` / `Nummernblock *` | Fein zurück- / vorspringen, 1 Sekunde |
| `Strg+←` / `Strg+→` | Vorheriger / nächster Eintrag (wie `F3` / `F4`) |
| `Umschalt+←` / `Umschalt+→` | Tonhöhe absenken / anheben (wie `Umschalt+Windows+J` / `Umschalt+Windows+K`) |
| `Bild auf` / `Bild ab` | Schneller / langsamer abspielen (wie `Strg+Windows+Umschalt+K` / `Strg+Windows+Umschalt+J`) |
| `↑` / `↓` oder `Nummernblock 8` / `Nummernblock 2` | Lauter / leiser |

### Nach dem Stoppen mit V

`V` und `Umschalt+V` stoppen nur das, was gerade läuft. Anders als `F8` (und `Strg+Windows+S`), die freeAudio vollständig stoppen, wegen aktiver Aufnahmen nachfragen und die Wiedergabeliste vergessen, lassen sie alles andere unverändert. Der gestoppte Eintrag bleibt der aktuelle: Der nächste Druck auf `X` spielt ihn von vorn, und `Z`, `B`, `S`, `D`, `Nummernblock 4` / `Nummernblock 6`, `Nummernblock 7` / `Nummernblock 9`, `F3` / `F4`, `Umschalt+F3` / `Umschalt+F4`, eingegebene Nummern, `Pos1` / `Ende` und `Alt+1` bis `Alt+5` arbeiten von ihm aus: Gestartet wird die vorherige oder nächste Folge, das Buch, der Teil, der Titel, der Feed oder der Sender. Das gilt, bis etwas anderes abgespielt wird.

Bei einem gestoppten Eintrag kann nicht gespult werden. Pause und Fortsetzen bleiben auf `C`, `Leertaste` und `Nummernblock 0`, die an der bisherigen Stelle weiterspielen.

### Einen Eintrag per Nummer abspielen

Geben Sie eine Nummer mit den Zifferntasten `1` bis `0` ein (die Reihe über den Buchstaben, nicht der Nummernblock). NVDA sagt jede Ziffer beim Tippen an; nach einer kurzen Pause wird der Eintrag mit dieser Nummer abgespielt, von 1 an gezählt. In welcher Liste gezählt wird, hängt von der laufenden Wiedergabe ab, genau wie bei `Nummernblock 1` / `Nummernblock 3`: **Radio** — die Senderliste, aus der gestartet wurde; **Podcast** — die Folge mit dieser Nummer, wie sie im Feed nummeriert ist (bei einem Feed ohne nummerierte Folgen die Position in der Liste); **Hörbuch** — die Bücher der Bibliothek; **Jukebox** — die Titel des Ordners. Läuft zum Beispiel ein Podcast, spielt die Eingabe von `1` `2` die Folge 12 ab. Eine nicht vorhandene Nummer wird angesagt („Kein Eintrag 12“, bei einem Podcast „Keine Folge 12“), und es ändert sich nichts. Halten Sie beim Eingeben einer Ziffer der Zifferreihe `Umschalt` gedrückt, oder tippen Sie `Umschalt` wie unten beschrieben an, um stattdessen einen Eintrag der Gruppenebene zu wählen: Läuft ein **Podcast**, ist es die Nummer eines abonnierten Podcasts, dessen erste aufgeführte Folge abgespielt wird; bei der **Jukebox** die Nummer eines Eintrags der Hauptliste der Jukebox (ein Ordner setzt dort fort, wo er zuletzt verlassen wurde); bei einem **Hörbuch** die Nummer eines Teils des laufenden Buchs. Das Radio kennt keine Gruppen, daher ändert `Umschalt` dort nichts. Es lassen sich bis zu fünf Ziffern eingeben, und wird die Ebene vor Ablauf der Pause ausgeschaltet, verfällt die Nummer.

**Eingabe über den Nummernblock:** Drücken Sie `Num Lock`, und NVDA sagt „Nummerneingabe“. Die Ziffern `Nummernblock 0` bis `Nummernblock 9` (`Einfg` zählt bei ausgeschaltetem Num Lock als 0) geben dann wie die Zifferreihe eine Nummer ein, bis die Nummer abgespielt wird. Erneutes `Num Lock`, `Escape` oder das Ausschalten der Ebene beendet die Eingabe ohne Wiedergabe; sie endet auch von selbst nach etwa vier Sekunden ohne Ziffer, sodass die Tasten nie als Zifferntasten hängen bleiben. Die Taste `Num Lock` erreicht Windows in der Ebene nicht, der tatsächliche Num-Lock-Zustand ändert sich also nicht, und die NVDA-Ansage „Num Lock ein / aus“ wird dort unterdrückt.

**Gruppennummern durch Antippen von Umschalt:** Während eine Nummer eingegeben wird, ob über Nummernblock oder Zifferreihe, wechselt das Drücken und Loslassen von `Umschalt` allein zwischen Eintrags- und Gruppennummer, mit einem kurzen Piepton (hoch für Gruppe, tief für Eintrag) und den Worten „Gruppennummer“ oder „Eintragsnummer“. `Umschalt` zusammen mit einer anderen Taste, etwa `Umschalt+4`, ist nur eine Zusatztaste und ändert nichts.

### Die Art des Eintrags wechseln mit Pos1 und Ende oder Nummernblock Minus und Plus

`Ende` / `Nummernblock Plus` und `Pos1` / `Nummernblock Minus` schalten vorwärts und rückwärts durch die Arten von Einträgen, die freeAudio abspielt: **Alle Sender**, **Favoriten**, **Podcasts**, **Hörbücher** und **Jukebox**, am Ende jeweils wieder von vorn. Jeder Schritt wird mit der Zahl der Einträge der Liste angesagt, zum Beispiel „Podcasts, 8 Einträge“ („Podcasts, 1 Eintrag“ bei nur einem). Das Überspringen einer Art spielt nichts ab: Etwa eine Sekunde nach dem letzten Druck startet die Art, bei der Sie angehalten haben. `Alt+1` bis `Alt+5` führen direkt zu einer dieser Arten, in derselben Reihenfolge: `Alt+1` Alle Sender, `Alt+2` Favoriten, `Alt+3` Podcasts, `Alt+4` Hörbücher und `Alt+5` Jukebox. Die Taste der bereits laufenden Art sagt nur die Zahl ihrer Einträge an. So wechseln Sie vom Radio zu einem Podcast oder Hörbuch, ohne den Senderbrowser zu öffnen, und alle anderen Tasten der Ebene (`Z`, `B`, `S`, `D`, die Zifferntasten, `Nummernblock 1` / `Nummernblock 3`) arbeiten dann mit der neuen Art.

- **Was startet:** der Eintrag dieser Art, den Sie in dieser NVDA-Sitzung zuletzt abgespielt haben. Gibt es keinen, der erste Eintrag ihrer Liste: der erste Sender der Senderliste des Senderbrowsers (zuvor im Fenster suchen, falls sie leer ist), der erste Favorit der aktuellen Kategorie, die erste aufgeführte Folge des ersten abonnierten Podcasts, das erste Hörbuch der Bibliothek oder der erste Jukebox-Eintrag. Podcast-Folgen, Hörbücher und Jukebox-Ordner setzen dort fort, wo Sie aufgehört haben, wie überall sonst. Ein abonnierter Podcast hat seine Folgen erst, nachdem er in dieser Sitzung abgerufen wurde (das Fenster erledigt das beim Öffnen der Registerkarte „Podcasts“); hat er noch keine, aktualisiert freeAudio ihn zuerst im Hintergrund („Feed wird aktualisiert: …“) und spielt dann ab. Dasselbe gilt für mit `Umschalt` eingegebene Nummern bei Podcasts.
- **Das Schalten beginnt beim laufenden Eintrag:** Läuft ein Favorit, führt `Ende` zu den Podcasts. Läuft nichts, führt `Ende` zu „Alle Sender“ und `Pos1` zur Jukebox.
- Wird die Ebene ausgeschaltet, bevor die Sekunde verstrichen ist, wird der Wechsel abgebrochen.

### Tasten aus dem Senderbrowser-Fenster

Dies sind die Entsprechungen der Senderbrowser-Tastenbefehle in der Befehlsebene. Ohne aktive Liste wirken sie auf das, was gerade läuft; bei Podcasts wechseln `Umschalt+F3` / `Umschalt+F4` und `Nummernblock 7` / `Nummernblock 9` den Feed und starten die erste Folge, wobei ein noch nicht geladener Feed bei Bedarf zuerst aktualisiert wird. Wurde das Fenster in dieser Sitzung noch nie geöffnet, bereitet freeAudio es im Hintergrund vor, ohne es anzuzeigen.

| Taste | Funktion |
|---|---|
| `F1` | Die Hilfe öffnen |
| `F2` | Ansagen, was gerade läuft |
| `F3` / `F4` | Vorheriger / nächster Eintrag |
| `Umschalt+F3` / `Umschalt+F4` | Vorheriger / nächster Feed, Teil oder Eintrag. Bei Podcasts wird die erste Folge des neuen Feeds gestartet; ist seine Folgenliste noch nicht geladen, wird er zuvor aktualisiert. |
| `F5` / `F6` | Leiser / lauter |
| `F7` | Pause / Fortsetzen |
| `F8` | freeAudio vollständig stoppen, wie `Strg+Windows+S` (mit `V` wird nur der laufende Eintrag gestoppt) |
| `Eingabetaste` oder `Nummernblock Eingabe` | Den Senderbrowser auf der Registerkarte der aktiven Liste öffnen: der mit `Pos1` / `Ende` oder `Alt+1` bis `Alt+5` gewählten Art, sonst der laufenden, sonst „Alle Sender“. Ist der laufende Eintrag in dieser Liste, erhält er den Fokus. |
| `F9` | Die Registerkarte „Favoriten“ öffnen (das Umbenennen eines Favoriten erfolgt im Fenster) |
| `F11` | Das Ausgabegerät wählen |
| `F12` | Ein Lesezeichen setzen |
| `Strg+E` | Den Equalizer ein- oder ausschalten |
| `Strg+P` | Eine Equalizer-Voreinstellung wählen |
| `Strg+1` bis `Strg+0` | Die zehn Audioeffekte umschalten, wie unter [Tastenbefehle für Effekte](#tastenbefehle-für-effekte) |

### Tasten zu den Strg+Windows-Tastenbefehlen

| Taste | Wie | Funktion |
|---|---|---|
| `R` | `Strg+Windows+R` | Den Senderbrowser öffnen |
| `F` | `Strg+Windows+F` | Die Registerkarte „Favoriten“ öffnen |
| `O` | `Strg+Windows+O` | Die Registerkarte „Podcasts“ öffnen |
| `L` | `Strg+Windows+L` | Die Registerkarte „Hörbücher“ öffnen |
| `U` | `Strg+Windows+U` | Die Registerkarte „Jukebox“ öffnen |
| `W` | `Strg+Windows+W` | Den Aufnahmeordner öffnen |
| `E` | `Strg+Windows+E` | Aufnahme |
| `T` | `Strg+Windows+T` | Den Timeshift-Puffer umschalten |
| `I` oder `Nummernblock 5` | `Strg+Windows+I` | Senderinfo; wiederholtes Drücken liefert dieselben Details sowie die Aktionen Kopieren und Erkennen |
| `P` | `Strg+Windows+P` | Pause / Fortsetzen |
| `G` | `Strg+Windows+G` | Zu einer Zeit springen |
| `J` / `K` | `Strg+Windows+J` / `K` | Zurück- / Vorspulen |
| `Alt+J` / `Alt+K` | `Strg+Windows+Alt+J` / `K` | Fein zurück- / vorspringen (1 Sekunde) |
| `Umschalt+J` / `Umschalt+K` | `Strg+Windows+Umschalt+J` / `K` | Langsamer / schneller abspielen |
| `Strg+J` / `Strg+K` | `Umschalt+Windows+J` / `K` | Tonhöhe absenken / anheben |
| `S` / `D` oder `Nummernblock 7` / `Nummernblock 9` | `Strg+Windows+Umschalt+F3` / `F4` | Vorheriger / nächster Feed, Teil oder Eintrag, wie `Umschalt+F3` / `Umschalt+F4` im Fenster |
| `Strg+Bild auf` / `Strg+Bild ab` | `Strg+Windows+Bild auf` / `Bild ab` | Vorherige / nächste Favoritenkategorie |

Wird `F2`, `I` / `Nummernblock 5` oder `P` zweimal hintereinander gedrückt, geschieht dasselbe wie beim Doppeldruck des normalen Tastenbefehls, und die Ebene schaltet sich beim zweiten Druck selbst aus. Ein dritter Druck innerhalb kurzer Zeit zählt noch zum selben Mehrfachdruck (zum Beispiel `Strg+Windows+P`, dreimal gedrückt).

### Weitere Tasten

| Taste | Funktion |
|---|---|
| `M` | Stummschalten / Ton wieder einschalten. Die gespeicherte Lautstärkeeinstellung bleibt unverändert. |
| `N` | Die Meldungen von freeAudio stummschalten / wieder einschalten (siehe [Meldungen stummschalten](#meldungen-stummschalten)) |
| `A` | Zu den Favoriten hinzufügen oder die laufende Podcast-Folge bzw. das laufende Hörbuch herunterladen (wie `Strg+Windows+V`) |
| `Q` | Die Musikerkennung über Shazam sofort starten, auch wenn der Sender Titelinfos mitsendet (wie viermaliges Drücken von `Strg+Windows+I`); siehe [Musikerkennung](#musikerkennung) |
| `Strg+M` | Audio-Spiegelung (wie `Strg+Windows+M`) |
| `Umschalt+M` | Obligato-Modus (wie `Strg+Windows+Umschalt+M`) |

## Senderbrowser

freeAudio ergänzt das Menü „Werkzeuge“ von NVDA außerdem um ein Untermenü **freeAudio**. Von dort lassen sich der Senderbrowser und die freeAudio-Einstellungen direkt öffnen.

Das mit `Strg+Windows+R` geöffnete Fenster enthält neun Registerkarten: Alle Sender, Favoriten, Aufnahme, Timer, Lieblingstitel, Podcasts, Hörbücher, Jukebox und Equalizer. Zwischen ihnen wird mit `Strg+Tabulator` oder mit `Alt+1` bis `Alt+9` gewechselt; die Tastenbefehle funktionieren auf jeder Registerkarte, auch auf dem Equalizer. Die Registerkarten „Podcasts“, „Hörbücher“ und „Jukebox“ lassen sich über die Einstellung **Module** abschalten (siehe [Einstellungen](#einstellungen)); abgeschaltete Registerkarten werden nicht angezeigt, und die darauffolgenden rücken um eine Nummer nach vorn.

Beim Öffnen der Registerkarte „Alle Sender“ werden automatisch die 1.000 am besten bewerteten Sender von Radio Browser geladen. Die Wahl eines Landes in der Auswahlliste zeigt die Sender dieses Landes. Eine Eingabe im Suchfeld durchsucht unmittelbar die gesamte Radio-Browser-Datenbank, und zwar Name, Land und Genre gleichzeitig.

Bei einer Suche werden die Treffer von Radio Browser um Sender von TuneIn und iHeartRadio ergänzt, sofern verfügbar. Diese externen Quellen werden im Hintergrund abgefragt und ihre Treffer automatisch in die Liste eingefügt — noch mehr Sender, ganz ohne zusätzlichen Handgriff.

Die Auswahlliste **Ausgabegerät** am unteren Rand des Browserfensters — außerhalb der Registerkarten — führt alle von BASS erkannten Audio-Ausgabegeräte auf. Die Wahl eines Geräts leitet den Ton sofort dorthin um und merkt sich die Entscheidung dauerhaft; in der nächsten Sitzung wird dasselbe Gerät wieder verwendet. Ist das gewählte Gerät nicht angeschlossen, weicht das Add-on automatisch auf den Systemstandard aus. Mit `F11` öffnet sich von überall im Senderbrowser eine einfachere Geräteauswahl bei Bedarf. Sie erscheint nicht von selbst und öffnet sich nur, wenn BASS mehr als ein physisches Ausgabegerät erkennt. Gibt es nur eines, ist keine Wahl nötig und freeAudio verwendet die Standardausgabe des Systems.

Die Regler **Lautstärke** (0–200) und **Effekte** im selben Bereich lassen sich bei geöffnetem Fenster jederzeit anpassen. Aus der Effektliste können Chorus, Kompressor, Verzerrung, Echo, Flanger, Gargle, Hall, Seltsam, EQ: Bassanhebung, EQ: Höhenanhebung und EQ: Stimmenanhebung gleichzeitig aktiviert werden; Änderungen greifen sofort im laufenden Stream. Jeder Effekt lässt sich außerdem mit `Strg+1` bis `Strg+0` direkt umschalten, ohne die Tastatur zu verlassen — siehe [Tastenbefehle für Effekte](#tastenbefehle-für-effekte).

Sobald ein oder mehrere EQ-Effekte aktiv sind, erscheint für jedes aktive Band ein **Verstärkungsregler**. Die Verstärkung reicht von −15 dB bis +15 dB; voreingestellt sind Bass +9 dB, Höhen +9 dB und Stimme +6 dB. Die Regler erscheinen nur für die gerade angehakten EQ-Bänder und verschwinden automatisch wieder, sobald ein EQ-Effekt abgewählt wird. Die Werte gelten global und stehen in der nächsten Sitzung wieder zur Verfügung.

Ebenfalls am unteren Fensterrand liegt die Schaltfläche **Wiedergabe/Pause**. Läuft kein Sender, startet sie den ausgewählten; läuft bereits einer, hält sie ihn an.

Die Schaltfläche **Senderliste aktualisieren** gleicht den lokalen Senderkatalog sofort mit der Radio-Browser-API ab, statt auf die regelmäßige Aktualisierung im Hintergrund zu warten. Während der Abgleich läuft, ist die Schaltfläche deaktiviert und NVDA meldet, dass eine Aktualisierung im Gange ist; ein erneuter Druck vor deren Ende führt zu einem entsprechenden Hinweis. Ist der Abgleich fertig, meldet NVDA die aktualisierte Senderliste, und die gerade angezeigten Suchergebnisse oder Länderlisten werden automatisch auf den neuen Stand gebracht.

Drücken Sie `Alt+Eingabetaste` auf einem Sender in der Liste (oder wählen Sie im Kontextmenü **Sender-Details**), um Angaben wie Land, Sprache, Genre, Format, Bitrate, Website und Stream-Adresse in einem eigenen Dialog anzuzeigen. Jedes Feld steht in einem eigenen, schreibgeschützten Textfeld; mit der Tabulatortaste geht es von Feld zu Feld, und die Schaltfläche **Alles in die Zwischenablage kopieren** übernimmt sämtliche Angaben auf einmal. Das funktioniert sowohl auf der Registerkarte „Alle Sender“ als auch bei den Favoriten. Der Dialog enthält außerdem das Feld **Jetzt läuft** mit dem Titel, den der Sender gerade ausstrahlt; läuft der Sender nicht, prüft freeAudio seinen Stream kurz im Hintergrund und füllt das Feld aus, sobald es eine Antwort hat.

### Kontextmenü für Sender

Ein Rechtsklick auf einen Sender in der Liste „Alle Sender“ oder „Favoriten“ — oder die Kontextmenütaste bzw. `Umschalt+F10` bei ausgewähltem Sender — öffnet ein Kontextmenü mit den wichtigsten Aktionen:

- **Sender-Details** — dasselbe wie `Alt+Eingabetaste` in der Senderliste, wie oben beschrieben.
- **Zu den Favoriten** *(Registerkarte „Alle Sender“)* / **Sender löschen** *(Registerkarte „Favoriten“)*.
- **Sender umbenennen** *(Registerkarte „Favoriten“)* — dasselbe wie `F9`.
- **Audioprofil für diesen Sender speichern** / **Audioprofil löschen** *(Registerkarte „Favoriten“)* — siehe [Audioprofil für einen Sender](#audioprofil-für-einen-sender).
- **Adresse testen** — prüft, ob der Stream des ausgewählten Senders gerade erreichbar ist, ohne die Wiedergabe zu starten, und sagt das Ergebnis an (erreichbar oder der Grund des Fehlschlags, etwa ein HTTP-Fehler oder eine Zeitüberschreitung im Netz).

Angeboten werden jeweils nur die Einträge, die zur aktuellen Registerkarte und zur Auswahl passen.

### Tastenbefehle im Dialog

Die folgenden Tasten wirken nur bei aktivem Senderbrowser-Fenster.

#### Funktionstasten

| Tastenbefehl | Funktion | Beschreibung |
|---|---|---|
| `F1` | Hilfe | Öffnet die Hilfedatei des Add-ons im Standardbrowser. Zuerst wird die Fassung für die aktive NVDA-Sprache gesucht; ist keine vorhanden, öffnet sich die Standardfassung. |
| `F2` | Was läuft gerade | Sagt den laufenden Sender und den Titelnamen an. Zweimal gedrückt, zeigt es Details wie Land, Genre und Bitrate in einem Dialog. Dreimal gedrückt, kopiert es die aktuellen Titelinfos (ICY-Metadaten) in die Zwischenablage, sofern vorhanden; liegen keine Metadaten vor, startet stattdessen die Musikerkennung über Shazam. Viermal gedrückt, erzwingt es die Musikerkennung — praktisch bei falschen ICY-Metadaten. Läuft gerade eine Aufnahme, wird auch deren Name angesagt. |
| `F3` | Vorheriger Eintrag | Auf den Registerkarten „Alle Sender“ und „Favoriten“: wechselt zum vorherigen Sender und startet ihn sofort. Auf der Registerkarte „Podcasts“: wechselt zur vorherigen Folge der Folgenliste und spielt sie ab. Auf der Registerkarte „Hörbücher“: wechselt zum vorherigen Buch und startet es. Auf der Registerkarte „Jukebox“: wechselt zum vorherigen Titel im ausgewählten Jukebox-Eintrag und spielt ihn ab. Auf der Registerkarte „Jukebox“ laufen die folgenden Titel eines Ordners weiterhin automatisch. Das globale Gegenstück ist `Strg+Windows+F3` — siehe [Elemente überspringen bei geschlossenem Senderbrowser](#elemente-überspringen-bei-geschlossenem-senderbrowser). |
| `F4` | Nächster Eintrag | Auf den Registerkarten „Alle Sender“ und „Favoriten“: wechselt zum nächsten Sender und startet ihn sofort. Auf der Registerkarte „Podcasts“: wechselt zur nächsten Folge und spielt sie ab. Auf der Registerkarte „Hörbücher“: wechselt zum nächsten Buch und startet es. Auf der Registerkarte „Jukebox“: wechselt zum nächsten Titel im ausgewählten Jukebox-Eintrag und spielt ihn ab. Auf der Registerkarte „Jukebox“ laufen die folgenden Titel eines Ordners weiterhin automatisch. Das globale Gegenstück ist `Strg+Windows+F4`. |
| `Umschalt+F3` | Vorheriger Feed / Teil / Eintrag | Auf der Registerkarte „Podcasts“: geht in der Aboliste einen Feed nach oben. Auf der Registerkarte „Hörbücher“: wechselt zum vorherigen Teil des laufenden Buchs. Auf der Registerkarte „Jukebox“: geht in der Hauptliste einen Jukebox-Eintrag (Datei oder Ordner) nach oben. Das globale Gegenstück ist `Strg+Windows+Umschalt+F3`, das den Eintrag zusätzlich abspielt. |
| `Umschalt+F4` | Nächster Feed / Teil / Eintrag | Auf der Registerkarte „Podcasts“: geht in der Aboliste einen Feed nach unten. Auf der Registerkarte „Hörbücher“: wechselt zum nächsten Teil des laufenden Buchs. Auf der Registerkarte „Jukebox“: geht in der Hauptliste einen Jukebox-Eintrag nach unten. Das globale Gegenstück ist `Strg+Windows+Umschalt+F4`, das den Eintrag zusätzlich abspielt. |
| `F5` | Leiser | Verringert die Lautstärke um 5 (Mindestwert 0). |
| `F6` | Lauter | Erhöht die Lautstärke um 5 (Höchstwert 200). |
| `F7` | Pause / Fortsetzen | Hält einen laufenden Sender an; setzt eine Pause fort, sofern ein Medium geladen ist. |
| `F8` | Stopp | Beendet den laufenden Sender vollständig und setzt den Player zurück. |
| `F9` | Umbenennen | Öffnet den Umbenennen-Dialog für den fokussierten Sender auf der Registerkarte „Favoriten“. |
| `F11` | Ausgabegerät wählen | Öffnet die Auswahl des Haupt-Ausgabegeräts, sofern BASS mehr als ein physisches Ausgabegerät erkennt. Das aktuelle Gerät ist vorausgewählt; die Eingabetaste übernimmt und speichert die Wahl. |
| `F12` | Lesezeichen setzen | Setzt ein Lesezeichen an der aktuellen Wiedergabeposition eines Hörbuchteils, einer Podcast-Folge oder eines Jukebox-Titels — die Entsprechung zu `Strg+Windows+F12` innerhalb des Fensters. Siehe [Lesezeichen](#lesezeichen). |

#### Tastenbefehle für Listen und Navigation

| Tastenbefehl | Funktion | Beschreibung |
|---|---|---|
| `→` | Nächster Eintrag / Vorspringen | In einer Senderliste („Alle Sender“ / „Favoriten“): wechselt zum nächsten Sender und spielt ihn sofort ab; am Ende der Liste geht es wieder von vorn los. In den Listen der Registerkarten „Podcasts“, „Hörbücher“ und „Jukebox“ (und in der Lesezeichenliste darunter): springt stattdessen vor, solange etwas geladen ist und läuft — wie der globale Befehl `Strg+Windows+K` (wie Antippen und Halten die Schrittweite ändern, steht unter [Details zur Podcast-Wiedergabe](#details-zur-podcast-wiedergabe)). Speziell in der Folgenliste der Podcasts: Ist noch nichts geladen, wechselt es ersatzweise zur nächsten Folge und spielt sie ab. |
| `←` | Vorheriger Eintrag / Zurückspringen | In einer Senderliste: wechselt zum vorherigen Sender und spielt ihn ab; am Anfang springt es ans Ende. In den Listen der Registerkarten „Podcasts“, „Hörbücher“ und „Jukebox“ (und in der Lesezeichenliste darunter): springt stattdessen zurück, solange etwas geladen ist und läuft — wie der globale Befehl `Strg+Windows+J`. In der Folgenliste der Podcasts: Ist noch nichts geladen, wechselt es ersatzweise zur vorherigen Folge und spielt sie ab. |
| `Umschalt+→` | Tonhöhe anheben | In den Listen der Registerkarten „Podcasts“, „Hörbücher“ und „Jukebox“ und deren Lesezeichenlisten: hebt die Tonhöhe der laufenden Wiedergabe um einen Schritt (0,25 Halbtöne) an, wie der globale Befehl `Umschalt+Windows+K`. |
| `Umschalt+←` | Tonhöhe absenken | In den Listen der Registerkarten „Podcasts“, „Hörbücher“ und „Jukebox“ und deren Lesezeichenlisten: senkt die Tonhöhe der laufenden Wiedergabe um einen Schritt (0,25 Halbtöne) ab, wie der globale Befehl `Umschalt+Windows+J`. |
| `Bild auf` | Schneller abspielen | In den Listen der Registerkarten „Podcasts“, „Hörbücher“ und „Jukebox“ und deren Lesezeichenlisten: erhöht das Wiedergabetempo, wie der globale Befehl `Strg+Windows+Umschalt+K`. |
| `Bild ab` | Langsamer abspielen | In den Listen der Registerkarten „Podcasts“, „Hörbücher“ und „Jukebox“ und deren Lesezeichenlisten: verringert das Wiedergabetempo, wie der globale Befehl `Strg+Windows+Umschalt+J`. |
| `Alt+→` | Fein vorspringen (1 Sekunde) | Auf jeder Registerkarte des Senderbrowsers, solange etwas geladen ist: springt genau 1 Sekunde vor, wie der globale Befehl `Strg+Windows+Alt+K`. Siehe [Feines Springen (1 Sekunde)](#feines-springen-1-sekunde). |
| `Alt+←` | Fein zurückspringen (1 Sekunde) | Auf jeder Registerkarte des Senderbrowsers, solange etwas geladen ist: springt genau 1 Sekunde zurück, wie der globale Befehl `Strg+Windows+Alt+J`. |
| `Strg+→` | Nächste Folge / nächstes Buch / nächster Titel | Auf der Registerkarte „Podcasts“: wechselt zur nächsten Folge und spielt sie ab. Auf der Registerkarte „Hörbücher“ (Fokus auf der Bibliotheksliste): wechselt zum nächsten Buch. Auf der Registerkarte „Jukebox“ (Fokus auf der Eintrags- oder der Titelliste): wechselt zum nächsten Titel im ausgewählten Jukebox-Eintrag und spielt ihn ab. |
| `Strg+←` | Vorherige Folge / vorheriges Buch / vorheriger Titel | Auf der Registerkarte „Podcasts“: wechselt zur vorherigen Folge und spielt sie ab. Auf der Registerkarte „Hörbücher“: wechselt zum vorherigen Buch. Auf der Registerkarte „Jukebox“: wechselt zum vorherigen Titel im ausgewählten Jukebox-Eintrag und spielt ihn ab. |
| `Eingabetaste` | Abspielen / Hinzufügen | In einer Sender- oder Folgenliste: startet den ausgewählten Eintrag sofort. In den Suchergebnissen der Registerkarte „Jukebox“: nimmt die ausgewählte Datei in die Jukebox auf. In der Eintrags- oder Titelliste der Registerkarte „Jukebox“: spielt den fokussierten Eintrag direkt ab. In den Listen Alle Sender und Favoriten gibt `Umschalt+Eingabetaste` den Titel an, den der markierte Sender gerade ausstrahlt, ohne die Wiedergabe zu starten. |
| `Leertaste` | Abspielen / Pause / Vorschau | Hält an, wenn etwas läuft; andernfalls startet es den ausgewählten Eintrag. In den Suchergebnissen der Registerkarte „Jukebox“: schaltet die Vorschau der ausgewählten Datei ein oder aus. In der Eintrags- oder Titelliste der Registerkarte „Jukebox“: hält an, wenn etwas läuft, andernfalls spielt es den fokussierten Eintrag ab. |
| `Strg+Tabulator` | Nächste Registerkarte | Wechselt zur nächsten Registerkarte (Alle Sender → Favoriten → Aufnahme → Timer → Lieblingstitel → Podcasts → Hörbücher → Jukebox → Equalizer). |
| `Strg+Umschalt+Tabulator` | Vorherige Registerkarte | Wechselt zur vorherigen Registerkarte. |
| `Escape` | Ausblenden | Blendet das Fenster aus; das Add-on spielt im Hintergrund weiter. |

#### Tastenbefehle für die Lautstärke

| Tastenbefehl | Funktion | Beschreibung |
|---|---|---|
| `Strg+↑` | Lauter | Erhöht die Lautstärke um 5. Wirkt nur bei geöffnetem Browserfenster. |
| `Strg+↓` | Leiser | Verringert die Lautstärke um 5. Wirkt nur bei geöffnetem Browserfenster. |

#### Tastenbefehle für Effekte

| Tastenbefehl | Funktion | Beschreibung |
|---|---|---|
| `Strg+1` | Chorus umschalten | Aktiviert oder deaktiviert den Chorus-Effekt und wendet ihn sofort auf den laufenden Stream an. |
| `Strg+2` | Kompressor umschalten | Aktiviert oder deaktiviert den Kompressor-Effekt und wendet ihn sofort auf den laufenden Stream an. |
| `Strg+3` | Verzerrung umschalten | Aktiviert oder deaktiviert den Verzerrungs-Effekt und wendet ihn sofort auf den laufenden Stream an. |
| `Strg+4` | Echo umschalten | Aktiviert oder deaktiviert den Echo-Effekt und wendet ihn sofort auf den laufenden Stream an. |
| `Strg+5` | Flanger umschalten | Aktiviert oder deaktiviert den Flanger-Effekt und wendet ihn sofort auf den laufenden Stream an. |
| `Strg+6` | Gargle umschalten | Aktiviert oder deaktiviert den Gargle-Effekt und wendet ihn sofort auf den laufenden Stream an. |
| `Strg+7` | Hall umschalten | Aktiviert oder deaktiviert den Hall-Effekt und wendet ihn sofort auf den laufenden Stream an. |
| `Strg+8` | EQ: Bassanhebung umschalten | Aktiviert oder deaktiviert das EQ-Band „Bassanhebung“ und wendet es sofort auf den laufenden Stream an. |
| `Strg+9` | EQ: Höhenanhebung umschalten | Aktiviert oder deaktiviert das EQ-Band „Höhenanhebung“ und wendet es sofort auf den laufenden Stream an. |
| `Strg+0` | EQ: Stimmenanhebung umschalten | Aktiviert oder deaktiviert das EQ-Band „Stimmenanhebung“ und wendet es sofort auf den laufenden Stream an. |

Jeder dieser Tastenbefehle entspricht dem An- oder Abwählen des zugehörigen Eintrags in der Liste **Effekte**: NVDA sagt an, ob der Effekt aktiviert oder deaktiviert wurde, die Änderung wird automatisch gespeichert, und der EQ-Verstärkungsregler für dieses Band erscheint bzw. verschwindet entsprechend.

#### Tastenbefehle für den Equalizer

| Tastenbefehl | Funktion | Beschreibung |
|---|---|---|
| `Strg+E` | Equalizer umschalten | Auf jeder Registerkarte: schaltet den Elfband-Equalizer ein oder aus, ohne die aktuelle Registerkarte zu verlassen. NVDA sagt an, ob er ein- oder ausgeschaltet wurde. |
| `Strg+P` | Voreinstellung wählen | Auf jeder Registerkarte: öffnet einen Dialog mit den Equalizer-Voreinstellungen. Die Wahl einer Voreinstellung wendet sie an, schaltet den Equalizer ein, falls er aus war, und sagt ihren Namen an. Siehe [Elfband-Equalizer](#elfband-equalizer). |
| `Strg+S` | Voreinstellung speichern | Auf der Registerkarte „Equalizer“: speichert die Regler in der ausgewählten Voreinstellung (bei ausgewähltem **Benutzerdefiniert** wie „Voreinstellung speichern unter“). |
| `Strg+Umschalt+S` | Voreinstellung speichern unter | Auf der Registerkarte „Equalizer“: fragt nach einem Namen und speichert die Regler als neue Voreinstellung. |

#### Tastenbefehle mit Alt

| Tastenbefehl | Funktion | Beschreibung |
|---|---|---|
| `Alt+R` | Zum Suchfeld | Setzt den Fokus in das Suchfeld. Durchsucht Radio Browser mit dem eingegebenen Text; Name, Land und Genre werden gleichzeitig berücksichtigt. |
| `Alt+V` | Favorit hinzufügen / entfernen | Nimmt den ausgewählten Sender in die Favoriten auf; steht er bereits dort, wird er entfernt. |
| `Alt+1` | Alle Sender | Wechselt zur Registerkarte „Alle Sender“. |
| `Alt+2` | Favoriten | Wechselt zur Registerkarte „Favoriten“. |
| `Alt+3` | Aufnahme | Wechselt zur Registerkarte „Aufnahme“. |
| `Alt+4` | Timer | Wechselt zur Registerkarte „Timer“. |
| `Alt+5` | Lieblingstitel | Wechselt zur Registerkarte „Lieblingstitel“. |
| `Alt+6` | Podcasts | Wechselt zur Registerkarte „Podcasts“. |
| `Alt+7` | Hörbücher | Wechselt zur Registerkarte „Hörbücher“. |
| `Alt+8` | Jukebox | Wechselt zur Registerkarte „Jukebox“, mit dem Fokus im Suchfeld für Datenträger. |
| `Alt+9` | Equalizer | Wechselt zur Registerkarte „Equalizer“. |
| `Alt+K` | Schließen | Schließt das Fenster; das Add-on spielt im Hintergrund weiter. |

## Favoriten

Die Favoritenliste ist eine persönliche, dauerhaft gespeicherte Sendersammlung. Zum Aufnehmen eines Senders diesen in der Liste auswählen und die Schaltfläche „Zu den Favoriten“ oder den Tastenbefehl `Alt+V` verwenden. Derselbe Tastenbefehl entfernt einen bereits vorhandenen Sender wieder, wenn er ausgewählt ist.

Favoriten lassen sich mit `Strg+Windows+→` und `Strg+Windows+←` abspielen; diese Tastenbefehle wirken auch bei geschlossenem Browserfenster.

Zum Löschen eines Senders aus der Favoritenliste diesen auswählen und die Schaltfläche **Sender löschen** oder die `Entf`-Taste verwenden. Danach rücken Fokus und Auswahl automatisch auf den nächsten Sender der Liste. War es der letzte Eintrag, geht der Fokus auf den vorherigen Sender. Ist die Liste anschließend leer, wandert der Fokus auf die Wiedergabe-Schaltfläche.

### Favoritenkategorien

**Alle** ist die dauerhafte Haupt-Favoritenliste. Neue Favoriten werden nur zu
Alle hinzugefügt. Verwenden Sie die Liste **Kategorie** und ihr Kontextmenü
(Menü-/Anwendungstaste, **Umschalt+F10** oder Rechtsklick) für Neu, Umbenennen,
Löschen, Kategorie nach oben verschieben und Kategorie nach unten verschieben.
Diese Aktionen haben keine eigenen Schaltflächen. Das Löschen einer Kategorie
löscht niemals ihre Sender. Ein Sender kann mehreren Kategorien angehören; jede
Kategorie behält ihre eigene Reihenfolge. Vorhandene Gruppenbezeichnungen bleiben
davon getrennt und werden nicht umgewandelt.

Drücken Sie bei Fokus in der Kategorieliste das **Komma**, um eine eigene Kategorie
aufzunehmen, wählen Sie mit den Pfeiltasten ihre neue Position, und drücken Sie
erneut das **Komma**, um sie an dieser Position abzulegen. Die Kategorie und ihr
gemerkter Senderzeiger bleiben während der Zielauswahl aktiv. Escape, das Verlassen
der Liste oder das Ablegen an derselben Position bricht das Verschieben ab. Alle
steht fest an erster Stelle und kann weder aufgenommen noch als Ablageziel verwendet
werden. Die Reihenfolge wird sofort gespeichert; die Kategoriezugehörigkeit und der
Senderzeiger jeder Kategorie bleiben unverändert.

Markieren Sie in der Senderliste Sender mit **`.`** und drücken Sie dann **Strg+C**.
Wählen Sie eine eigene Kategorie, kehren Sie zu ihrer Senderliste zurück und drücken
Sie **Strg+V**. Diese Vorgänge kopieren Verweise, keine Senderdatensätze; Duplikate
werden übersprungen. Ohne Markierungen kopiert Strg+C den fokussierten Sender. Das
Kontextmenü der Favoriten-Senderliste bietet dieselben Aktionen Kopieren/Einfügen,
einschließlich Einfügen in einer leeren eigenen Kategorie. Diese Aktionen haben keine
eigenen Schaltflächen. Der interne Kopierpuffer bleibt beim Ausblenden des Fensters
erhalten, nicht aber bei einem Neustart von NVDA. Die vorhandene Wiedergabe mit
Links/Rechts, Leertaste, Eingabetaste, Bereichsmarkierung sowie das Aufnehmen und
Ablegen per Komma zum Umsortieren bleiben verfügbar. In der Senderliste ordnet das
Komma nur die aktuelle Kategorie um. Entf in einer eigenen Kategorie entfernt nach
Bestätigung die Zugehörigkeit; Entf in Alle löscht nach Bestätigung den Favoriten und
entfernt seine Kategoriezugehörigkeiten.

**Strg+Windows+Bild auf / Bild ab** wechselt zwischen den Kategorien, einschließlich Alle.
Innerhalb der aktiven Favoritenseite aktualisiert dies die Liste und stellt ihren Zeiger
ohne Wiedergabe wieder her. Außerhalb davon wird der erste Sender abgespielt; eine
leere Kategorie lässt die Wiedergabe unverändert. Diese Tastenbefehle sagen nur den
Kategorienamen an. Beim direkten Durchsuchen der Kategorieliste werden ihr Name und
die Senderanzahl angesagt. **Strg+Windows+Links/Rechts** navigiert dann innerhalb der
ausgewählten Kategorie. Die Wiedergabenavigation synchronisiert die Auswahl in den
Favoriten, ohne den Tastaturfokus zu verschieben; ein Filter, der diesen Sender
ausblendet, wird aufgehoben. Der Dialog zum Speichern des Profils nennt den
ausgewählten Zielsender.

Nach dem Entfernen aus einer eigenen Kategorie bleibt der Fokus in der Senderliste,
und der nächste verbleibende Sender wird ausgewählt, bzw. der vorherige, falls es
keinen nächsten gibt. Beim Entfernen mehrerer Einträge und bei Filtern bleibt ein
verbleibender Zeigeranker erhalten. Wird die Kategorie leer, geht der Fokus wie bei
Alle auf Wiedergabe.

Beim ersten normalen Betreten der Liste in jeder Kategorie je wiederverwendetem Fenster
läuft die native NVDA-Listen- und Sendermeldung vor der kurzen Tastaturhilfe. Normale
Navigation, Aktualisierungen und wiederholte Rückkehr wiederholen die Hilfe nicht.
Drücken Sie **Pfeil auf** ohne Zusatztasten beim ersten Sender, um sie erneut
anzufordern, ohne die Auswahl zu verschieben. Pfeil auf an anderer Stelle behält das
native Verhalten bei. Die Hilfe in Alle lässt Einfügen aus, das dort nicht verfügbar
ist. Die Hilfe nutzt NVDA-Meldungen mit normaler Priorität nach der nativen
Elementfokus-Behandlung, ohne feste Zeitverzögerungen und ohne die Sendermeldung zu
ersetzen.

Die zuletzt gewählte Kategorie, alle Zeiger und beide Kategorie-/Mitgliederreihenfolgen
werden in `favoriteCategories.json` neben `freeAudio_favorites.json` gespeichert. Ihre
Wiederherstellung startet keine Wiedergabe. Die ursprüngliche Favoritendatei bleibt
abwärtskompatibel. Kategorien verweisen auf UUIDs, bei älteren Sendern ohne UUID auf
einen URL-Hash; wird eine solche alte URL geändert, müssen die Zugehörigkeiten unter
Umständen neu hinzugefügt werden. UUIDs müssen Sender eindeutig identifizieren, wie in
der bestehenden Favoriten-Architektur. Fehlende oder gelöschte Verweise werden
entfernt. Ungültige Kategorie-Metadaten fallen auf Alle zurück und werden vor dem
ersten Ersetzungsschreibvorgang gesichert. Sichern Sie **beide** Dateien: Die
vorhandenen JSON-/M3U-Exporte exportieren weiterhin Alle ohne Kategorie-Metadaten.
Ältere Add-on-Versionen ignorieren Kategorien. Benutzerdefinierte Kategorienamen
werden nicht übersetzt.

### Mehrere Einträge markieren und entfernen

Favoriten, Lieblingstitel, die Hörbuchbibliothek und die Jukebox-Liste erlauben es, mehrere Einträge zu markieren und in einem Schritt gemeinsam zu entfernen:

- **`.`** (Punkt) auf einem hervorgehobenen Eintrag markiert ihn oder hebt die Markierung auf. Favoritensender verwenden einmal die vorhandene übersetzte Meldung „Markiert: …“ bzw. „Markierung aufgehoben: …“, ohne zusätzliche Auswahlanzahl und ohne ein zweites künstliches Vorlesen der Zeile. Die Zeile eines markierten Eintrags trägt den Zusatz „(markiert)“, damit ihr Zustand auch beim Weiterblättern mit den Pfeiltasten erkennbar bleibt.
- **`Umschalt+Pos1`** markiert alle Einträge vom aktuellen bis zum ersten der Liste oder hebt ihre Markierung auf, **`Umschalt+Ende`** tut dasselbe bis zum letzten Eintrag. Ob der Bereich markiert oder entmarkiert wird, entscheidet der Zustand des aktuellen Eintrags, sodass sich der ganze Bereich in einem Schritt stets in dieselbe Richtung ändert. Anschließend springt der Fokus ans andere Ende des Bereichs, und NVDA sagt an, wie viele Einträge sich geändert haben.
- **`Entf`** entfernt alle markierten Einträge auf einmal. Ist nichts markiert, entfernt `Entf` wie bisher nur den gerade ausgewählten Eintrag.
- Das Kontextmenü jeder Liste (Rechtsklick, Kontextmenütaste oder `Umschalt+F10`) enthält einen Befehl **Markierte entfernen**, der dasselbe tut und nur aktiv ist, wenn mindestens ein Eintrag markiert ist.
- Bevor etwas gelöscht wird, nennt eine einzige Rückfrage die Zahl der Einträge, die entfernt werden sollen.

Markierungen gelten jeweils für eine Liste und verschwinden, sobald die Einträge entfernt (oder einzeln wieder entmarkiert) werden; zwischen zwei Sitzungen bleiben sie nicht erhalten.

Die Lesezeichenlisten der Registerkarten „Podcasts“, „Hörbücher“ und „Jukebox“ verwenden dasselbe Markieren mit `.`, und auf die markierten Lesezeichen wirken die Befehle **Markierte löschen**, **Zwischen markierten Lesezeichen wiederholen** und **Ausschnitt zwischen markierten Lesezeichen speichern** — siehe [Lesezeichen](#lesezeichen).

### Favoriten exportieren und importieren

Die Registerkarte „Favoriten“ enthält zwei Schaltflächen zum Sichern und Wiederherstellen der Senderliste:

**Favoriten exportieren…** — sichert die gesamte Favoritenliste in eine Datei. Im Speichern-Dialog stehen zwei Formate zur Wahl:

- **JSON** (`.json`) — eine vollständige Sicherung mit Sendernamen, Stream-Adressen und allen Metadaten. Empfohlen, um die Liste später wiederherzustellen oder auf einen anderen Rechner zu übertragen.
- **M3U-Wiedergabeliste** (`.m3u`) — ein gängiges Wiedergabelistenformat, das die meisten Medienplayer und Radio-Apps verstehen. M3U speichert allerdings nicht alle Metadaten, eine Wiederherstellung daraus fällt also weniger vollständig aus als aus einer JSON-Sicherung.

**Favoriten importieren…** — lädt Sender aus einer zuvor exportierten JSON- oder M3U-Datei. Nach der Dateiauswahl folgt die Frage, wie die Sender aufgenommen werden sollen:

- **Ja (Zusammenführen)** — ergänzt die vorhandene Liste um die importierten Sender, ohne bestehende Favoriten zu entfernen. Doppelte Sender werden nicht zweimal aufgenommen.
- **Nein (Ersetzen)** — leert die bisherige Favoritenliste vollständig und ersetzt sie durch den Inhalt der Datei.
- **Abbrechen** — kehrt ohne Änderungen zum Browser zurück.

Nach einem erfolgreichen Import werden die Favoritenliste, die Senderliste der geplanten Aufnahmen und die Senderliste der Timer automatisch aktualisiert.

### Favoriten in Gruppen ordnen

Favoriten können zu einem Ordner bzw. einer Gruppe gehören, die in der Liste als Zusatz „— Gruppe“ hinter dem Sendernamen erscheint (zum Beispiel „NPR Newscast — NPR“).

- **Import aus M3U** — ordnet die Datei die Sender über das Attribut `group-title` in Ordner (die Konvention von DVBViewer und den meisten anderen M3U-Editoren und -Playern), liest freeAudio es aus und behält die Gruppe jedes Senders beim Import bei. Ein erneuter Export der Favoriten als M3U schreibt dasselbe Attribut, sodass die Ordnerstruktur den Hin- und Rückweg durch freeAudio übersteht.
- **Gruppe von Hand zuweisen oder entfernen** — einen oder mehrere Favoriten mit `.` markieren (siehe [Mehrere Einträge markieren und entfernen](#mehrere-einträge-markieren-und-entfernen) weiter oben), dann im Kontextmenü (Kontextmenütaste / `Umschalt+F10`) **Einer Gruppe zuweisen…** wählen und einen Gruppennamen eintippen. Bleibt das Feld leer, werden die markierten Favoriten stattdessen aus ihrer Gruppe entfernt. Ist nichts markiert, gilt der Befehl für den gerade ausgewählten Favoriten.
- **Nach Gruppe filtern** — das Feld „Filter“ über der Favoritenliste berücksichtigt auch die Gruppennamen und nimmt mehrere Wörter an, von denen jedes ein anderes Feld treffen kann. Die Eingabe `Houston Classical` findet so etwa „Houston Public Media Classical“, obwohl genau diese Wortfolge nirgends vorkommt — „Houston“ passt zur Gruppe und „Classical“ zum Sendernamen.

### Reihenfolge der Favoriten ändern

Bei ausgewähltem Sender auf der Registerkarte „Favoriten“ mit `Komma` den Verschiebemodus starten — ein Signalton bestätigt das. Mit den Pfeiltasten zur Zielposition navigieren und erneut `Komma` drücken. Der Sender wird dort eingefügt und die neue Reihenfolge sofort gespeichert. Ein erneutes `Komma` an derselben Position bricht das Verschieben ab.

### Eigene Tastenbefehle für Lieblingssender

Jeder Sender der Favoritenliste ist im Dialog „Tastenzuordnungen“ von NVDA als eigener Eintrag hinterlegt, und zwar in der Kategorie **freeAudio-Sender**. Dort lässt sich jedem Sender ein beliebiger Tastenbefehl zuweisen, der dann von überall greift — das Browserfenster muss dafür nicht geöffnet werden.

So wird ein Tastenbefehl zugewiesen:

1. NVDA-Menü → Optionen → Tastenzuordnungen öffnen.
2. Die Kategorie **freeAudio-Sender** aufklappen.
3. Den Sender am Namen erkennen, auswählen und **Hinzufügen** wählen.
4. Die gewünschte Tastenkombination drücken und bestätigen.

Der Tastenbefehl startet den Sender sofort. Wird der Sender später aus den Favoriten entfernt, verschwindet auch sein Eintrag aus der Kategorie, und NVDA löst den zugewiesenen Tastenbefehl automatisch auf. Kommt ein neuer Sender in die Favoriten, erscheint er umgehend in der Kategorie — der Dialog „Tastenzuordnungen“ muss dafür nicht neu geöffnet werden.

### Einen eigenen Sender hinzufügen

Für einen Sender, den es bei Radio Browser nicht gibt, dient die Schaltfläche „Eigenen Sender hinzufügen“. Im daraufhin erscheinenden Dialog werden Sendername und Stream-Adresse eingetragen; der Sender landet direkt in den Favoriten. Eigene Sender lassen sich wie alle anderen Favoriten abspielen und umsortieren.

In diesem Dialog stehen zwei weitere Schaltflächen bereit:

- **Adresse testen** — prüft die eingetragene Stream-Adresse noch vor dem Hinzufügen und sagt an, ob sie erreichbar ist. Praktisch, um einen Tippfehler oder einen toten Link zu bemerken, bevor er in der Favoritenliste landet.
- **Zum Verzeichnis von Radio Browser hinzufügen…** — öffnet die [Eintragsseite von Radio Browser](https://www.radio-browser.info/add) im Standardbrowser, damit der geprüfte Sender auch der übrigen Radio-Browser-Community zugutekommt. Was das Formular abfragt, steht oben unter [Einen Sender bei Radio Browser eintragen](#einen-sender-bei-radio-browser-eintragen).

### Audioprofil für einen Sender

**Audioprofil für diesen Sender speichern** erkennt den ausgewählten Zielsender
und bietet sechs Auswahlmöglichkeiten, die jeweils unabhängig zusammengeführt werden:

| Auswahl | Aktualisierte Einstellungen |
| --- | --- |
| Nur Lautstärke | Wiedergabelautstärke |
| Nur Effekte | Aktive Effekte und ihre Anhebungsparameter |
| Lautstärke und Effekte | Beides oben Genannte |
| Nur Equalizer | Grafischer EQ Ein/Aus und alle elf Bandverstärkungen |
| Lautstärke und Equalizer | Lautstärke und grafischer EQ |
| Lautstärke, Equalizer und Effekte | Alle drei Gruppen |

Nicht ausgewählte Gruppen und unbekannte ältere Felder bleiben erhalten. Beim
Senderwechsel nutzen fehlende Gruppen die globale Konfiguration statt der
Überschreibungen des vorherigen Senders. Das Anwenden eines Profils aktualisiert
den Player und die angezeigten Werte, ohne diese Werte in die globale Konfiguration
zu schreiben. Ein Sender hat ein einziges Profil, das für Alle und jede eigene
Kategorie gilt. Andere Medien behalten ihre Geschwindigkeits- und Transponierungswahl.

Die älteren Felder `volume`, `fx` und `eq_gains` werden weiterhin ohne zerstörerische
Migration geladen. Die alten `eq_gains` sind Parameter der Effekte Bass-, Höhen- und
Stimmenanhebung, **nicht** die elf grafischen Bänder; sie bleiben bei den Effekten.
Das neue `graphic_eq` speichert `enabled` und elf geordnete `gains`. Ein älteres
Profil ohne dieses Feld nutzt den globalen grafischen EQ. Ältere Add-on-Versionen
ohne grafischen EQ je Sender ignorieren das Feld, behalten aber die ursprünglichen
Profilfelder bei. Zehnband-Profilleser verstehen Profile mit elf Verstärkungswerten
nicht und greifen auf den globalen EQ zurück. Sichern Sie Senderprofile, bevor Sie
sie überschreiben, falls Sie zu einer älteren Version zurückkehren könnten. Vorhandene
Profile mit neun oder zehn Verstärkungswerten werden mit flachen neuen Bändern
geladen, ohne dass die gespeicherten Daten neu geschrieben werden.

Manuelle EQ-Bedienelemente aktualisieren wie bisher die entsprechenden globalen
Vorgaben, behalten dabei aber die anderen aktuell angezeigten Senderbänder bei. Die
Schaltfläche „Speichern“ der EQ-Seite sichert die gesamte angezeigte Kurve als
globale Konfiguration, nicht als Senderprofil. „Audioprofil speichern“ übernimmt die
aktuellen Player-Einstellungen. **Audioprofil löschen** entfernt das gesamte
Senderprofil; die nächste Wiedergabe nutzt die globalen Vorgaben. Es gibt keinen
eigenen Befehl, um nur eine Gruppe zu löschen. Beide Profilschaltflächen erfordern
einen ausgewählten Favoritensender.

Kann die Hauptdatei der Favoriten nicht geladen werden, bleiben die Kategorieverweise erhalten, und die Datei wird für diese Sitzung vor Schreibzugriffen geschützt. Prüfen Sie das NVDA-Protokoll, stellen Sie die Datei wieder her oder reparieren Sie sie, und starten Sie NVDA neu, bevor Sie Favoriten erneut speichern. UTF-8-Favoritendateien mit BOM werden akzeptiert.

## Elfband-Equalizer

Die Registerkarte **Equalizer** ist die letzte Registerkarte im Senderbrowser (`Alt+9`, wenn alle Module aktiviert sind). Mit **Equalizer Ein/Aus** wird er ein- oder ausgeschaltet. Beim Ausschalten bleiben Ihre Bandeinstellungen erhalten. `Strg+E` tut auf jeder Registerkarte dasselbe.

Die elf Schieberegler steuern **32, 64, 125, 250, 500, 1000, 2000, 4000, 8000, 12000 und 16000 Hz** von **−20 bis +20 dB** in 1-dB-Schritten. Mit Tab und Umschalt+Tab erreichen Sie einen Regler und stellen ihn dann wie die Sprachregler von NVDA ein: `↑` und `Bild auf` erhöhen den Wert, `↓` und `Bild ab` verringern ihn, `Bild auf` und `Bild ab` ändern ihn jeweils um 3 dB, und `Pos1` und `Ende` springen zum höchsten bzw. niedrigsten Wert. NVDA sagt die Frequenz an, wenn ein Band den Fokus erhält, auch bei der Navigation mit Tab. Pfeiltasten-Änderungen sagen über den nativen barrierefreien Schieberegler nur den vorzeichenbehafteten Wert in dB an, ohne eine zweite eingereihte Meldung. Änderungen wirken sich während der Wiedergabe sofort aus.

Die Liste **Voreinstellung** steht zwischen dem Kontrollkästchen und den Reglern. Die Wahl einer Voreinstellung setzt alle elf Regler auf ihre Kurve und schaltet den Equalizer ein, falls er aus war. Die eingebauten Voreinstellungen sind Linear, Klassik, Club, Dance, Bassanhebung, Höhenanhebung, Kopfhörer, Live, Party, Pop, Reggae, Rock, Ska, Sanft, Techno und Gesprochenes Wort (weniger Dröhnen und klarere Stimmen, praktisch für Podcasts und Hörbücher), gefolgt von Voreinstellungen, die Sie selbst hinzufügen. Sie sind Ausgangspunkte: Die eingebauten Kurven sind moderat, und kein Band liegt über +9 dB. **Benutzerdefiniert** bedeutet, dass die Regler zu keiner Voreinstellung gehören; ihre erneute Wahl bringt Ihre zuletzt von Hand erstellte Kurve zurück. Wird ein Regler bewegt, während eine Voreinstellung ausgewählt ist, bleibt sie ausgewählt und wird mit „(geändert)“ gekennzeichnet, bis Sie sie speichern oder eine andere wählen. Mit **Linear** setzen Sie alle elf Bänder auf 0 dB zurück.

Voreinstellungen lassen sich bearbeiten, löschen und hinzufügen:

- **`Strg+S`** speichert die Regler in der ausgewählten Voreinstellung, auch in eingebauten. Bei ausgewähltem **Benutzerdefiniert** funktioniert es wie „Voreinstellung speichern unter“.
- **`Strg+Umschalt+S`** fragt nach einem Namen und speichert die Regler als neue Voreinstellung. Ist der Name schon vergeben, werden Sie vor dem Ersetzen gefragt.
- Das Kontextmenü der Voreinstellungsliste (Kontextmenütaste, `Umschalt+F10` oder Rechtsklick) bietet **Voreinstellung speichern**, **Voreinstellung speichern unter**, **Voreinstellung löschen** und **Standard-Voreinstellungen wiederherstellen**. Löschen entfernt die ausgewählte Voreinstellung nach Bestätigung, auch eingebaute. Das Wiederherstellen der Standard-Voreinstellungen bringt gelöschte eingebaute Voreinstellungen zurück und verwirft Ihre Änderungen daran; selbst angelegte Voreinstellungen bleiben erhalten.
- Ihre Änderungen werden in `freeAudio_eq_presets.json` im Konfigurationsordner von NVDA gespeichert. Eingebaute Voreinstellungen, die Sie nie geändert haben, können daher weiterhin durch Add-on-Updates verbessert werden.
- Eine Voreinstellung füllt nur die Regler. Um eine Kurve für einen bestimmten Sender zu behalten, speichern Sie sie im Audioprofil des Senders (siehe [Audioprofil für einen Sender](#audioprofil-für-einen-sender)).

`Strg+E` (Equalizer ein/aus) und `Strg+P` (Voreinstellung in einem Dialog wählen) funktionieren auf jeder Registerkarte des Senderbrowsers, sodass Sie Voreinstellungen wechseln können, ohne die Registerkarte zu verlassen.

Die Reglerwerte werden beim Ändern angewendet und in die Konfiguration von NVDA geschrieben; beim Start von NVDA werden sie wiederhergestellt. Der Equalizer liefert globale Vorgaben für alle Sender und anderen Medien; ein Element mit gespeichertem Grafik-EQ-Profil überschreibt diese Vorgaben. Das Bearbeiten oder Umschalten der Kurve eines geladenen Senders behält dessen andere Bänder bei. Vorhandene Verstärkungseinstellungen behalten ihre Bandpositionen, einschließlich 16000 Hz. Die alte 62-Hz-Verstärkung steuert nun 64 Hz. Das neue 32-Hz-Band beginnt bei 0 dB; ältere Neunband-Einstellungen erhalten zusätzlich ein flaches 12000-Hz-Band.

Stehen alle Bänder auf 0 dB, bleibt die ursprüngliche Lautstärke erhalten. Jeder Regler stellt seinen Peaking-Filter ein, ohne die Gesamtlautstärke automatisch zu ändern. Wiedergabeströme und DSP-Callbacks arbeiten mit 32-Bit-Float und behalten EQ-Werte über Vollaussteuerung bis zur abschließenden Kanallautstärke-Mischung bei. Eine geringere Wiedergabelautstärke verhindert daher vermeidbares internes PCM16-Übersteuern; ausreichend große Anhebungen können die endgültige Ausgabe dennoch übersteuern. Es gibt keinen festen Vorverstärker, keine automatische Normalisierung und keinen neuen Limiter. „Seltsam“ behält seine ursprüngliche Übertragung im PCM16-Bereich durch eine ausdrückliche Umwandlung in Float-Puffer bei.

Um den Equalizer bei geschlossenem Browser umzuschalten, weisen Sie im NVDA-Menü → Optionen → Tastenzuordnungen → **freeAudio** dem Befehl **Equalizer ein- oder ausschalten** eine Geste zu. Dieser Befehl hat keine Standardgeste. Die vorhandenen Effekte Bass-, Höhen- und Stimmenanhebung bleiben neben dem Elfband-Equalizer verfügbar.

## Effekt „Seltsam“

**Seltsam** erscheint in der Effektliste des Senderbrowsers und in den freeAudio-Einstellungen direkt nach **Reverb**. Aktivieren oder deaktivieren Sie das Kontrollkästchen, um seinen gleichgerichteten, nichtlinearen Klang ein- oder auszuschalten. Er lässt sich mit dem Equalizer und anderen Effekten kombinieren.

Um seinen Zustand für einen Lieblingssender zu speichern, verwenden Sie **Audioprofil speichern** und wählen **Nur Effekte** oder **Lautstärke und Effekte**. Der gespeicherte Ein/Aus-Zustand wird zusammen mit den anderen Effekten des Senders wiederhergestellt. Sender ohne Profil verwenden die globalen Effekteinstellungen. **Seltsam ein- oder ausschalten** steht auch im Dialog „Tastenzuordnungen“ von NVDA unter **freeAudio** bereit, ohne Standardgeste.

## Musikerkennung

Dreimaliges Drücken von `Strg+Windows+I` startet die Musikerkennung über Shazam für den laufenden Stream. Sie beginnt nur, wenn keine ICY-Metadaten vorliegen (also keine vom Sender mitgesendeten Titelinfos); liegen welche vor, werden sie stattdessen in die Zwischenablage kopiert. Viermaliges Drücken von `Strg+Windows+I` erzwingt die Erkennung auch dann, wenn der Sender Metadaten schickt — hilfreich, wenn diese falsch sind.

Der Ablauf: Aus dem Stream wird mit ffmpeg eine kurze Hörprobe entnommen (ffmpeg gibt sich dabei wie ein Medienplayer zu erkennen, damit auch Sender antworten, die unbekannte Programme abweisen), darauf der Fingerabdruck-Algorithmus von Shazam angewendet und das Ergebnis an die Shazam-Server geschickt. Gelingt die Erkennung, sagt NVDA Titel, Interpret, Album und Erscheinungsjahr an und kopiert alles automatisch in die Zwischenablage. Ist die Option **Lieblingstitel in einer Textdatei speichern** aktiv, wird das Ergebnis zusätzlich an `likedSongs.txt` angehängt.

Die Erkennung nimmt die Probe von dem Audio, das Sie tatsächlich hören. Haben Sie einen Live-Sender per Zeitversatz zurückgespult, stammt die Probe von der Stelle, die Sie hören, und nicht vom Live-Rand; bei Podcast-Folgen, Hörbüchern und Jukebox-Titeln stammt sie von der aktuellen Wiedergabeposition.

Kann ffmpeg den Stream nicht direkt lesen — etwa weil der Sender die Verbindung abweist oder weil die Stream-Adresse auf `.nsv` endet (typisch für SHOUTcast-Server), wodurch ffmpeg das Audioformat falsch erkennt —, nimmt freeAudio selbst eine kurze Hörprobe aus dem Stream auf und lässt ffmpeg stattdessen diese Datei auswerten. Das geschieht von selbst; eine Einstellung dafür gibt es nicht.

**Akustische Rückmeldung:** Zwei aufsteigende Töne kündigen den Start der Erkennung an, zwei absteigende deren Ende. Während des Vorgangs erklingt alle 2 Sekunden ein kurzer Ton.

**Voraussetzung:** ffmpeg.exe wird benötigt. Liegt eine ffmpeg.exe im Add-on-Ordner, wird sie automatisch verwendet; an anderer Stelle lässt sich der Pfad in den Einstellungen angeben. ffmpeg gibt es bei [ffmpeg.org](https://ffmpeg.org/download.html).

**Hinweis zu Sendern mit eingeblendeter Werbung:** Manche Sender spielen jeder neu aufgebauten Verbindung zu ihrem Stream zunächst einen kurzen Werbespot vor, unabhängig vom laufenden Programm. Die Erkennung umgeht das, indem sie die bereits bestehende Hintergrundverbindung von freeAudio nutzt (dieselbe wie bei [Timeshift (Live-Radio zurückspulen)](#timeshift-live-radio-zurückspulen)), statt eine neue zu öffnen — erkannt wird also das tatsächlich laufende Programm und nicht die Werbung. Das geschieht von selbst und muss nicht eingerichtet werden.

## Audio-Spiegelung

Der Tastenbefehl `Strg+Windows+M` gibt den laufenden Stream zusätzlich auf einem zweiten Audiogerät aus. Das ist praktisch, um gleichzeitig auf zwei Geräten zu hören, etwa über Lautsprecher und Kopfhörer.

Beim ersten Druck erscheint ein Auswahldialog mit den verfügbaren Ausgabegeräten. Nach der Wahl beginnt die Spiegelung, die Hauptwiedergabe läuft ununterbrochen weiter. Ein erneuter Druck beendet die Spiegelung.

**Typische Einsatzfälle:**

- **Lautsprecher + Kopfhörer** — Ein Gast hört dieselbe Sendung über Kopfhörer mit, während der Ton weiterhin auch aus den Computerlautsprechern kommt.
- **Aufnahmeaufbau** — Die Hauptausgabe geht auf die Lautsprecher, die zweite auf einen externen Rekorder oder ein Audiointerface zur separaten Aufzeichnung.
- **Mehrere Räume** — Gleichzeitige Ausgabe über einen Bluetooth-Lautsprecher und den eingebauten Lautsprecher; zusätzliche Software, um den Ton in einen anderen Raum zu bringen, ist nicht nötig.
- **Fernüberwachung** — Bei Bildschirmfreigabe oder Remotedesktop hören beide Seiten denselben Stream gleichzeitig.

## Obligato-Modus

Der Tastenbefehl `Strg+Windows+Umschalt+M` lässt einen Lieblingssender leise im Hintergrund laufen, und zwar über eine vom Hauptplayer völlig getrennte Audio-Engine — wie eine sanfte musikalische Kulisse unter allem, was gerade sonst geschieht.

Beim ersten Druck öffnet sich ein Dialog mit drei Bedienelementen:

- **Hintergrundsender** — eine Liste der Lieblingssender zur Wahl desjenigen, der im Hintergrund laufen soll. Mindestens ein Favorit muss vorhanden sein; ist die Favoritenliste leer, weist freeAudio darauf hin, zuerst einen Sender aufzunehmen (`Strg+Windows+V` bei laufendem Sender).
- **Audioausgabe** — über welches Gerät der Hintergrundsender läuft: **Wie die Hauptausgabe** (Voreinstellung), **Systemstandard** oder ein beliebiges von freeAudio erkanntes Gerät.
- **Hintergrund-Lautstärke** — wie laut der Hintergrundsender spielt, angegeben als Anteil der aktuellen Lautstärke des Hauptplayers (25 %, 50 %, 75 %, 100 %, 125 % oder 150 %). Die getroffene Wahl bleibt für das nächste Mal erhalten.

Einmal gestartet, läuft der Hintergrundsender unabhängig vom Hauptplayer weiter — ein Wechsel von Sender, Podcast oder Hörbuch im Hauptplayer oder dessen vollständiger Stopp unterbricht den Obligato-Modus nicht. Zwei Dinge bleiben automatisch mit dem Hauptplayer verknüpft:

- **Lautstärke** — die Hintergrundlautstärke bleibt fortlaufend beim gewählten Anteil der jeweils aktuellen Hauptlautstärke; lauter oder leiser stellen (`Strg+Windows+↑`/`↓`) verschiebt die Hintergrundmusik also im gleichen Maß.
- **Pause** — eine Pause im Hauptplayer (`Strg+Windows+P`) hält auch den Hintergrundsender an, das Fortsetzen startet ihn wieder. Ein vollständiger Stopp des Hauptplayers gilt nicht als Pause, der Hintergrundsender läuft dabei weiter.

Ein erneutes `Strg+Windows+Umschalt+M` beendet den Obligato-Modus jederzeit.

## Aufnehmen

Aufnahmen landen standardmäßig in `Dokumente\freeAudio Recordings\`. Der Dateiname enthält den Sendernamen (bei den Titelaufnahmen den Titel) und die Startzeit der Aufnahme. Der Aufnahmeordner lässt sich jederzeit unter NVDA-Menü → Optionen → Einstellungen → freeAudio → **Aufnahmeordner** ändern.

Die Einstellung **Ausgabeformat der Aufnahme** bestimmt, wie fertige Aufnahmen gespeichert werden:

- **Originalformat des Streams** schreibt den Stream genau so, wie er ankommt. Eine HLS-Übertragung ergibt damit unter Umständen eine `.ts`-Datei.
- **Nur Audio, Original-Codec** entfernt die Video- bzw. Containerschicht, ohne das Audio neu zu codieren. AAC-Audio aus einer HLS-`.ts`-Aufnahme landet so in der Regel als `.m4a` — in Sendequalität.
- **MP3** wandelt das Audio nach der Aufnahme mit der gewählten Bitrate um. Dafür dient die mit freeAudio gelieferte `ffmpeg.exe`; die Umwandlung läuft im Hintergrund, damit NVDA reaktionsfähig bleibt. Schlägt sie fehl, bleibt die Originalaufnahme erhalten.

**Sofortaufnahme:** Bei laufendem Sender einmal `Strg+Windows+E` drücken. Ein erneuter Druck beendet die Aufnahme. Die Wiedergabe läuft durchgehend weiter.

**Titelaufnahme (aktueller Titel):** Bei einem Sender mit ICY-Metadaten **zweimal** kurz hintereinander `Strg+Windows+E` drücken. Die Aufnahme startet einen Moment nach dem zweiten Druck — freeAudio wartet kurz, falls noch ein dritter folgt — und trägt den Namen des laufenden Titels. Meldet der Sender den nächsten Titel, endet die Aufnahme an dieser Stelle, und NVDA sagt den gespeicherten Dateinamen an. Soll sie vorher enden, genügt erneutes zweimaliges `Strg+Windows+E`. Sendet der Sender keine ICY-Metadaten, ist die Titelaufnahme nicht möglich und NVDA weist darauf hin.

**Alle Titel aufnehmen:** **Dreimal** kurz hintereinander `Strg+Windows+E` drücken, um jeden Titel des Senders bis zum Stoppen aufzunehmen. freeAudio hält dabei eine einzige Verbindung offen und beginnt bei jedem Titelwechsel eine neue Datei, sodass zwischen den Titeln nichts verloren geht. Jeder Titel wird als eigene Datei gespeichert, benannt nach dem Titel und seiner Startzeit. Zu Beginn sagt NVDA an, dass alle Titel aufgenommen werden, und nennt den aktuellen Titel. Zum Beenden zweimal `Strg+Windows+E` drücken; NVDA sagt an, wie viele Titel gespeichert wurden.

Einige Einzelheiten zur Aufnahme aller Titel:

- Der erste Titel (aufgenommen ab dem Tastendruck) und der letzte (beim Stoppen abgeschnitten) sind unvollständig, ihre Dateinamen enthalten daher **(partial)** — zum Beispiel `Interpret - Titel (partial) - 2026-10-09 10-15.mp3`.
- Stücke unter 15 Sekunden — Jingles, Werbetrenner oder ein Titel, der zwischen zwei Angaben hin- und herspringt — werden verworfen statt gespeichert.
- Der Sender muss seine Titelangaben im Audiostream selbst mitsenden (ICY-Metadaten). HLS-Sender (`.m3u8`) und Server, die Titel nicht auf diese Weise senden, lassen sich nicht in Titel aufteilen; NVDA weist darauf hin, und es wird nichts aufgenommen.
- Während sie läuft, sagt `Strg+Windows+I` den Titel an, der gerade aufgenommen wird, nicht den, mit dem sie begonnen hat.

**Geplante Aufnahme:** Die Registerkarte „Aufnahme“ im Browser öffnen. Einen Sender aus den Favoriten wählen, die Startzeit im Format HH:MM und die Dauer in Minuten eintragen, einen oder mehrere aktive Tage anhaken und schließlich Wiederholung und Aufnahmeart festlegen:

Ein **Filter**-Feld über der Senderliste engt die Favoritenliste in Echtzeit ein, sodass sich der gewünschte Sender schnell finden lässt.

**Aktive Tage:** Einen oder mehrere Wochentage anhaken. Bei einmaliger Aufnahme entsteht für jeden gewählten Tag ein eigener Eintrag, jeweils zum nächsten Vorkommen dieses Tages. Bei wiederkehrender Aufnahme wiederholt sie sich nur an den angehakten Tagen. Ohne angehakte Tage ist die Aufnahme an keinen bestimmten Tag gebunden.

**Wiederholung:**

- **Nur einmal** — nimmt an jedem gewählten Tag ein einziges Mal auf. Jeder Eintrag liegt auf dem nächsten Vorkommen dieses Tages; ist die gewählte Zeit heute schon vorbei, rückt der Eintrag automatisch auf denselben Tag der nächsten Woche.
- **Wöchentlich wiederholen** — wiederholt sich jede Woche an den gewählten aktiven Tagen, bis der Eintrag aus der Liste entfernt wird.

**Aufnahme speichern unter:** Für jede geplante Aufnahme lässt sich der Standard-Aufnahmeordner oder ein eigener Ordner festlegen. Die Schaltfläche **Durchsuchen...** öffnet die Ordnerauswahl. Ist der gewählte Ordner später nicht verfügbar, weicht die Aufnahme auf den Standardordner aus, und es erscheint ein Hinweis.

**Aufnahmeart:**

- **Aufnehmen und mithören** — spielt und nimmt gleichzeitig über das BASS-Backend auf.
- **Nur aufnehmen** — nimmt still im Hintergrund auf, ganz ohne Tonausgabe; die Aufnahme-Engine verbindet sich direkt mit dem Stream.

Ein angelegter Zeitplan erscheint in der Liste darunter. Die Schaltfläche **Ausgewählten Eintrag entfernen** löscht ihn, **Ausgewählten Eintrag bearbeiten** ändert Zeit, Dauer, Wiederholung, aktive Tage, Aufnahmeart oder Zielordner.

NVDA meldet Beginn und Ende einer Aufnahme. Wird NVDA neu gestartet, während eine geplante Aufnahme läuft, setzt sie beim Start automatisch wieder ein.

**So verbinden sich Aufnahmen:** Sofort-, Titel- und Alle-Titel-Aufnahmen öffnen eine eigene Verbindung zum Sender, statt das Gehörte abzugreifen. Eine Sofortaufnahme oder eine Aufnahme aller Titel läuft daher weiter, wenn die Wiedergabe angehalten oder auf einen anderen Sender gewechselt wird — sie bleibt bei dem Sender, mit dem sie begonnen hat. Ein Stopp der Wiedergabe mit `Strg+Windows+S` während einer laufenden Aufnahme verlangt vorher eine Bestätigung, weil er auch die Aufnahme beendet. Der Preis einer eigenen Verbindung: Ein Sender, der jeder neuen Verbindung zunächst einen kurzen Werbespot vorspielt, kann diesen Spot an den Anfang der Datei setzen.

**Den Timeshift-Puffer behalten:** Zusätzlich zu den oben beschriebenen Aufnahmemodi kann freeAudio den Timeshift-Puffer eines Senders als normale Aufnahme speichern, wenn Sie zu einem anderen Sender wechseln oder die Wiedergabe stoppen. Das ist standardmäßig ausgeschaltet — siehe [Puffer beim Senderwechsel oder Stopp speichern](#puffer-beim-senderwechsel-oder-stopp-speichern).

## Timeshift (Live-Radio zurückspulen)

Timeshift erlaubt es, im gerade laufenden Sender zurückzuspulen — wie bei einem Festplattenrekorder oder einer Kassette: den Moment anhalten, ein paar Minuten zurückgehen und jederzeit wieder zum Live-Signal aufschließen. Die Wiedergabe muss dafür nie stoppen: Zurück- und Vorspulen geschehen unmittelbar im selben Audiostream.

Die Funktion ist **standardmäßig deaktiviert**. Aktivieren lässt sie sich unter NVDA-Menü → Optionen → Einstellungen → freeAudio → **Timeshift-Puffer aktivieren (Live-Radio zurückspulen)** oder jederzeit sofort mit `Strg+Windows+T`.

> **Hinweis:** freeAudio hält dauerhaft eine kleine Hintergrundaufzeichnung des laufenden Senders vor — nicht nur bei aktivierter Einstellung —, weil die [Musikerkennung](#musikerkennung) darauf beruht, um die dort beschriebene Werbung zu umgehen. Ist die Einstellung **aus**, umfasst diese Hintergrundaufzeichnung etwa die letzten 45 Sekunden, und `Strg+Windows+J` bzw. `Strg+Windows+K` bleiben ohne Wirkung — es ändert sich also nur die Puffergröße, nicht die Frage, ob überhaupt aufgezeichnet wird. Mit aktivierter Einstellung wächst dieselbe Aufzeichnung auf den unten beschriebenen vollen Rückspulpuffer.

### So funktioniert es

Ist die Funktion aktiv, zeichnet freeAudio den laufenden Sender fortlaufend in einen rollenden lokalen Puffer auf, unabhängig von der normalen Wiedergabe. Der Puffer enthält das jüngste Audio, bis zu der in der Einstellung **Dauer des Timeshift-Puffers** festgelegten Länge; älteres Material fällt vorn automatisch heraus, sobald neues nachrückt. So enthält der Puffer stets „die jüngste Vergangenheit“ relativ zum Live-Signal.

- **`Strg+Windows+J`** — 15 Sekunden zurück. Der erste Druck wechselt von der Live-Wiedergabe in die zeitversetzte Wiedergabe, beginnend 15 Sekunden hinter dem Live-Signal. Jeder weitere Druck geht 15 Sekunden weiter zurück, bis zur Puffergrenze.
- **`Strg+Windows+K`** — 15 Sekunden vor, solange die Wiedergabe zeitversetzt läuft. Ist das Live-Signal erreicht, wechselt die Wiedergabe automatisch dorthin zurück, und NVDA meldet „Zurück beim Live-Signal“ — für das normale Weiterhören ist nichts weiter zu tun.
- **`Strg+Windows+Alt+J`** / **`Strg+Windows+Alt+K`** — dasselbe Zurück- und Vorspulen, aber in Schritten von 1 Sekunde statt 15, für feine Anpassungen. Siehe [Feines Springen (1 Sekunde)](#feines-springen-1-sekunde).
- **`Strg+Windows+T`** — schaltet die gesamte Funktion ein oder aus. Ein Ausschalten während zeitversetzter Wiedergabe führt sofort zum Live-Signal zurück und beendet die Hintergrundaufzeichnung für den laufenden Sender.

Die Hintergrundaufzeichnung läuft während der gesamten zeitversetzten Wiedergabe weiter, das Live-Signal rückt also auch dann vor, wenn gerade etwas ein paar Minuten Älteres läuft — genau wie bei einem echten Festplattenrekorder.

### Aktivieren und Anlaufzeit des Puffers

Der Puffer beginnt sich zu füllen, sobald ein Sender startet (bei aktivierter Funktion) oder sobald die Funktion bei bereits laufendem Sender eingeschaltet wird. Zurückspulen ist deshalb erst möglich, wenn tatsächlich einige Sekunden aufgezeichnet sind — wird `Strg+Windows+J` unmittelbar nach einem Senderwechsel gedrückt, weist NVDA darauf hin, dass noch nicht genug Audio gepuffert ist. Ein paar Sekunden warten und es erneut versuchen genügt.

Ein Wechsel zu einem anderen Sender startet den Puffer stets neu; das gepufferte Audio des vorherigen Senders wird verworfen. Ist das Speichern des Puffers eingeschaltet, wird das Audio des vorherigen Senders nicht verworfen, sondern behalten — siehe [Puffer beim Senderwechsel oder Stopp speichern](#puffer-beim-senderwechsel-oder-stopp-speichern).

### Unterstützte Streams

Timeshift arbeitet mit denselben Streams, die freeAudio ohnehin unterstützt:

- Einfache HTTP-/HTTPS-Streams (MP3, AAC, OGG usw.), einschließlich Servern nach Shoutcast- oder Icecast-Art.
- **HLS-Streams (`.m3u8`)** — freeAudio löst die Master-Playlist des Senders auf, folgt der Medien-Playlist und lädt die Segmente im Hintergrund nach, um den Puffer zu füllen, genauso wie bei einfachen Streams.

Lässt sich die Playlist eines Senders im Ausnahmefall gar nicht lesen (etwa bei einem fehlerhaften oder nicht erreichbaren `.m3u8`-Manifest), meldet NVDA, dass Zurückspulen bei diesem Sender nicht möglich ist.

### Puffer beim Senderwechsel oder Stopp speichern

Standardmäßig wird der Puffer gelöscht, sobald Sie einen Sender verlassen. Möchten Sie seinen Inhalt behalten, schalten Sie unter NVDA-Menü → Optionen → Einstellungen → freeAudio die Option **Timeshift-Puffer beim Senderwechsel oder Stopp im Aufnahmeordner speichern** ein. Sie ist **standardmäßig ausgeschaltet** und lässt sich nur verwenden, solange der Timeshift-Puffer selbst aktiviert ist (andernfalls ist das Kontrollfeld abgeblendet).

Ist sie eingeschaltet:

- Wechseln Sie zu einem anderen Sender oder stoppen Sie die Wiedergabe mit `Strg+Windows+S`, speichert freeAudio den Puffer des verlassenen Senders, statt ihn zu löschen. Auch der Wechsel von einem Live-Sender zu einer Podcast-Folge, einem Hörbuch oder einem Jukebox-Titel zählt als Wechsel. Sobald die Datei abgelegt ist, sagt NVDA „Timeshift-Puffer gespeichert:“ und den Dateinamen an.
- Die Datei landet im Aufnahmeordner (standardmäßig `Dokumente\freeAudio Recordings\` oder der in den Einstellungen festgelegte Ordner) und wird wie eine Sofortaufnahme benannt: Sendername sowie Datum und Uhrzeit des Speicherns. Existiert bereits eine Datei mit diesem Namen, wird eine Nummer angehängt, zum Beispiel `(2)`.
- Die Einstellung **Ausgabeformat der Aufnahme** gilt genau wie bei Sofortaufnahmen: Originalstream, extrahiertes Audio oder MP3. Die Umwandlung läuft im Hintergrund, der Senderwechsel wird also nie verzögert.
- Gespeichert wird nur das Audio, das noch im Puffer liegt — höchstens die unter **Dauer des Timeshift-Puffers** eingestellte Länge, da älteres Audio bereits verworfen wurde.
- Ein Puffer mit weniger als 10 Sekunden Audio wird nicht gespeichert, damit schnelles Durchschalten der Sender den Aufnahmeordner nicht mit winzigen Dateien füllt.

Der Puffer wird **nicht** gespeichert, wenn die Wiedergabe ohne Ihr Zutun endet — etwa weil die Verbindung zum Sender endgültig abbricht — oder wenn NVDA beendet oder neu gestartet wird. Auch Pausieren und Fortsetzen oder das erneute Verbinden mit demselben Sender speichern nichts, denn dabei läuft der Puffer weiter.

### Voraussetzungen und Grenzen

- **Setzt das BASS-Backend voraus**, das freeAudio für die Wiedergabe ohnehin immer verwendet (siehe [Wiedergabe](#wiedergabe)).
- Die Länge des Puffers legt die Einstellung **Dauer des Timeshift-Puffers** fest — siehe [Einstellungen](#einstellungen).
- Der Puffer gilt jeweils für einen Sender: ein Senderwechsel, ein Stopp der Wiedergabe oder ein Neustart von NVDA leert ihn und beginnt von vorn. Eine Ausnahme ist das eingeschaltete Speichern des Puffers (siehe [Puffer beim Senderwechsel oder Stopp speichern](#puffer-beim-senderwechsel-oder-stopp-speichern)): Dann bleibt der Puffer beim Senderwechsel oder Stopp erhalten, nicht aber bei einem Neustart von NVDA.
- Die zeitversetzte Wiedergabe nutzt eine eigene temporäre Pufferdatei. Standardmäßig erzeugt sie keine gespeicherte Aufnahme — schalten Sie das Speichern des Puffers ein (siehe [Puffer beim Senderwechsel oder Stopp speichern](#puffer-beim-senderwechsel-oder-stopp-speichern)), um ihn beim Senderwechsel oder Stopp zu behalten, oder nehmen Sie beim Hören mit der Sofortaufnahme (`Strg+Windows+E`) auf.

## Timer

Die Registerkarte „Timer“ im Senderbrowser öffnen (`Alt+4`). Zwei Arten von Timer stehen zur Wahl:

Bei der Senderwahl für einen Wecker engt ein **Filter**-Feld über der Senderliste die Favoritenliste in Echtzeit ein.

**Wecker — Radio starten:** Startet zur angegebenen Zeit automatisch einen ausgewählten Sender aus den Favoriten. Dazu einen Sender wählen und die Zeit im Format HH:MM eintragen.

**Sleeptimer — Radio stoppen:** Beendet die Wiedergabe zur angegebenen Zeit. Beim Auslösen wird die Lautstärke über 60 Sekunden hinweg langsam heruntergefahren, bevor die Wiedergabe endet. Ein Sender muss dafür nicht gewählt werden, es genügt die Zeit.

Bei beiden Arten gilt: Liegt die eingetragene Zeit heute bereits in der Vergangenheit, greift die Aktion am folgenden Tag. Ein neuer Timer wird abgelehnt, wenn zur selben Zeit schon ein anderer Timer — gleich welcher Art — vorgemerkt ist; eine Meldung weist auf den Konflikt hin und darauf, zuerst den vorhandenen Eintrag zu entfernen. Anstehende Timer stehen in der Liste der Registerkarte; ein Eintrag lässt sich auswählen und mit der Schaltfläche „Ausgewählten Timer entfernen“ abbrechen.

**Wiederkehrende Timer:** Unter **Wiederholung** statt der voreingestellten einmaligen Option **Wöchentlich wiederholen** wählen, damit der Timer jede Woche auslöst statt nur einmal. Eine Liste **Aktive Tage** legt dann fest, an welchen Wochentagen er sich wiederholt; bleiben alle Tage abgewählt, wiederholt er sich täglich. Ein wiederkehrender Timer löst so lange nach Plan aus, bis er aus der Liste der anstehenden Timer entfernt wird — er ist kein einmaliger Eintrag, der nach dem Auslösen verschwindet.

## Podcasts

freeAudio bringt einen vollwertigen Podcast-Player mit. Beliebige RSS- oder Atom-Feeds abonnieren, Folgen durchsehen, abspielen, herunterladen und an der zuletzt gehörten Stelle fortsetzen — alles durchgängig barrierefrei.

### Die Registerkarte „Podcasts“ erreichen

Den Senderbrowser mit `Strg+Windows+R` öffnen und mit `Strg+Tabulator` oder `Alt+6` zur Registerkarte **Podcasts** wechseln. Sie gliedert sich in drei Bereiche:

1. **Suchen und hinzufügen** — der obere Bereich zum Entdecken neuer Podcasts, samt einer Vorschauliste mit den Folgen des gerade ausgewählten Suchtreffers.
2. **Abos** — die Liste der abonnierten Feeds.
3. **Folgen** — die Folgenliste des ausgewählten Feeds, mit den Bedienelementen für die Wiedergabe. Eine Liste **Lesezeichen** direkt darunter zeigt die Lesezeichen der ausgewählten Folge — siehe [Lesezeichen](#lesezeichen).

### Einen Podcast-Feed hinzufügen

Dafür gibt es zwei Wege:

**Über die Adresse:**

- Im Feld **Suche** die vollständige RSS- oder Atom-Feed-Adresse einfügen (z. B. `https://example.com/feed.xml`).
- Die Eingabetaste drücken.
- freeAudio holt den Feed, prüft ihn und nimmt ihn in die Abos auf. Ist der Feed in Ordnung, folgt eine Bestätigung mit dem Feed-Titel. Schlägt es fehl, erklärt eine Fehlermeldung den Grund.

**Über die Suche:**

- Im Feld **Suche** ein Stichwort eintragen (Podcast-Titel, Thema oder Name der moderierenden Person) und die Eingabetaste drücken.
- freeAudio durchsucht das iTunes-Podcast-Verzeichnis und zeigt passende Podcasts in der Liste **Suchergebnisse**.
- Die Wahl eines Treffers holt den zugehörigen Feed im Hintergrund und listet dessen Folgen gleich darunter in der Liste **Folgen im ausgewählten Ergebnis** — so lässt sich der Inhalt einer Sendung schon vor dem Abonnieren beurteilen; siehe [Folgen vor dem Abonnieren anhören](#folgen-vor-dem-abonnieren-anhören) weiter unten.
- Passt das Ergebnis, den Treffer auswählen und entweder die `Eingabetaste` drücken oder über das Kontextmenü (Kontextmenütaste / `Umschalt+F10` oder Rechtsklick) **Abonnieren** wählen. Der Feed wird sofort aufgenommen und erscheint in der Aboliste. Eine eigene Schaltfläche zum Übernehmen aus der Suche gibt es bewusst nicht — die `Eingabetaste` oder das Kontextmenü sind der einzige Weg, was die Oberfläche schlank und zugänglich hält.

> **Tipp:** Auch eine Feed-Adresse lässt sich direkt ins Suchfeld eintragen — sieht die Eingabe nach einer gültigen Adresse aus, versucht das Add-on, sie ohne Umweg über die Suche als Feed aufzunehmen.

**Kontextmenü für Suchergebnisse:** Ein Rechtsklick auf einen Treffer — oder die Kontextmenütaste bzw. `Umschalt+F10` bei ausgewähltem Treffer — öffnet ein Menü mit der einzigen Aktion **Abonnieren**, gleichbedeutend mit der `Eingabetaste` auf dem Treffer.

### Folgen vor dem Abonnieren anhören

Vor dem Abonnieren lassen sich die Folgen eines Podcasts direkt aus den Suchergebnissen anhören. Sobald ein Podcast in der Liste **Suchergebnisse** ausgewählt wird, holt freeAudio dessen Feed und zeigt die Folgen — mit Titel und Veröffentlichungsdatum — in der Liste **Folgen im ausgewählten Ergebnis** darunter.

- Eine Folge in dieser Vorschauliste auswählen und die `Eingabetaste` drücken oder im Kontextmenü (Kontextmenütaste / `Umschalt+F10` oder Rechtsklick) **Vorschau** wählen, um sie über den normalen Player abzuspielen. Sämtliche üblichen Bedienelemente (Pause, Lautstärke, Timeshift usw.) wirken dabei genauso wie bei jedem anderen Sender oder jeder anderen Folge.
- Läuft eine Folge aus der Vorschauliste, spulen `←` / `→` auch dort und `Umschalt+←` / `Umschalt+→` transponieren, genau wie in der Liste der abonnierten Folgen.
- Läuft eine Vorschau, zeigt dasselbe Kontextmenü an Stelle von **Vorschau** den Eintrag **Vorschau stoppen** — dieser oder ein erneutes Drücken der `Eingabetaste` auf der Folge beendet sie.
- Die Vorschau abonniert nichts; sie dient allein dem Hineinhören vor der Entscheidung. Die Vorschauliste selbst ist flüchtig — sie wird ersetzt, sobald ein anderer Suchtreffer gewählt wird, und bleibt nirgends erhalten, anders als die echten Abos.

### Abos verwalten

Aufgenommene Feeds erscheinen in der Liste **Abos**. Jeder Eintrag zeigt den Feed-Titel und die Zahl der verfügbaren Folgen.

- **Einen Feed auswählen**, um seine Folgen in der unteren Liste zu sehen. Das schreibgeschützte Textfeld **Feed-Details** unter der Aboliste zeigt Titel, Autor, Beschreibung, Folgenzahl und Adresse des Feeds.
- **Einen Feed aktualisieren** — ihn auswählen und die Schaltfläche **Feed aktualisieren** verwenden (über das Kontextmenü erreichbar, siehe unten), um die neuesten Folgen zu holen. Beim Öffnen der Registerkarte „Podcasts“ werden ohnehin alle Feeds automatisch im Hintergrund aktualisiert, die jüngsten Folgen stehen also meist schon ohne Zutun bereit.
- **Einen Feed entfernen** — ihn auswählen und `Entf` drücken oder das Kontextmenü verwenden. Vor dem Entfernen folgt eine Rückfrage.

**Kontextmenü für Feeds:** Ein Rechtsklick auf einen Feed — oder die Kontextmenütaste bzw. `Umschalt+F10` bei ausgewähltem Feed — öffnet ein Menü mit:

- **Feed aktualisieren** — neue Folgen sofort holen.
- **Audioprofil für diesen Podcast speichern** / **Audioprofil löschen** — siehe [Audioprofil für einen Podcast](#audioprofil-für-einen-podcast).
- **Feed entfernen** — das Abo löschen.
- **Feed-Adresse kopieren** — die Feed-Adresse in die Zwischenablage übernehmen.

### Folgen durchsehen und abspielen

Einen Feed in der Aboliste auswählen; seine Folgen erscheinen darunter in der Liste **Folgen**. Jede Folge zeigt:

- ihre Folgennummer (1 = älteste Folge im Feed, aufwärts bis zur neuesten),
- ihr Veröffentlichungsdatum (sofern vorhanden),
- ihren Titel,
- den vorangestellten Vermerk **„Gehört“**, wenn die Folge vollständig abgespielt wurde,
- und am Ende eine Zeitangabe: entweder die Gesamtdauer (bei noch nie gehörten Folgen) oder der Fortschritt aus verstrichener und Gesamtzeit (bei teilweise gehörten).

**Wiedergabe:**

- Eine Folge auswählen und mit `Eingabetaste` oder `Leertaste` starten. Wurde sie zuvor teilweise gehört, geht es an der zuletzt gehörten Stelle weiter.
- Die Zeile wird während der Wiedergabe *nicht* aktualisiert — das ist Absicht, damit NVDA sie nicht ständig neu vorliest, solange der Fokus darauf ruht. Vermerk „Gehört“ und Zeitangabe werden in dem Moment aufgefrischt, in dem die Folge angehalten wird oder zu Ende läuft; die Anzeige stimmt also genau dann, wenn es darauf ankommt — sie zählt bloß während der Wiedergabe nicht Sekunde für Sekunde mit.
- `F3` / `F4` auf der Registerkarte „Podcasts“ wechseln zur vorherigen bzw. nächsten Folge und spielen sie sofort ab. Dasselbe leisten `←` / `→` bei Fokus auf der Folgenliste sowie `Strg+←` / `Strg+→` überall auf der Registerkarte.
- `Umschalt+F3` / `Umschalt+F4` wechseln zwischen den Feeds, ohne eine Folge abzuspielen.
- Die `Leertaste` hält eine laufende Folge an oder setzt sie fort.

**Fortsetzen:** freeAudio merkt sich die Position in jeder Podcast-Folge automatisch — sofort beim Anhalten oder am Ende der Folge und darüber hinaus alle 15 Sekunden im Hintergrund, damit ein Absturz oder unerwarteter Neustart möglichst wenig Fortschritt kostet. Nach einem Stopp oder einer Pause setzt die Folge später an der gespeicherten Stelle wieder ein. Läuft sie bis ganz ans Ende (bis in die letzten 3 Sekunden), gilt sie als „Gehört“ und wird nicht fortgesetzt — beim nächsten Mal beginnt sie von vorn, und der Vermerk „Gehört“ erscheint in der Liste.

**Kontextmenü für Folgen:** Ein Rechtsklick auf eine Folge — oder die Kontextmenütaste bzw. `Umschalt+F10` bei ausgewählter Folge — öffnet ein Menü mit:

- **Folge wiedergeben** — die Wiedergabe starten.
- **Folge herunterladen** — die Datei in den Aufnahmeordner laden.
- **Audioprofil für diesen Podcast speichern** / **Audioprofil löschen** — dieselben Befehle wie im Kontextmenü des Feeds, hier der Bequemlichkeit halber, damit kein Rückweg zur Aboliste nötig ist. Gespeichert wird nach wie vor ein Profil für den gesamten Podcast, nicht eines für diese eine Folge — siehe [Audioprofil für einen Podcast](#audioprofil-für-einen-podcast).
- **Adresse der Folge kopieren** — die direkte Audio-Adresse in die Zwischenablage übernehmen.

### Folgen herunterladen

Eine Folge auswählen und die Schaltfläche **Folge herunterladen** verwenden (oder das Kontextmenü). Die Folge landet im Aufnahmeordner (standardmäßig `Dokumente\freeAudio Recordings\`). Der Dateiname ergibt sich aus dem Folgentitel und der erkannten Dateiendung (`.mp3`, `.m4a`, `.ogg` usw.). NVDA meldet Beginn und Ende des Downloads. Ist die Datei bereits vorhanden, folgt ein Hinweis und der Download entfällt.

### Folgen filtern

Über der Folgenliste sitzt ein Feld **Filter**. Während der Eingabe wird die Liste in Echtzeit auf Folgen eingegrenzt, deren Titel den eingegebenen Text enthält oder deren Folgennummer genau passt — die Eingabe `47` führt also direkt zu Folge 47, selbst wenn „47“ im Titel nirgends vorkommt. Nach jeder Änderung sagt NVDA die Zahl der passenden Folgen an. Die `Pfeil nach unten`-Taste im Filterfeld setzt den Fokus direkt in die gefilterte Liste.

### Details zur Podcast-Wiedergabe

Podcast-Folgen laufen über das **BASS-Backend** (dieselbe Engine wie bei Radiostreams und das einzige Wiedergabe-Backend von freeAudio). Da Folgen fortlaufend geladen werden und spulbar sind, lassen sich die Timeshift-Tastenbefehle (`Strg+Windows+J`/`Strg+Windows+K`) auch bei einem Podcast zum Springen innerhalb der Folge nutzen. Die Position wird automatisch gespeichert, das Hören lässt sich also später fortsetzen.

**Abgestuftes Springen:** Anders als beim festen 15-Sekunden-Sprung im Live-Radio richtet sich die Sprungweite in Podcast, Hörbuch oder Jukebox-Titel danach, wie die Taste gedrückt wird — kleine Korrektur oder großer Satz, ohne mehrfaches Drücken:

- **Taste gedrückt halten** (Tastenwiederholung) geht pro Wiederholung **5 Sekunden** zurück oder vor — derselbe kleine Schritt, den der Tastenbefehl bei Dateien verwendet.
- **Ein bewusster Tastendruck** springt **12 Sekunden**.
- **Zwei Tastendrücke** kurz hintereinander springen **1 Minute**.
- **Drei oder mehr** springen **5 Minuten**; weitere Tastendrücke in derselben Folge steigern das nicht weiter.

Ein bewusster Tastendruck wartet einen kurzen Moment ab, bevor er tatsächlich springt, falls noch ein weiterer folgt — pro Tastenfolge erfolgt nur ein Sprung, dessen Weite sich aus der Gesamtzahl der Tastendrücke ergibt und nicht aus deren Summe. Nach dem Sprung sagt NVDA die erreichte Position aus verstrichener und verbleibender Zeit an, statt bloß „X Sekunden vor/zurück“.

### Feines Springen (1 Sekunde)

Für kleine Korrekturen, etwa um ein gerade verpasstes Wort noch einmal zu hören, gibt es in freeAudio ein eigenes Befehlspaar, das sich immer um genau **1 Sekunde** bewegt, ganz gleich, wie die Taste gedrückt wird:

- **`Strg+Windows+Alt+J`** — 1 Sekunde zurück, von überall in Windows.
- **`Strg+Windows+Alt+K`** — 1 Sekunde vor, von überall in Windows.
- **`Alt+←`** / **`Alt+→`** — dieselben beiden Befehle im Senderbrowser, auf jeder Registerkarte.

Bei einer Podcast-Folge, einem Hörbuchteil oder einem Jukebox-Titel funktionieren sie genau wie die normalen Sprungbefehle, nur mit einem Schritt von 1 Sekunde: NVDA sagt die erreichte Position aus verstrichener und verbleibender Zeit an, und bei einem Hörbuch oder einem Jukebox-Ordner verhalten sich die Grenzen zwischen Teilen und Titeln wie bei `Strg+Windows+J` / `Strg+Windows+K` beschrieben (ein Vorspringen über das Ende hinaus geht zum nächsten Teil oder Titel weiter; ein Zurückspringen über den Anfang hinaus bleibt zunächst bei 0:00 stehen, und erst ein zweites Zurückspringen innerhalb von 10 Sekunden geht zum vorherigen Teil oder Titel).

Bei einem Live-Radiosender bewegen sie sich um 1 Sekunde im Timeshift-Puffer. Wie bei `Strg+Windows+J` muss der Puffer in den Einstellungen aktiviert sein, und das erste Zurückspringen wechselt von der Live-Wiedergabe in die zeitversetzte Wiedergabe. Ein Vorspringen, das weniger als etwa 2 Sekunden vor dem Live-Signal endet, kehrt zum Live-Signal zurück und meldet „Zurück beim Live-Signal“.

**Wiedergabetempo:** Das Tempo von Podcast-Folgen, Hörbüchern und Jukebox-Titeln lässt sich mit `Strg+Windows+Umschalt+K` (schneller) und `Strg+Windows+Umschalt+J` (langsamer) anpassen. Die Schrittweite beträgt 0,1×, der Bereich reicht von 0,5× bis 2,0×, die Tonhöhe bleibt erhalten.

**Transponieren (Tonhöhe verschieben):** Unabhängig vom Wiedergabetempo lässt sich die Tonhöhe einer Podcast-Folge, eines Hörbuchs oder eines Jukebox-Titels mit `Umschalt+Windows+K` / `Umschalt+Windows+J` nach oben oder unten verschieben — siehe [Transponieren (Tonhöhe verschieben)](#transponieren-tonhöhe-verschieben).

**Klang beim Fortsetzen:** Setzt eine Folge an einer gespeicherten Stelle wieder ein, spielt freeAudio währenddessen kurz einen leisen Kassetten-Ladeklang auf einem eigenen Kanal ab, statt in der Zwischenzeit hörbar bei 0:00 zu beginnen. Das ist unabhängig von der Einstellung **Übergang beim Senderwechsel** — diese betrifft nur den Wechsel zwischen Live-Radiosendern, nicht das Fortsetzen von Podcasts oder Hörbüchern.

### Zu einer Zeit springen

Um direkt zu einer bekannten Position zu springen, statt mit den Spultasten schrittweise vorzugehen, drücken Sie **`Strg+Windows+G`**, während eine Podcast-Folge, ein Hörbuchteil oder ein Jukebox-Titel geladen ist. Es öffnet sich ein kleines Dialogfeld **Zu einer Zeit springen**, in dem die aktuelle Position bereits eingetragen und markiert ist; Sie können sie einfach überschreiben.

- Geben Sie die Zeit als Stunden:Minuten:Sekunden, Minuten:Sekunden oder nur Sekunden ein — zum Beispiel `1:02:03`, `23:45` oder `90`. Die erste Zahl darf größer als 59 sein; `90:00` bedeutet also neunzig Minuten, praktisch bei langen Hörbüchern.
- Ist die Länge der Datei bekannt, wird sie im Dialog angezeigt. Wird Ihre Eingabe nicht verstanden oder liegt sie am oder hinter dem Dateiende, erklärt der Dialog den Grund und bleibt mit Ihrem Text im Feld offen, damit Sie ihn korrigieren können.
- Mit `Eingabetaste` springen Sie, mit `Escape` verlassen Sie den Dialog, ohne die Position zu ändern. NVDA sagt dann die verstrichene und verbleibende Zeit an, wie nach jedem anderen Spulen.
- Die Schaltfläche **Zum Anfang springen** (`Alt+A`) springt direkt an den Anfang der aktuellen Datei, ohne dass Sie eine Zeit eingeben müssen.
- Die Wiedergabe läuft bei geöffnetem Dialog weiter. Der Sprung führt genau zu der eingegebenen Zeit, egal wie weit die Wiedergabe inzwischen gekommen ist.
- Anders als die Spultasten wechselt `Strg+Windows+G` nie zum vorherigen oder nächsten Hörbuchteil bzw. Jukebox-Titel — es bleibt immer in der aktuellen Datei. Die neue Position wird wie bei jedem Spulen für das Fortsetzen gemerkt.
- Beim Live-Radio oder wenn nichts läuft, sagt NVDA, dass „Zu einer Zeit springen“ nur für Podcasts, Hörbücher und Jukebox-Dateien verfügbar ist.

### Audioprofil für einen Podcast

Ein Rechtsklick auf einen Podcast in der Aboliste oder auf eine seiner Folgen und die Wahl von **Audioprofil für diesen Podcast speichern** sichert die aktuelle Lautstärke, die Effekte, die EQ-Verstärkungen und/oder das Wiedergabetempo als Profil für diesen Podcast. Bei jeder Folge dieses Podcasts greifen die gespeicherten Werte dann automatisch und setzen die globalen Vorgaben außer Kraft. Da der Befehl sowohl im Kontextmenü des Feeds als auch in dem der Folge steht, ist kein Rückweg zur Aboliste nötig — in beiden Fällen entsteht ein Profil für den gesamten Podcast, nicht eines je Folge.

Ein Dialog mit 15 Optionen bestimmt, was genau gespeichert wird:

- **Nur Lautstärke**
- **Nur Effekte**
- **Lautstärke und Effekte**
- **Lautstärke und Wiedergabetempo**
- **Effekte und Wiedergabetempo**
- **Nur Wiedergabetempo**
- **Lautstärke, Effekte und Wiedergabetempo**
- **Nur Tonhöhe**
- **Lautstärke und Tonhöhe**
- **Effekte und Tonhöhe**
- **Wiedergabetempo und Tonhöhe**
- **Lautstärke, Effekte und Tonhöhe**
- **Lautstärke, Wiedergabetempo und Tonhöhe**
- **Effekte, Wiedergabetempo und Tonhöhe**
- **Lautstärke, Effekte, Wiedergabetempo und Tonhöhe**

Nur das Gewählte wandert ins Profil; alles Übrige behält, was dort bereits hinterlegt war. Die Wahl **Nur Wiedergabetempo** bei einem Podcast mit bereits gespeichertem Lautstärke- und Effektprofil ändert also allein das Tempo und lässt den Rest unangetastet.

**Audioprofil löschen** entfernt das gespeicherte Profil vom Podcast, aus beiden Kontextmenüs heraus. Der Eintrag ist nur aktiv, wenn für den Podcast gerade ein Profil hinterlegt ist.

### Wo die Podcast-Daten liegen

Die Abos stehen in `freeAudio_podcasts.json` im NVDA-Benutzerkonfigurationsordner. Die Positionen in den Folgen liegen getrennt davon in `podcast_positions.json` am selben Ort. Beide Dateien sind reines JSON und lassen sich sichern oder auf einen anderen Rechner übertragen.

## Hörbücher (GETEM, LibriVox, Project Gutenberg und Internet Archive)

freeAudio bringt einen Hörbuch-Player mit, der Bücher aus vier Quellen sucht, abspielt und herunterlädt:

- **[GETEM](https://getem.boun.edu.tr/)** — die digitale Bibliothek des Zentrums für Blinde und Sehbehinderte der Boğaziçi-Universität. Zum Streamen oder Herunterladen des Audios ist eine kostenlose Mitgliedschaft nötig (zum bloßen Stöbern nicht) — siehe [Anmelden](#anmelden) weiter unten.
- **[LibriVox](https://librivox.org/)** — das von Freiwilligen eingelesene Hörbuchprojekt mit gemeinfreien Werken. Ein Konto oder eine Anmeldung braucht es in keiner Form; der gesamte Katalog samt Audiodateien ist gemeinfrei und frei zugänglich.
- **Project Gutenberg Open Audiobook Collection** — von Menschen und vom Computer gelesene gemeinfreie Hörbücher, gehostet auf [archive.org](https://archive.org/), als Gegenstück zur Textbibliothek von Project Gutenberg. Wie bei LibriVox ist kein Konto und keine Anmeldung nötig.
- **Internet Archive** — auf [archive.org](https://archive.org/) hochgeladene Hörbücher mit dem Tag „audiobook“ oder „podcast“, die LibriVox oder Project Gutenberg nicht bereits abdecken. Damit kommen Hörbücher in anderen Sprachen hinzu, auch türkische. Es ist kein Konto und keine Anmeldung nötig. Es handelt sich um Uploads einzelner Personen, daher kann die Vollständigkeit von Teilen und Angaben eines Buchs von Eintrag zu Eintrag unterschiedlich sein.

Die Treffer aller vier Quellen erscheinen zusammen in einer einzigen Liste **Suchergebnisse** und einer einzigen **Bibliothek** — es gibt keine getrennte Registerkarte und keine Auswahlliste zum Umschalten. Die Quelle jedes Buchs (GETEM, LibriVox, Project Gutenberg oder Internet Archive) steht als Kennzeichnung neben dem Titel und in den Details, sodass sie stets erkennbar bleibt. Suchen, Anhören, Aufnehmen in die Bibliothek, Abspielen und Herunterladen funktionieren bei allen Quellen genau gleich; mehrteilige Werke laufen mit automatischem Fortsetzen über die Teile hinweg, und Bücher lassen sich zum Offline-Hören herunterladen — alles durchgängig barrierefrei.

Jede Quelle lässt sich unter **NVDA-Menü → Optionen → Einstellungen → freeAudio** über die Liste **Hörbuch-Quellen** einzeln abschalten, wenn nur ein Teil davon durchsucht werden soll. Standardmäßig sind alle vier aktiv.

> **Hinweis:** Zum Hören eines GETEM-Buchs ist eine kostenlose GETEM-Mitgliedschaft nötig. Der Katalog lässt sich ohne Konto durchstöbern, das Auflösen und Abspielen des Audios eines GETEM-Buchs jedoch nicht — siehe [Anmelden](#anmelden) weiter unten. Bücher von LibriVox, Project Gutenberg und Internet Archive brauchen nie ein Konto.

### Die Registerkarte „Hörbücher“ erreichen

Den Senderbrowser mit `Strg+Windows+R` öffnen und mit `Strg+Tabulator` oder `Alt+7` zur Registerkarte **Hörbücher** wechseln. Sie hat drei Bereiche:

1. **Suche** — ein Textfeld, das alle aktivierten Kataloge auf einmal durchsucht, mit einer Trefferliste, die nach dem Start einer Suche erscheint.
2. **Bibliothek** — die Liste der aufgenommenen Bücher aller Quellen, wo sie abgespielt, heruntergeladen und verwaltet werden. Eine Liste **Lesezeichen** direkt darunter zeigt die Lesezeichen des ausgewählten Buchs — siehe [Lesezeichen](#lesezeichen).
3. **Details** — ein schreibgeschütztes Feld mit Quelle, Titel, Autor, Sprecher, Verlag, Format, Teilezahl, Beschreibung und Katalogadresse des jeweils ausgewählten Buchs, aus beiden Listen.

### Anmelden

GETEM verlangt eine registrierte Mitgliedschaft, um das eigentliche Audio eines Buchs zu streamen oder herunterzuladen, auch wenn sich der Katalog frei durchsuchen lässt. GETEM-Benutzername und -Passwort werden einmalig unter **NVDA-Menü → Optionen → Einstellungen → freeAudio** eingetragen; sie liegen verschlüsselt auf der Festplatte (über die Windows-Datenschutz-API, gebunden an das Windows-Benutzerkonto) und werden danach automatisch wiederverwendet. Ohne hinterlegte Zugangsdaten weist freeAudio beim Abspielen oder Herunterladen eines GETEM-Buchs darauf hin, sie zuerst in den Einstellungen einzutragen.

Bei LibriVox, Project Gutenberg und Internet Archive entfällt die Anmeldung vollständig — Treffer und Audio lassen sich sofort suchen, anhören, abspielen und herunterladen, ganz ohne Zugangsdaten.

### Nach Hörbüchern suchen

Einen Suchbegriff ins Suchfeld eintragen und die `Eingabetaste` drücken. freeAudio durchsucht die in den Einstellungen aktivierten Quellen und führt die Treffer in einer Liste zusammen:

- **GETEM** wird gleichzeitig nach Titel, Autor, Sprecher, Thema und Verlag durchsucht, da das GETEM-eigene Suchformular nur die Einschränkung über all diese Felder zusammen kennt und keine übergreifende Suche über eines davon. Angezeigt werden nur Werke, die tatsächlich als Audio vorliegen (menschlich oder synthetisch gelesen, Audiodeskription, Hörspiel, DAISY-Hörbuch usw.); Braille, Großdruck und andere Nicht-Audio-Formate werden automatisch herausgefiltert.
- **LibriVox** wird nach Titel oder Autor bzw. lesender Person in seinem gemeinfreien Katalog durchsucht.
- **Project Gutenberg** wird nach Titel oder Autor in der Open Audiobook Collection auf archive.org durchsucht.
- **Internet Archive** wird nach Titel oder Autor unter den auf archive.org mit „audiobook“ oder „podcast“ markierten Audio-Einträgen durchsucht. Titel von LibriVox und Project Gutenberg werden in diesen Ergebnissen ausgelassen, damit kein Buch doppelt erscheint.

Die Suchen bei LibriVox, Project Gutenberg und Internet Archive probieren zuerst Ihre genauen Worte. Nur wenn das nichts findet, greifen sie auf toleranteres Abgleichen zurück: Ein Titel wie „Moonstone, The“ wird auch als „The Moonstone“ versucht, ein als „Doyle, Arthur Conan“ geschriebener Autor auch als „Arthur Conan Doyle“, Anreden und Satzzeichen werden ignoriert, und schließlich wird jedes Wort einzeln in Titel und Autor abgeglichen.

Wird die Adresse der Katalog- bzw. Detailseite eines Buchs direkt ins Suchfeld eingefügt (eine GETEM-Katalogseite oder eine archive.org-„details“-Seite eines LibriVox-, Project-Gutenberg- oder Internet-Archive-Titels), löst freeAudio genau dieses eine Buch direkt auf, statt eine Stichwortsuche zu starten. Ist eine archive.org-Seite kein Hörbuch, sagt freeAudio das.

NVDA sagt an, wie viele Hörbücher insgesamt gefunden wurden.

Die Wahl eines Treffers zeigt dessen Details — Autor, Sprecher, Verlag, Format und Teilezahl — im Detailfeld darunter.

**Anhören:** Einen Treffer auswählen und die `Leertaste` drücken oder im Kontextmenü (Kontextmenütaste / `Umschalt+F10` oder Rechtsklick) **Vorschau** wählen, um ihn ab dem ersten Teil abzuspielen, ohne ihn in die Bibliothek aufzunehmen. Läuft eine Vorschau, zeigt dasselbe Kontextmenü an seiner Stelle **Vorschau stoppen** — dieser Eintrag oder ein erneutes Drücken der `Leertaste` beendet sie. Beim Anhören wird die Hörposition nicht gespeichert, denn das geschieht nur für Bücher, die bereits in der Bibliothek stehen.

**In die Bibliothek aufnehmen:** Einen Treffer auswählen und die `Eingabetaste` drücken oder im Kontextmenü **Zur Bibliothek hinzufügen** wählen. freeAudio weist darauf hin, wenn das Buch schon dort steht.

### Die eigene Bibliothek

Aufgenommene Bücher erscheinen in der Liste **Bibliothek**, mit Titel, Autor und Format. Die Wahl eines Eintrags zeigt dessen Details darunter.

- `Eingabetaste` oder `Leertaste` spielen das ausgewählte Buch ab. Ist nichts geladen, startet die `Leertaste`; läuft bereits etwas, hält die `Leertaste` es stattdessen an — genau wie im übrigen Player.
- `F3` / `F4` auf der Registerkarte „Hörbücher“ wechseln zum vorherigen bzw. nächsten **Buch** der Bibliothek und starten es. `Strg+←` / `Strg+→` tun dasselbe bei Fokus auf der Bibliotheksliste.
- `Umschalt+F3` / `Umschalt+F4` wechseln stattdessen zwischen den **Teilen** des laufenden Buchs — umgekehrt zur Registerkarte „Podcasts“, wo F3/F4 zwischen Folgen und Umschalt+F3/F4 zwischen Feeds wechseln. Grund dafür: Ein Buch ist auch mit mehreren Teilen ein einziger Bibliothekseintrag, deshalb liegt hier die feinere Navigation über Teile auf den Tasten mit Umschalt.
- Bei geschlossenem Senderbrowser tun `Strg+Windows+F3` / `Strg+Windows+F4` (vorheriges / nächstes Buch) und `Strg+Windows+Umschalt+F3` / `Strg+Windows+Umschalt+F4` (vorheriger / nächster Teil) dasselbe — siehe [Elemente überspringen bei geschlossenem Senderbrowser](#elemente-überspringen-bei-geschlossenem-senderbrowser).

**Kontextmenü für Bibliothekseinträge:** Ein Rechtsklick auf ein Buch — oder die Kontextmenütaste bzw. `Umschalt+F10` bei ausgewähltem Buch — öffnet ein Menü mit:

- **Medium wiedergeben** — die Wiedergabe starten, wie mit der `Eingabetaste`.
- **Buch herunterladen** — sämtliche Teile des Buchs laden; siehe [Hörbücher herunterladen](#hörbücher-herunterladen) weiter unten.
- **Adresse kopieren** — die Adresse der Katalogseite in die Zwischenablage übernehmen (die GETEM-Katalogseite bei einem GETEM-Buch, die archive.org-Detailseite bei einem Buch von LibriVox, Project Gutenberg oder Internet Archive).
- **Audioprofil für dieses Buch speichern** / **Audioprofil löschen** — siehe [Audioprofil für ein Hörbuch](#audioprofil-für-ein-hörbuch) weiter unten.
- **Aus der Bibliothek entfernen** — das Buch aus der Bibliothek löschen.

Mehrere Bücher lassen sich auch markieren und gemeinsam entfernen — siehe [Mehrere Einträge markieren und entfernen](#mehrere-einträge-markieren-und-entfernen) unter „Favoriten“.

### Wiedergabe und Fortsetzen

Ein mehrteiliges Werk gilt im Player als ein einziger Eintrag und nicht als eine Zeile je Teil — genauso, wie eine Podcast-Folge ein einziger Eintrag ist, unabhängig von ihrer Auslieferung. freeAudio merkt sich den zuletzt gehörten Teil und setzt beim nächsten Abspielen automatisch dort ein, auch über einen NVDA-Neustart hinweg.

Endet ein Teil, startet freeAudio automatisch den nächsten desselben Buchs — eine Auswahl von Hand ist nicht nötig. Das geschieht selbst dann, wenn das Senderbrowser-Fenster gerade geschlossen ist; der in der Bibliotheksliste angezeigte laufende Teil wird beim nächsten Öffnen des Fensters automatisch nachgeführt.

Die Wiedergabe läuft über eine kleine lokale Weiterleitung, statt den ganzen Teil erst herunterzuladen — das Hören beginnt also, sobald die ersten Bytes eintreffen, genau wie bei Podcasts. Alle üblichen Bedienelemente (Pause, Lautstärke, Timeshift, Wiedergabetempo, Transponieren, Ausgabegerät usw.) wirken bei einem Hörbuch genauso wie bei einem Sender oder einer Podcast-Folge.

Wie bei Podcasts erklingt beim Fortsetzen an gespeicherter Stelle kurz ein Kassetten-Ladeklang, während freeAudio dorthin springt — siehe den Absatz **Klang beim Fortsetzen** unter [Details zur Podcast-Wiedergabe](#details-zur-podcast-wiedergabe).

### Audioprofil für ein Hörbuch

Ein Rechtsklick auf ein Buch in der Bibliotheksliste und die Wahl von **Audioprofil für dieses Buch speichern** sichert die aktuelle Lautstärke, die Effekte, die EQ-Verstärkungen und/oder das Wiedergabetempo als Profil für dieses Buch. Läuft das Buch (oder einer seiner Teile), greifen die gespeicherten Werte automatisch und setzen die globalen Vorgaben außer Kraft. Das funktioniert genauso wie beim [Audioprofil für einen Podcast](#audioprofil-für-einen-podcast) weiter oben, mit denselben Speicheroptionen (Lautstärke, Effekte und/oder Wiedergabetempo in beliebiger Kombination) und demselben Verhalten bei Teilaktualisierungen.

**Audioprofil löschen** entfernt das gespeicherte Profil vom Buch; der Eintrag ist nur aktiv, wenn für das Buch gerade ein Profil hinterlegt ist.

### Hörbücher herunterladen

Ein Buch in der Bibliothek auswählen und im Kontextmenü **Buch herunterladen** wählen, um jeden Teil in einen eigenen, nach dem Buch benannten Ordner innerhalb des Aufnahmeordners zu speichern (standardmäßig `Dokumente\freeAudio Recordings\`). Die Dateien sind durchnummeriert, sodass die Teile stets in Hörreihenfolge sortieren, ganz gleich, wie GETEM selbst sie benennt. Nach dem Download sagt NVDA an, wie viele Teile gespeichert wurden; scheitert ein Teil, wird der letzte Fehler zusammen mit der Zahl gemeldet.

### Eigene Tastenbefehle für Hörbücher

Jedes Buch der Hörbuchbibliothek — ob von GETEM, LibriVox, Project Gutenberg oder Internet Archive — ist im Dialog „Tastenzuordnungen“ von NVDA als eigenes Skript hinterlegt, und zwar in der Kategorie **freeAudio-Hörbücher**, genau wie bei [Eigene Tastenbefehle für Lieblingssender](#eigene-tastenbefehle-für-lieblingssender) und [Eigene Tastenbefehle für Jukebox-Einträge](#eigene-tastenbefehle-für-jukebox-einträge). Jedem Buch lässt sich ein beliebiger Tastenbefehl zuweisen, der dann von überall greift — das Browserfenster muss dafür nicht geöffnet werden. Standardmäßig ist nichts belegt.

So wird ein Tastenbefehl zugewiesen:

1. NVDA-Menü → Optionen → Tastenzuordnungen öffnen.
2. Die Kategorie **freeAudio-Hörbücher** aufklappen.
3. Das Buch anhand des Titels suchen (jeder Eintrag heißt „*Titel* playback shortcut“), auswählen und **Hinzufügen** drücken.
4. Die gewünschte Tastenkombination drücken und bestätigen.

Der Tastenbefehl startet das Buch sofort und setzt am zuletzt gehörten Teil fort; die Position innerhalb des Teils wird genauso wiederhergestellt wie beim Abspielen aus der Bibliotheksliste. Ist die Teileliste des Buchs noch nicht abgerufen, sagt NVDA „Wird geladen: *Titel*“ an, und die Wiedergabe beginnt, sobald sie bereitsteht (ein GETEM-Buch braucht die gespeicherten Zugangsdaten — siehe [Anmelden](#anmelden)). Endet ein Teil, beginnt der nächste automatisch — bei geöffnetem wie bei geschlossenem Senderbrowser.

Wird der Bibliothek ein Buch hinzugefügt oder daraus entfernt, wird die Kategorie **freeAudio-Hörbücher** sofort aktualisiert — der Dialog „Tastenzuordnungen“ muss dafür nicht neu geöffnet werden. Wird ein Buch entfernt, verschwindet sein Eintrag, und ein zugewiesener Tastenbefehl wird von NVDA automatisch aufgelöst; löst ein veralteter Tastenbefehl dennoch aus, sagt NVDA, dass das Hörbuch nicht mehr in der Bibliothek ist.

### Wo die Hörbuchdaten liegen

Jede Quelle führt ihre eigene Bibliotheksdatei, auch wenn alle auf der Registerkarte „Hörbücher“ zusammengeführt erscheinen. Die GETEM-Bibliothek (aufgenommene Bücher und ihr Hörfortschritt) liegt in `freeAudio_getem_library.json`, die LibriVox-Bibliothek getrennt davon in `freeAudio_librivox_library.json` und die Project-Gutenberg-Bibliothek ebenfalls getrennt in `freeAudio_gutenberg_library.json`, die Internet-Archive-Bibliothek ebenfalls getrennt in `freeAudio_archive_audiobooks_library.json` — alle vier im NVDA-Benutzerkonfigurationsordner. Die verschlüsselten GETEM-Zugangsdaten liegen separat in `freeAudio_getem_credentials.bin` am selben Ort und lassen sich nur von demselben Windows-Benutzerkonto entschlüsseln, das sie gespeichert hat. Für LibriVox, Project Gutenberg und Internet Archive gibt es keine Zugangsdatendatei, da keine der beiden Quellen ein Konto verlangt.

## Lokale Jukebox

Die Registerkarte **Jukebox** von freeAudio bietet zwei Wege, Audiodateien abzuspielen, die bereits auf dem Computer liegen: alle angeschlossenen Laufwerke nach Dateinamen durchsuchen oder eine dauerhafte eigene Bibliothek aus Dateien und Ordnern anlegen. Alles, was von hier aus abgespielt wird, behandelt freeAudio wie einen Podcast oder ein Hörbuch — automatisches Fortsetzen, abgestuftes Zurück- und Vorspringen, Wiedergabetempo, Transponieren und Audioprofile je Eintrag funktionieren genau gleich.

### Die Registerkarte „Jukebox“ erreichen

Den Senderbrowser mit `Strg+Windows+R` öffnen und mit `Strg+Tabulator` oder `Alt+8` zur Registerkarte **Jukebox** wechseln — oder sie mit dem globalen Tastenbefehl `Strg+Windows+U` von überall direkt öffnen. Die Registerkarte gliedert sich in drei Bereiche:

1. **Auf Datenträgern suchen** — ein Textfeld, das alle lokal angeschlossenen, bereiten Laufwerke nach Audiodateien durchsucht, deren Dateiname den eingegebenen Text enthält. Die `Eingabetaste` startet die Suche.
2. **Suchergebnisse** — eine Liste, die nach einer Suche erscheint und die passenden Dateien zeigt. Bis dahin ist sie ausgeblendet, damit die Registerkarte übersichtlich bleibt, solange nichts zu suchen ist.
3. **Jukebox und Titel** — die dauerhafte Liste der hinzugefügten Einträge, gefolgt von der Liste der Titel im jeweils ausgewählten Eintrag (bei einem Datei-Eintrag nur diese eine Datei, bei einem Ordner-Eintrag jede darin gefundene Audiodatei). Nach der Titelliste folgt eine Liste **Lesezeichen** mit den Lesezeichen des ausgewählten Titels — siehe [Lesezeichen](#lesezeichen).

Die Schaltflächen **Datei hinzufügen…**, **Ordner hinzufügen…**, **Entfernen**, **Jukebox exportieren…** und **Jukebox importieren…** liegen am unteren Rand der Registerkarte.

### Dateien auf Datenträgern suchen

Einen beliebigen Teil eines Dateinamens ins Feld **Auf Datenträgern suchen** eintragen und die `Eingabetaste` drücken. freeAudio durchläuft alle lokal angeschlossenen Laufwerke — Festplatten, USB-Sticks und Speicherkarten — auf der Suche nach Audiodateien (`.mp3`, `.wav`, `.ogg`, `.flac`, `.m4a`, `.m4b`, `.aac`, `.wma`, `.opus` und einigen weiteren), deren Dateiname den Suchtext enthält. Die Suche läuft im Hintergrund, NVDA bleibt also reaktionsfähig. Netzlaufwerke werden standardmäßig übersprungen, weil die Suche auf einer Netzwerkfreigabe aus einer Sekunde mehrere Minuten machen oder ganz hängen kann, wenn die Freigabe nicht erreichbar ist. Um sie einzubeziehen, in den Einstellungen **Bei der Jukebox-Suche auch Netzlaufwerke einbeziehen** aktivieren.

Die Suche auf einem großen Datenträger kann eine Weile dauern. Etwa alle 10 Sekunden sagt NVDA an, dass die Suche noch läuft und wie viele Dateien bisher geprüft wurden. Jedes Ergebnis zeigt den Dateinamen, gefolgt vom Ordner, in dem die Datei liegt, zum Beispiel `song.mp3 – D:\Music\Album`.

- Die **Leertaste** auf einem Suchtreffer spielt ihn zur Vorschau über den normalen Player ab. Erneut die **Leertaste** auf derselben Datei beendet die Vorschau.
- Die **Eingabetaste** auf einem Suchtreffer nimmt ihn in die Jukebox auf.
- Das Kontextmenü (Kontextmenütaste / `Umschalt+F10` oder Rechtsklick) bietet dieselben beiden Aktionen: **Vorschau** / **Vorschau stoppen** und **Zur Jukebox hinzufügen**.
- Eine neue Suche bricht eine noch laufende ab, sodass eine langsame Suche auf einem großen Laufwerk eine neue nie aufhält.

### Die eigene Jukebox aufbauen

Die Jukebox-Liste ist die dauerhafte persönliche Bibliothek. Zwei Arten von Einträgen lassen sich hinzufügen:

- **Datei hinzufügen…** — öffnet eine Dateiauswahl für eine oder mehrere einzelne Audiodateien. Alle gewählten Dateien werden in einem Schritt hinzugefügt.
- **Ordner hinzufügen…** — öffnet eine Ordnerauswahl, in der sich mehrere Ordner auf einmal wählen lassen. Jede Audiodatei in einem gewählten Ordner, auch in dessen Unterordnern, gilt als einer der **Titel** dieses Ordners. Jeder Ordner kommt als eigener, einzelner Eintrag in die Jukebox-Liste; die Dateien darin erscheinen in der Titelliste, sobald der Ordner ausgewählt ist. Nach dem Schließen der Auswahl sagt NVDA an, wie viele Ordner hinzugefügt wurden.
- **Entfernen** — löscht den gerade ausgewählten Eintrag aus der Jukebox. Das Entfernen eines Ordner-Eintrags löscht keine Dateien auf dem Datenträger; der Ordner wird lediglich vergessen. Mehrere Einträge lassen sich auch markieren und gemeinsam entfernen — siehe [Mehrere Einträge markieren und entfernen](#mehrere-einträge-markieren-und-entfernen) unter „Favoriten“.

Die Jukebox-Liste wird automatisch gespeichert und übersteht damit Neustarts von NVDA. Ordnerinhalte werden bei Bedarf eingelesen und zwischengespeichert, sodass das Hinzufügen eines Ordners selbst bei sehr großen Sammlungen sofort geschieht — das vollständige Einlesen erfolgt beim ersten Auswählen des Ordners. Kommen außerhalb von freeAudio Dateien in einen Ordner hinzu, holt der Eintrag **Ordner neu einlesen** im Kontextmenü des Ordners sie herein.

### Einträge aus dem Windows-Explorer hinzufügen

Zwei weitere Befehle, die nur verfügbar sind, solange eine Datei oder ein Ordner in der Dateiliste des Windows-Explorers fokussiert ist (der Details- bzw. Symbolansicht — nicht in Adressleiste, Ordnerstruktur, Menüband oder Suchfeld), machen die Dialoge „Datei hinzufügen…“ und „Ordner hinzufügen…“ oben ganz überflüssig:

- **Fokussierte Datei mit freeAudio abspielen** — spielt die hervorgehobene Audiodatei direkt ab, ohne dass sie schon in der Jukebox-Liste stehen muss. Funktioniert nur bei Dateien; bei einem Ordner kommt stattdessen der Hinweis, den Ordner zur Jukebox hinzuzufügen.
- **Fokussiertes Element zur freeAudio-Jukebox hinzufügen** — nimmt die hervorgehobene Datei oder den hervorgehobenen Ordner in die Jukebox-Liste auf, genau als wäre oben **Datei hinzufügen…** oder **Ordner hinzufügen…** verwendet worden.

Keiner der beiden Befehle hat eine voreingestellte Taste. Eine lässt sich unter NVDA-Menü → Optionen → Tastenzuordnungen → freeAudio zuweisen, **während der Fokus in einem Explorer-Fenster liegt**.

### Aus der Jukebox abspielen

- Die **Eingabetaste** auf einem Jukebox-Eintrag spielt ihn direkt ab: bei einem Datei-Eintrag die Datei selbst, bei einem Ordner-Eintrag den Ordner der Reihe nach — beginnend mit dem in der Titelliste markierten Titel oder, falls keiner markiert ist, dort, wo der Ordner zuletzt aufgehört hat (beim ersten Titel, wenn er noch nie gespielt wurde). Endet ein Titel, beginnt der nächste Titel im Ordner automatisch.
- Die **Leertaste** auf einem Jukebox-Eintrag hält die Wiedergabe an, wenn etwas läuft; andernfalls spielt sie den fokussierten Eintrag ab.
- **Eingabetaste** oder **Leertaste** in der Titelliste spielen den fokussierten Titel ab. Läuft bereits etwas, hält die **Leertaste** zuerst an. Ein so gestarteter Titel läuft für sich allein und geht am Ende nicht zum nächsten Titel über; für lückenlose Wiedergabe `F3` / `F4` verwenden oder den Ordner-Eintrag selbst abspielen.
- **F3 / F4** auf der Registerkarte „Jukebox“ wechseln zwischen den Titeln im gerade ausgewählten Eintrag und spielen sofort ab. Bei einem Ordner-Eintrag wird der Titel als Teil des Ordners abgespielt, sodass die folgenden Titel am Ende weiterhin automatisch starten.
- **Umschalt+F3 / Umschalt+F4** wechseln zwischen den Einträgen der Jukebox-Liste (Dateien und Ordner), so wie diese Tasten auf der Registerkarte „Podcasts“ zwischen Feeds wechseln.
- **Strg+← / Strg+→** tun bei Fokus auf der Eintrags- oder Titelliste dasselbe wie F3/F4 in der Titelliste — vorheriger bzw. nächster Titel, in einem Ordner mit automatischer Fortsetzung.
- Bei geschlossenem Senderbrowser tun `Strg+Windows+F3` / `Strg+Windows+F4` (vorheriger / nächster Titel) und `Strg+Windows+Umschalt+F3` / `Strg+Windows+Umschalt+F4` (vorheriger / nächster Eintrag) dasselbe — siehe [Elemente überspringen bei geschlossenem Senderbrowser](#elemente-überspringen-bei-geschlossenem-senderbrowser).

### Details zur Jukebox-Wiedergabe

Jeder aus der Jukebox abgespielte Titel erhält die volle Behandlung für lokale Medien:

- **Fortsetzen:** freeAudio merkt sich die Position in jedem Titel, speichert sie beim Anhalten und regelmäßig während der Wiedergabe und setzt beim nächsten Abspielen dort wieder ein — auch über einen NVDA-Neustart hinweg.
- **Automatisch zum nächsten Titel:** Endet ein als Teil eines Ordners abgespielter Titel, startet der nächste Titel dieses Ordners von selbst — bei geöffnetem wie bei geschlossenem Senderbrowser — und tut das auch, nachdem Titel mit `F3` / `F4` oder `Strg+Windows+F3` / `Strg+Windows+F4` übersprungen wurden. Ist der letzte Titel zu Ende, wird die gespeicherte Position des Ordners gelöscht, und er beginnt beim nächsten Mal wieder beim ersten Titel. Ein Druck auf „Nächster“ beim letzten Titel löscht sie nicht.
- **Abgestuftes Springen:** `Strg+Windows+J` / `Strg+Windows+K` springen innerhalb des Titels mit derselben Abstufung wie bei Podcasts und Hörbüchern — gehalten 5 Sekunden pro Wiederholung, ein Tastendruck 12 Sekunden, zwei Tastendrücke 1 Minute, drei oder mehr 5 Minuten. `Strg+Windows+Alt+J` / `Strg+Windows+Alt+K` springen genau 1 Sekunde — siehe [Feines Springen (1 Sekunde)](#feines-springen-1-sekunde).
- **Zu einer Zeit springen:** `Strg+Windows+G` fragt nach einer Zeit (Stunden:Minuten:Sekunden, Minuten:Sekunden oder Sekunden) und springt direkt dorthin im aktuellen Titel — siehe [Zu einer Zeit springen](#zu-einer-zeit-springen).
- **Wiedergabetempo:** `Strg+Windows+Umschalt+J` / `Strg+Windows+Umschalt+K` ändern das Tempo in Schritten von 0,1× zwischen 0,5× und 2,0×, die Tonhöhe bleibt erhalten.
- **Transponieren:** `Umschalt+Windows+J` / `Umschalt+Windows+K` verschieben die Tonhöhe, ohne das Tempo zu ändern — siehe [Transponieren (Tonhöhe verschieben)](#transponieren-tonhöhe-verschieben).


> **Hinweis:** Der Timeshift-Puffer (zum Zurückspulen von Live-Radio) wird für Jukebox-Titel bewusst **nicht** gestartet — es sind ohnehin spulbare lokale Dateien, eine Hintergrundaufzeichnung hätte keinen Zweck und würde nur Speicherplatz belegen. Zurück- und Vorspulen funktionieren trotzdem, weil sie direkt auf der abgespielten Datei arbeiten.

### Jukebox-Einträge umbenennen

Im Kontextmenü eines Jukebox-Eintrags (Kontextmenütaste / `Umschalt+F10`) **Umbenennen…** wählen, um ihm einen eigenen Anzeigenamen zu geben. Der eigene Name ersetzt in der Jukebox-Liste den Datei- bzw. Ordnernamen und wird beim Export als M3U in die Zeile `#EXTINF` geschrieben (siehe [Die Jukebox-Bibliothek exportieren und importieren](#die-jukebox-bibliothek-exportieren-und-importieren) weiter unten). Bleibt das Feld leer, wird der eigene Name entfernt und wieder der ursprüngliche Datei- oder Ordnername verwendet.

### Die Jukebox in Gruppen ordnen

Jukebox-Einträge können zu einer Gruppe gehören, die in der Liste als Zusatz „— Gruppe“ hinter dem Eintragsnamen erscheint, genau wie bei [Favoriten in Gruppen ordnen](#favoriten-in-gruppen-ordnen):

- Einen oder mehrere Einträge mit `.` markieren (siehe [Mehrere Einträge markieren und entfernen](#mehrere-einträge-markieren-und-entfernen) weiter oben), dann im Kontextmenü **Einer Gruppe zuweisen…** wählen und einen Gruppennamen eintippen. Bleibt das Feld leer, werden die markierten Einträge stattdessen aus ihrer Gruppe entfernt. Ist nichts markiert, gilt der Befehl für den gerade ausgewählten Eintrag.
- Das Feld „Filter“ über der Jukebox-Liste berücksichtigt ebenfalls die Gruppennamen, genauso wie bei den Favoriten.

### Reihenfolge der Jukebox ändern

Bei ausgewähltem Eintrag in der Jukebox-Liste mit `Komma` den Verschiebemodus starten — ein Signalton bestätigt das. Mit den Pfeiltasten zur Zielposition navigieren und erneut `Komma` drücken. Der Eintrag wird dort eingefügt und die neue Reihenfolge sofort gespeichert. Ein erneutes `Komma` an derselben Position bricht das Verschieben ab.

### Die Jukebox-Bibliothek exportieren und importieren

Die Registerkarte „Jukebox“ enthält am unteren Rand zwei Schaltflächen zum Sichern und Wiederherstellen der Bibliothek:

**Jukebox exportieren…** — sichert die gesamte Jukebox-Liste in eine Datei. Im Speichern-Dialog stehen zwei Formate zur Wahl:

- **JSON** (`.json`) — eine vollständige Sicherung mit Pfad, eigenem Namen, Gruppe und gespeichertem Audioprofil jedes Eintrags. Empfohlen, um die Bibliothek später wiederherzustellen oder auf einen anderen Rechner zu übertragen.
- **M3U-Wiedergabeliste** (`.m3u`) — ein schlankeres Format, das die meisten Medienplayer verstehen; es führt den Pfad jedes Eintrags auf, mit dem eigenen Namen (falls vorhanden) in einer vorangestellten Zeile `#EXTINF`. Gruppen und Audioprofile enthält M3U nicht, eine Wiederherstellung daraus verliert diese Angaben also.

**Jukebox importieren…** — lädt Einträge aus einer zuvor exportierten JSON- oder M3U-Datei. Nach der Dateiauswahl folgt die Frage, wie die Einträge aufgenommen werden sollen:

- **Ja (Zusammenführen)** — ergänzt die vorhandene Bibliothek um die importierten Einträge, ohne bestehende zu entfernen. Einträge, deren Pfad schon in der Bibliothek steht, werden nicht doppelt aufgenommen.
- **Nein (Ersetzen)** — leert die bisherige Jukebox-Liste vollständig und ersetzt sie durch den Inhalt der Datei.
- **Abbrechen** — kehrt ohne Änderungen zum Browser zurück.

### Eigene Tastenbefehle für Jukebox-Einträge

Jeder Eintrag der Jukebox-Liste ist im Dialog „Tastenzuordnungen“ von NVDA als eigener Eintrag hinterlegt, und zwar in der Kategorie **freeAudio-Jukebox**, genau wie bei [Eigene Tastenbefehle für Lieblingssender](#eigene-tastenbefehle-für-lieblingssender). Dort lässt sich jedem Eintrag ein beliebiger Tastenbefehl zuweisen, der dann von überall greift — das Browserfenster muss dafür nicht geöffnet werden.

So wird ein Tastenbefehl zugewiesen:

1. NVDA-Menü → Optionen → Tastenzuordnungen öffnen.
2. Die Kategorie **freeAudio-Jukebox** aufklappen.
3. Den Eintrag am Namen erkennen, auswählen und **Hinzufügen** wählen.
4. Die gewünschte Tastenkombination drücken und bestätigen.

Der Tastenbefehl spielt den Eintrag sofort ab — bei einem Datei-Eintrag die Datei selbst, bei einem Ordner-Eintrag den Titel, an dem der Ordner zuletzt aufgehört hat (beim ersten Titel, wenn er noch nie gespielt wurde); danach folgen die weiteren Titel automatisch, auch bei geschlossenem Senderbrowser. Wird der Eintrag später aus der Jukebox entfernt, verschwindet er auch aus der Kategorie, und NVDA löst den zugewiesenen Tastenbefehl automatisch auf. Kommt ein neuer Eintrag hinzu, erscheint er umgehend in der Kategorie — der Dialog „Tastenzuordnungen“ muss dafür nicht neu geöffnet werden.

## Lesezeichen

Mit Lesezeichen lässt sich eine Stelle in einem **Hörbuchteil**, einer **Podcast-Folge** oder einem **Jukebox-Titel** markieren und später wieder aufsuchen. Für Live-Radiosender gibt es sie nicht, da diese keine festen Positionen haben, zu denen sich zurückkehren ließe.

### Ein Lesezeichen setzen

- **`Strg+Windows+F12`** von überall in Windows oder **`F12`** bei aktivem Senderbrowser setzt ein Lesezeichen an der aktuellen Wiedergabeposition.
- NVDA sagt Name und Position des Lesezeichens an, zum Beispiel „Lesezeichen gesetzt: Lesezeichen 2, 12:30“.
- Läuft nichts oder ein Live-Radiosender, weist freeAudio darauf hin, und es wird kein Lesezeichen gesetzt.

Als Standardname erhält ein Lesezeichen seine **Ordnungsnummer** unter den Lesezeichen des Eintrags, das früheste zuerst: „Lesezeichen 1“, „Lesezeichen 2“ usw. Da die Nummer der Position im Eintrag folgt, werden beim Setzen eines früheren Lesezeichens die späteren neu durchnummeriert, sofern sie noch ihren Standardnamen tragen. Umbenannte Lesezeichen behalten ihren eigenen Namen.

### Die Lesezeichenliste

Die Registerkarten „Podcasts“, „Hörbücher“ und „Jukebox“ haben jeweils eine Liste **Lesezeichen** direkt neben dem Eintrag, zu dem sie gehört:

- **Podcasts** — direkt unter der Folgenliste, mit den Lesezeichen der ausgewählten Folge.
- **Hörbücher** — direkt unter der Bibliotheksliste, mit den Lesezeichen aller Teile des ausgewählten Buchs. Hat ein Buch mehrere Teile, beginnt jede Zeile mit dem Titel des Teils.
- **Jukebox** — direkt unter der Titelliste, mit den Lesezeichen des ausgewählten Titels.

Jede Zeile zeigt Name und Position des Lesezeichens. Hat das Lesezeichen eine Text- oder Sprachnotiz, kommt der Zusatz **[Text]** bzw. **[Sprachnotiz]** hinzu, und **(markiert)**, wenn es mit `.` markiert wurde. Die Liste folgt der Auswahl darüber und wird auch aktualisiert, wenn bei geöffnetem Fenster mit `Strg+Windows+F12` ein Lesezeichen gesetzt wird.

Liegt der Fokus auf einer Lesezeichenliste, wirken dort auch die Wiedergabetasten der Registerkarte darüber: `←` / `→` springen, `Umschalt+←` / `Umschalt+→` verschieben die Tonhöhe, `Bild auf` / `Bild ab` ändern das Wiedergabetempo, `Strg+←` / `Strg+→` wechseln zur vorherigen oder nächsten Folge, zum vorherigen oder nächsten Buch bzw. Titel, und `Alt+←` / `Alt+→` springen um 1 Sekunde.

| Taste | Aktion |
|---|---|
| `.` | Markiert das fokussierte Lesezeichen oder hebt die Markierung auf. Siehe [Mehrere Einträge markieren und entfernen](#mehrere-einträge-markieren-und-entfernen). |
| `Eingabetaste` | Spielt ab dem fokussierten Lesezeichen ab. |
| `Leertaste` | Hält an, wenn etwas läuft; andernfalls spielt es ab dem fokussierten Lesezeichen ab. |
| `Entf` | Löscht alle markierten Lesezeichen oder, wenn keines markiert ist, das fokussierte. Vorher erscheint eine Rückfrage. |
| Kontextmenütaste / `Umschalt+F10` | Öffnet das Kontextmenü der Lesezeichen. |

### Kontextmenü der Lesezeichen

- **Ab Lesezeichen wiedergeben** — ist der Eintrag bereits geladen, springt die Wiedergabe zum Lesezeichen; andernfalls beginnt der Eintrag an dieser Position.
- **Umbenennen…** — gibt dem Lesezeichen einen eigenen Namen. Bleibt das Feld leer, gilt wieder der Standardname.
- **Markierte löschen** — löscht die markierten Lesezeichen oder, wenn keines markiert ist, das fokussierte.
- **Text hinzufügen oder bearbeiten…** — öffnet ein mehrzeiliges Feld für eine Textnotiz. Bleibt es leer, wird der Text entfernt.
- **Sprachnotiz hinzufügen…** — öffnet einen Dialog, der sofort beim Erscheinen über das Standardmikrofon aufnimmt. **Beenden und speichern** hängt die Aufnahme an das Lesezeichen, **Abbrechen** verwirft sie. Eine neue Sprachnotiz ersetzt die vorherige.
- **Notizen entfernen** — entfernt Text- und Sprachnotiz des fokussierten Lesezeichens. Nur aktiv, wenn das Lesezeichen eine Notiz hat.
- **Zwischen markierten Lesezeichen wiederholen** — siehe unten. Aktiv, wenn mindestens zwei Lesezeichen markiert sind.
- **Wiederholung beenden** — schaltet die Wiederholung aus. Aktiv, solange eine Wiederholung läuft.
- **Ausschnitt zwischen markierten Lesezeichen speichern** — speichert den Abschnitt zwischen den markierten Lesezeichen als Audiodatei — siehe [Den Abschnitt zwischen Lesezeichen als Audioausschnitt speichern](#den-abschnitt-zwischen-lesezeichen-als-audioausschnitt-speichern). Aktiv, wenn mindestens zwei Lesezeichen markiert sind.

### Was beim Erreichen eines Lesezeichens geschieht

Erreicht die Position bei normaler Wiedergabe ein Lesezeichen, spielt freeAudio **zwei kurze Signaltöne**. Hat das Lesezeichen keine Notiz, läuft die Wiedergabe einfach weiter.

Hat das Lesezeichen eine Text- und/oder Sprachnotiz, wird die Wiedergabe **angehalten**, der Text mit der aktuellen Sprachausgabe von NVDA gesprochen und die Sprachnotiz abgespielt; danach **geht die Wiedergabe an derselben Stelle weiter**. Wird währenddessen die Wiedergabe gestoppt oder etwas anderes gestartet, wird sie nicht fortgesetzt.

Lesezeichen werden während der normalen Wiedergabe erkannt. Ein Sprung über ein Lesezeichen hinweg löst es nicht aus.

### Den Abschnitt zwischen Lesezeichen wiederholen

Zwei oder mehr Lesezeichen **desselben Eintrags** mit `.` markieren und dann **Zwischen markierten Lesezeichen wiederholen** wählen. Die Wiedergabe springt zum frühesten markierten Lesezeichen und läuft in Schleife zwischen dem frühesten und dem spätesten markierten Lesezeichen; NVDA sagt die beiden Positionen an. Das hilft beim Durcharbeiten einer schwer verständlichen Passage, einer Redewendung beim Sprachenlernen oder eines Musikstücks, das gerade geübt wird. **Wiederholung beenden** kehrt zur normalen Wiedergabe zurück. Die Wiederholung wird nicht zwischen Sitzungen gespeichert, und beginnt ein anderer Eintrag zu laufen, wird der Wiederholungsbereich ignoriert und nach etwa 20 Sekunden verworfen.

### Den Abschnitt zwischen Lesezeichen als Audioausschnitt speichern

Zwei oder mehr Lesezeichen **desselben Eintrags** mit `.` markieren und dann im Kontextmenü der Lesezeichen **Ausschnitt zwischen markierten Lesezeichen speichern** wählen. Der Befehl schneidet genau den Abschnitt heraus, den der Wiederholungsmodus in Schleife abspielen würde — vom frühesten bis zum spätesten markierten Lesezeichen — und speichert ihn als Audiodatei. Dafür gibt es keine Tastenkombination; der Befehl ist nur im Kontextmenü verfügbar. Der Eintrag muss nicht gerade wiedergegeben werden.

- **Speicherort:** im Aufnahmeordner (dem in den freeAudio-Einstellungen festgelegten, standardmäßig `Documents\freeAudio Recordings`), in einem neuen Unterordner, der nach dem Medium benannt ist: bei einem Podcast der Titel der Folge, bei einem Hörbuch der Buchtitel, bei einem Jukebox-Titel der Dateiname. Zeichen, die Windows in Namen nicht erlaubt, werden ersetzt; der Ordner wird bei Bedarf angelegt.
- **Dateiname:** die Namen des ersten und des letzten markierten Lesezeichens, gefolgt von den beiden Positionen, zum Beispiel `Lesezeichen 1 - Lesezeichen 2 (1.23-4.56).mp3`. Die Positionen verwenden Punkte statt Doppelpunkten, weil Windows in Dateinamen keine Doppelpunkte zulässt. Bei einem Buch mit mehreren Teilen wird der Titel des Teils vorangestellt. Eine vorhandene Datei wird nie überschrieben; stattdessen wird eine Nummer wie `(2)` angehängt.
- **Format:** Der Ausschnitt behält das Originalformat des Eintrags (eine MP3-Datei bleibt MP3, eine M4A-Datei bleibt M4A) und wird ohne Neukodierung geschnitten, sodass kein Qualitätsverlust entsteht. Deshalb liegen die Schnittpunkte am nächstgelegenen Audio-Frame, der um den Bruchteil einer Sekunde von den genauen Positionen der Lesezeichen abweichen kann.
- **Woher das Audio stammt:** Ein Jukebox-Titel wird aus seiner Datei geschnitten. Eine bereits heruntergeladene Podcast-Folge oder ein bereits heruntergeladener Hörbuchteil wird aus der heruntergeladenen Datei geschnitten, andernfalls von seiner Webadresse gelesen. GETEM-Teile benötigen die Anmeldesitzung und werden deshalb zuerst in eine temporäre Datei heruntergeladen, die danach wieder gelöscht wird. Schlägt das Lesen von der Webadresse fehl, lädt freeAudio stattdessen zunächst den ganzen Eintrag herunter.
- **Ansagen:** NVDA sagt „Ausschnitt wird gespeichert…“ beim Start und „Ausschnitt gespeichert: *Dateiname*“ nach Abschluss. Das Speichern läuft im Hintergrund, sodass man weiterhören oder weiterarbeiten kann; lange, von der Webadresse gelesene Einträge können etwas dauern. Wird derselbe Abschnitt bereits gespeichert, meldet der Befehl das, statt eine zweite Kopie zu starten.
- **Voraussetzungen:** Zum Speichern von Ausschnitten wird ffmpeg verwendet, das mit freeAudio mitgeliefert wird. Wird es nicht gefunden, sagt NVDA das; mit der Einstellung **Pfad zu ffmpeg.exe** lässt sich freeAudio auf eine andere Kopie verweisen. Liegen die markierten Lesezeichen weniger als eine halbe Sekunde auseinander, wird nichts gespeichert.

### Wo die Lesezeichendaten liegen

Lesezeichen liegen in `freeAudio_bookmarks.json` im NVDA-Benutzerkonfigurationsordner, Sprachnotizen als `.wav`-Dateien im Ordner `freeAudio_bookmark_audio` daneben. Beides lässt sich sichern oder auf einen anderen Rechner übertragen. Das Löschen eines Lesezeichens löscht auch dessen Sprachnotiz-Datei. Alle Lesezeichen und Sprachnotizen lassen sich mit dem Eintrag **Lesezeichen** im Aufräumdialog auf einmal entfernen — siehe [Aufräumen: Einstellungen zurücksetzen und gespeicherte Daten löschen](#aufräumen-einstellungen-zurücksetzen-und-gespeicherte-daten-löschen).

Jedes Lesezeichen gehört zum Fortsetzungsschlüssel seines Eintrags — der Adresse der Folge, der festen Katalogadresse des Hörbuchteils oder dem Dateipfad des Jukebox-Titels. Eine Jukebox-Datei, die außerhalb von freeAudio verschoben oder umbenannt wird, gilt deshalb als anderer Eintrag und zeigt ihre alten Lesezeichen nicht mehr.

## Transponieren (Tonhöhe verschieben)

Transponieren verschiebt die **Tonhöhe** des Laufenden nach oben oder unten, ohne das **Tempo** zu ändern — das Gegenteil des „Micky-Maus-Effekts“, der beim bloßen Beschleunigen eines Titels entsteht. Das ist praktisch, um die Stimmlage einer bestimmten Sprecherin oder eines Sprechers anzupassen, Musik in eine angenehmere Tonart zu verschieben oder eine Aufnahme schlicht ohrenfreundlicher klingen zu lassen.

Transponieren steht für **Podcasts**, **Hörbücher** und **Jukebox-Titel** zur Verfügung — also für dieselben lokalen, spulbaren, tempofähigen Medien, für die schon die Tastenbefehle zum Wiedergabetempo gelten. Für Live-Radiosender gibt es die Funktion nicht, da sie keine feste Tonhöhe haben, die sich verschieben ließe.

- **`Umschalt+Windows+K`** — hebt die Tonhöhe um einen Schritt an.
- **`Umschalt+Windows+J`** — senkt die Tonhöhe um einen Schritt ab.

Jeder Schritt beträgt **ein Achtel eines Ganztons** — also **0,25 Halbtöne** (ein Ganzton sind 2 Halbtöne, 8 Schritte ergeben also einen Ganzton und 48 Schritte eine Oktave). Der Bereich reicht von **−12,00 bis +12,00 Halbtönen**, also eine volle Oktave nach oben oder unten. Nach jedem Schritt sagt NVDA den neuen Wert an, zum Beispiel „**+1.25 Halbtöne**“; die Rückkehr auf 0,0 wird als „**Normale Tonhöhe**“ angesagt.

Die Transposition bleibt wie das Wiedergabetempo über Titel hinweg erhalten: Einmal während eines Titels eingestellt, beginnt der nächste tempofähige Titel mit derselben Verschiebung, sofern dessen eigenes gespeichertes Audioprofil sie nicht überschreibt. Ein Titel ohne gespeicherten Transpositionswert setzt die Verschiebung wieder auf 0,0 (Normale Tonhöhe) zurück — dieselbe Regel, die schon für das Tempo gilt.

## Lieblingstitel

Ist die Option **Lieblingstitel in einer Textdatei speichern** aktiv, werden Titelinfos, die durch dreimaliges Drücken von `Strg+Windows+I` in die Zwischenablage kopiert werden, zusätzlich Zeile für Zeile an `Dokumente\freeAudio Recordings\likedSongs.txt` angehängt.

Bei Sendern mit ICY-Metadaten werden Titel und Interpret direkt gespeichert. Bei Sendern ohne ICY-Metadaten landet das Ergebnis der Shazam-Erkennung in derselben Datei — beide Quellen teilen sich also eine Liste. Die Datei entsteht automatisch, falls sie noch nicht existiert; jeder Eintrag wird ans Ende angehängt, frühere Einträge bleiben erhalten.

## Registerkarte „Lieblingstitel“

Die Registerkarte **Lieblingstitel** im Senderbrowser zeigt alle in `likedSongs.txt` gesammelten Titel. Die Liste wird bei jedem Öffnen der Registerkarte automatisch neu aus der Datei geladen. Ein Rechtsklick auf einen Titel — oder die Kontextmenütaste bzw. `Umschalt+F10` bei ausgewähltem Titel — öffnet ein Kontextmenü mit denselben Aktionen wie unten beschrieben.

Ein **Filter**-Feld über der Liste engt die angezeigten Titel in Echtzeit ein. Bei Eingabe eines beliebigen Teils von Titel oder Interpret aktualisiert sich die Liste bei jedem Tastendruck sofort. Nach jeder Änderung sagt NVDA die Zahl der Treffer an. Die `Pfeil nach unten`-Taste im Filterfeld setzt den Fokus direkt in die Liste.

Ist ein Titel in der Liste ausgewählt, stehen folgende Aktionen bereit:

- **Auf Spotify abspielen:** Versucht, die Spotify-Anwendung direkt zu öffnen. Ist sie nicht installiert, wird auf die Spotify-Website ausgewichen und der erste Treffer automatisch abgespielt.
- **Auf YouTube abspielen (`Alt+O`):** Sucht den ausgewählten Titel bei YouTube und öffnet die Ergebnisse im Standardbrowser.
- **Songtext anzeigen:** Holt und zeigt den Songtext zum ausgewählten Titel. Die Texte stammen von [lrclib.net](https://lrclib.net) (kostenlos, ohne Konto). Während die Suche im Hintergrund läuft, erklingt kurz die Meldung „Songtext wird abgerufen…“. Wird ein Text gefunden, öffnet er sich in einem schreibgeschützten Dialog, wo er sich mit NVDA lesen und in die Zwischenablage kopieren lässt. Findet sich keiner, sagt NVDA das an. Während ein Abruf läuft, ist die Schaltfläche vorübergehend deaktiviert, um Doppelanfragen zu vermeiden.
- **Entfernen (`Alt+F`):** Löscht den ausgewählten Titel aus `likedSongs.txt` und aktualisiert die Liste. Die `Entf`-Taste löst bei Fokus auf der Liste dieselbe Aktion aus. Mehrere Titel lassen sich auch markieren und gemeinsam entfernen — siehe [Mehrere Einträge markieren und entfernen](#mehrere-einträge-markieren-und-entfernen) unter „Favoriten“.
- **Aktualisieren (`Alt+E`):** Lädt die Liste neu aus der Datei.

Die Schaltflächen für Spotify, YouTube, Songtext und Entfernen sind nur aktiv, wenn in der Liste ein echter Titel ausgewählt ist.

### Songtext-Dienst

freeAudio bezieht Songtexte von [lrclib.net](https://lrclib.net) — einer kostenlosen, offenen Datenbank ohne API-Schlüssel und ohne Konto. Beim Nachschlagen wird die in `likedSongs.txt` gespeicherte Titelzeile zerlegt und mit zunehmend lockereren Abfragen gesucht, bis ein Text gefunden ist:

1. Genaue Übereinstimmung mit vollem Interpretennamen und bereinigtem Titel (störende Zusätze wie „Remastered“, „Live“ oder Jahresangaben werden vor der Suche entfernt).
2. Genaue Übereinstimmung mit vollem Interpretennamen und ursprünglichem Titel (falls die Bereinigung ihn verändert hat).
3. Genaue Übereinstimmung nur mit dem ersten Interpretennamen und dem bereinigten Titel (für Angaben mit mehreren Interpreten, etwa „Interpret A & Interpret B“).
4. Unscharfe Suche mit dem ersten Interpretennamen und dem bereinigten Titel.
5. Unscharfe Suche mit der rohen Titelzeile als letzter Rückfallebene.

Liegt ein einfacher Songtext vor, wird er unverändert angezeigt. Gibt es nur zeitsynchrone LRC-Texte, werden die Zeitmarken entfernt und der reine Text gezeigt. Instrumentalstücke werden als nicht gefunden gemeldet.

## Einstellungen

Die folgenden Optionen lassen sich unter NVDA-Menü → Optionen → Einstellungen → freeAudio anpassen:

| Option | Beschreibung |
|---|---|
| Stimme für die Titelansage | Legt fest, ob automatisch angesagte Titelwechsel über die NVDA-Sprachausgabe oder über eine ausgewählte SAPI5-Stimme gesprochen werden. |
| SAPI5-Stimme | Steht **Stimme für die Titelansage** auf SAPI5, wird hier die verwendete SAPI5-Stimme gewählt. Die Liste wird im Hintergrund aus den auf dem System installierten Stimmen gefüllt. |
| Audio-Ausgabegerät | Legt das Ausgabegerät für die Radiowiedergabe fest. Die Liste enthält alle BASS-tauglichen Geräte des Systems sowie den Eintrag „Systemstandard“. Änderungen greifen sofort beim Speichern; ist das gewählte Gerät getrennt, weicht das Add-on automatisch auf den Systemstandard aus und sagt den Wechsel an. |
| Aktualisierungsmodus für Audiogeräte | Steuert, wie freeAudio die BASS-Gerätenummern auffrischt. Der Modus **Zuverlässig** (Voreinstellung) prüft die Geräte live und verfolgt Änderungen bei Bluetooth und USB genauer, macht Gerätewechsel aber etwas langsamer. Der Modus **Schnell** verwendet die aktuelle BASS-Geräteliste und ist flotter, dafür können Gerätenummern veraltet bleiben, bis BASS oder NVDA neu startet. |
| Lautstärke | Legt die Startlautstärke des Add-ons fest (0–100). Während der Wiedergabe kann `Strg+Windows+↑` die Lautstärke bis 200 anheben, die hier gespeicherte Startlautstärke ist aber auf 100 begrenzt. |
| Audioeffekte | Legt fest, welche Effekte (Chorus, Kompressor, Verzerrung, Echo, Flanger, Gargle, Hall, Seltsam und die drei EQ-Anhebungen) beim NVDA-Start oder beim Start eines Senders aktiv sind. Mehrere Effekte lassen sich gleichzeitig anhaken, passend zur Effektliste im Senderbrowser. |
| EQ-Verstärkung (Bass / Höhen / Stimme) | Legt die Verstärkung in dB für jedes EQ-Band fest (−15 bis +15). Diese Werte gelten, sobald der zugehörige EQ-Effekt aktiv ist, und werden global gespeichert. Abweichende Werte je Sender lassen sich über die Schaltfläche **Audioprofil speichern** auf der Registerkarte „Favoriten“ hinterlegen. |
| Übergang beim Senderwechsel | Steuert das Verhalten beim Wechsel zwischen **Live-Radiosendern**. **Harter Schnitt** (Voreinstellung) beendet den vorherigen Sender unmittelbar vor dem Start des neuen. **Kurze Überblendung (1 Sekunde)** und **Normale Überblendung (2 Sekunden)** starten den neuen Sender sofort und lückenlos und blenden den vorherigen im Hintergrund langsam aus, sobald der neue Stream bestätigt läuft. **Sendersuchlauf-Geräusch** beendet den vorherigen Sender sofort und spielt vor dem Start des neuen einen Suchlaufklang ab. Bei „Harter Schnitt“ ohne Wirkung und ohne Leistungseinbußen. Gilt nicht für Podcasts, Hörbücher und Jukebox-Titel — deren Fortsetzen spielt unabhängig von dieser Einstellung stets den eigenen kurzen Kassettenklang ab; siehe [Details zur Podcast-Wiedergabe](#details-zur-podcast-wiedergabe). |
| Letzten Sender beim NVDA-Start fortsetzen | Aktiviert, startet der zuletzt gehörte Sender bei jedem NVDA-Start automatisch neu. |
| Titelwechsel automatisch ansagen (ICY-Metadaten) | Aktiviert, liest NVDA bei Sendern mit ICY-Metadaten jeden neuen Titelnamen automatisch vor. Auch der erste Titel wird beim Wechsel zu einem neuen Sender sofort angesagt. Standardmäßig deaktiviert. |
| Meldungen stummschalten | Aktiviert, sagt NVDA weder Senderwechsel noch Änderungen des Wiedergabezustands (Start, Pause, Stopp) noch Aufnahmeereignisse (gestartet, gestoppt, beendet) an. Fehlermeldungen, Rückmeldungen zu Favoriten, Ergebnisse der Musikerkennung und Update-Hinweise bleiben davon unberührt. Lässt sich auch im laufenden Betrieb über eine noch nicht belegte Tastenzuordnung umschalten. Standardmäßig deaktiviert. |
| freeAudio-Meldungen auf der Braillezeile anzeigen | Aktiviert, gibt freeAudio seine Meldungen zusätzlich direkt auf der Braillezeile aus. Praktisch für Titelnamen, Senderwechsel, Wiedergabezustand und Lautstärkeänderungen. Standardmäßig deaktiviert. |
| Timeshift-Puffer aktivieren (Live-Radio zurückspulen) | Schaltet die Rückspulfunktion (`Strg+Windows+J`/`Strg+Windows+K`) ein oder aus und lässt die Hintergrundaufzeichnung von rund 45 Sekunden bis zur **Dauer des Timeshift-Puffers** anwachsen. Eine kleine Hintergrundaufzeichnung des laufenden Senders läuft immer, auch bei ausgeschalteter Option — siehe den Hinweis im Abschnitt **Timeshift (Live-Radio zurückspulen)** weiter oben. Lässt sich auch sofort mit `Strg+Windows+T` umschalten. Standardmäßig deaktiviert — alle Einzelheiten stehen im Abschnitt **Timeshift (Live-Radio zurückspulen)** weiter oben. Ohne Wirkung auf Podcasts und Hörbücher. |
| Dauer des Timeshift-Puffers | Legt die Höchstlänge des Rückspulpuffers fest. Zur Wahl stehen 10 Minuten bis 5 Stunden. Längere Puffer belegen mehr temporären Speicherplatz. |
| Timeshift-Puffer beim Senderwechsel oder Stopp im Aufnahmeordner speichern | Speichert bei aktiviertem Timeshift-Puffer den Puffer des verlassenen Senders im Aufnahmeordner, statt ihn zu löschen; die Datei wird wie eine Sofortaufnahme benannt, und es gilt **Ausgabeformat der Aufnahme**. Gilt beim Senderwechsel und beim Stoppen mit `Strg+Windows+S` und ist nur verfügbar, solange der Timeshift-Puffer aktiviert ist. Puffer unter 10 Sekunden werden nicht gespeichert. Standardmäßig ausgeschaltet — siehe [Puffer beim Senderwechsel oder Stopp speichern](#puffer-beim-senderwechsel-oder-stopp-speichern). |
| Lieblingstitel in einer Textdatei speichern | Aktiviert, werden Titelinfos, die durch dreimaliges Drücken von `Strg+Windows+I` in die Zwischenablage kopiert werden, zusätzlich an `Dokumente\freeAudio Recordings\likedSongs.txt` angehängt. Liegen keine ICY-Metadaten vor, landet das Ergebnis der Shazam-Erkennung in derselben Datei. Standardmäßig deaktiviert. |
| Wenn Strg+Windows+P ohne laufende Wiedergabe gedrückt wird | Legt fest, was bei diesem Tastenbefehl geschieht, wenn nichts läuft: den zuletzt gehörten Sender starten oder die Favoritenliste öffnen. |
| Wenn Strg+Windows+P zweimal gedrückt wird | Legt fest, was bei zweimaligem Drücken kurz hintereinander geschieht: nichts tun, die Favoritenliste öffnen, die Registerkarte „Aufnahme“ oder die Registerkarte „Timer“ öffnen. Bei „Nichts tun“ reagiert schon der erste Druck ohne Verzögerung. |
| Wenn Strg+Windows+P dreimal gedrückt wird | Legt fest, was bei dreimaligem Drücken kurz hintereinander geschieht: nichts tun, die Favoritenliste öffnen, die Sendersuche öffnen, die Registerkarte „Aufnahme“ oder die Registerkarte „Timer“ öffnen. |
| Beim Start automatisch nach Updates suchen | Aktiviert, läuft bei jedem NVDA-Start eine Update-Prüfung im Hintergrund; bei einer neuen Version folgt ein Hinweis. Deaktiviert, unterbleiben die automatischen Prüfungen, die manuelle Prüfung bleibt aber möglich. |
| Jetzt nach Updates suchen | Eine Schaltfläche, die sofort nach einer neuen Version sucht, auch wenn die automatischen Prüfungen abgeschaltet sind. Während der Prüfung lautet ihre Beschriftung „Prüfung läuft...“. |
| Pfad zu ffmpeg.exe | Pfad zu der ffmpeg.exe, die für die Musikerkennung und zum Speichern von Audioausschnitten zwischen Lesezeichen verwendet wird. Bleibt das Feld leer, wird automatisch eine ffmpeg.exe aus dem Add-on-Ordner genutzt. |
| Aufnahmeordner | Legt fest, wohin aufgenommene Dateien gespeichert werden. Bleibt das Feld leer, gilt der Standardort `Dokumente\freeAudio Recordings\`. Eine Schaltfläche zum Durchsuchen öffnet die Ordnerauswahl. Änderungen greifen sofort nach dem Speichern. |
| Module | Eine Liste zum Anhaken der optionalen Teile von freeAudio: **Podcasts**, **Hörbücher** und **Jukebox**. Standardmäßig sind alle drei aktiv. Wird einer abgewählt, verschwinden seine Registerkarte aus dem Senderbrowser und seine Befehle aus dem Dialog „Tastenzuordnungen“ von NVDA, ohne dass dort Gespeichertes gelöscht wird (Abos, Bibliothek, Jukebox-Liste); erneutes Anhaken bringt alles zurück. Änderungen greifen beim nächsten Öffnen des Senderbrowsers. |
| Bei der Jukebox-Suche auch Netzlaufwerke einbeziehen | Aktiviert, durchsucht **Auf Datenträgern suchen** in der Jukebox auch Netzlaufwerke. Standardmäßig deaktiviert, weil die Suche auf einer Netzwerkfreigabe Minuten dauern oder hängen kann, wenn die Freigabe nicht erreichbar ist. |
| Hörbuch-Quellen | Eine Liste zum Anhaken, welche Hörbuchquellen (**GETEM**, **LibriVox**, **Project Gutenberg**, **Internet Archive**) durchsucht und auf der Registerkarte „Hörbücher“ angezeigt werden. Standardmäßig sind alle vier aktiv. Wird eine Quelle abgewählt, verschwinden ihre Bücher aus den zusammengeführten Suchergebnissen und aus der Bibliotheksliste, ohne dass bereits Aufgenommenes gelöscht wird — siehe [Hörbücher (GETEM, LibriVox, Project Gutenberg und Internet Archive)](#hörbücher-getem-librivox-project-gutenberg-und-internet-archive). |
| GETEM-Benutzername / GETEM-Passwort | Die Zugangsdaten der [GETEM](https://getem.boun.edu.tr/)-Hörbuchmitgliedschaft, nötig zum Streamen oder Herunterladen des Audios eines Buchs — siehe [Anmelden](#anmelden). Sie liegen verschlüsselt auf der Festplatte, über die Windows-Datenschutz-API und gebunden an das Windows-Benutzerkonto; im Klartext werden sie nie gespeichert. Beide Felder leeren und speichern entfernt hinterlegte Zugangsdaten. LibriVox und Project Gutenberg brauchen kein Konto und haben kein entsprechendes Feld. |
| Ausgabeformat der Aufnahme | Behält den Originalstream, extrahiert das Audio ohne Codec-Wechsel oder wandelt fertige Aufnahmen in MP3 um. Voreingestellt ist das Originalformat des Streams. |
| MP3-Bitrate der Aufnahme | Legt die Bitrate fest, wenn als Ausgabeformat MP3 gewählt ist. Voreingestellt sind 128 kb/s. |
| Prüfung der Internetverbindung vor der Wiedergabe deaktivieren | Empfohlen, wenn der Start eines Senders spürbar verzögert einsetzt. Auch bei blockiertem DNS hilfreich. |
| Aufräumen: Einstellungen zurücksetzen und gespeicherte Daten löschen... | Eine Schaltfläche, die einen Dialog zum Zurücksetzen der freeAudio-Einstellungen und zum Löschen der gespeicherten Daten öffnet — siehe [Aufräumen: Einstellungen zurücksetzen und gespeicherte Daten löschen](#aufräumen-einstellungen-zurücksetzen-und-gespeicherte-daten-löschen). |

### Aufräumen: Einstellungen zurücksetzen und gespeicherte Daten löschen

Die Schaltfläche **Aufräumen: Einstellungen zurücksetzen und gespeicherte Daten löschen...** am unteren Rand der freeAudio-Einstellungsseite öffnet den Dialog **Einstellungen zurücksetzen / gespeicherte Daten löschen**. Er führt als Kontrollfelder auf, was freeAudio im NVDA-Konfigurationsordner speichert. **Standardmäßig ist nichts angehakt.** Jeder Eintrag zeigt, wie viel Platz er belegt, oder „nichts gespeichert“:

- **Einstellungen** — auf Standard zurücksetzen. Der Aufnahmeordner und die Option **Lieblingstitel in einer Textdatei speichern** bleiben erhalten.
- **Favoriten**
- **Zwischengespeicherte Senderliste** — wird bei Bedarf neu geladen.
- **Podcast-Abos**
- **Hörbuchbibliotheken** — GETEM, LibriVox, Project Gutenberg und Internet Archive.
- **Gespeicherte GETEM-Anmeldedaten** — Benutzername und Passwort.
- **Jukebox-Liste** — die Musikdateien selbst werden nicht gelöscht.
- **Gespeicherte Fortsetzungspositionen** — Podcasts, Hörbücher und Jukebox-Ordner.
- **Lesezeichen** — alle Lesezeichen samt Text- und Sprachnotiz.
- **Sleeptimer und Wecker**
- **Geplante Aufnahmen** — die Aufnahmen selbst werden nicht gelöscht.

**Alle auswählen** hakt alle Einträge an. **Ausgewählte zurücksetzen / löschen** führt die Auswahl aus; ist nichts angehakt, sagt freeAudio „Es ist nichts ausgewählt.“ **Abbrechen** (oder `Escape`) schließt den Dialog, ohne etwas zu tun.

Bevor etwas geändert wird, listet freeAudio die angehakten Einträge auf, warnt, dass sich das nicht rückgängig machen lässt, und bittet um Bestätigung; voreingestellt ist **Nein**. Danach meldet eine Nachricht „Fertig.“ oder nennt die Einträge, die sich nicht entfernen ließen — meist, weil eine Datei in Benutzung ist. Ist der Senderbrowser beim Löschen gespeicherter Daten geöffnet, wird er geschlossen und beim nächsten Öffnen aus den verbliebenen Daten neu aufgebaut.

Aufnahmen, der Aufnahmeordner und die Textdatei der Lieblingstitel werden **nie** angetastet, und ein Zurücksetzen der Einstellungen führt nicht dazu, dass freeAudio erneut Daten aus dem früheren Add-on FreeRadio übernimmt.

Nach einem Zurücksetzen der Einstellungen werden die noch auf der Einstellungsseite angezeigten Werte beim Drücken von OK nicht gespeichert und können das Zurücksetzen daher nicht rückgängig machen. Ein Neustart von NVDA wird empfohlen, damit alle Einstellungen wirksam werden.

## Meldungen stummschalten

Ist **Meldungen stummschalten** in den Einstellungen aktiv, unterdrückt NVDA folgende automatische Ansagen:

- Sendername beim Start eines neuen Senders
- Änderungen des Wiedergabezustands: Start, Pause, Stopp
- Obligato-Modus: gestartet / beendet
- Aufnahmeereignisse: gestartet, gestoppt, beendet (Sofort-, Titel-, Alle-Titel- und geplante Aufnahmen)
- ICY-Titelansagen, selbst wenn **Titelwechsel automatisch ansagen** ebenfalls aktiv ist
- Der Hinweis, dass ein Sender in einem besonderen Kompatibilitätsmodus läuft (siehe [Wiedergabe](#wiedergabe))

Bewusst **nicht** betroffen sind: Fehlermeldungen, Rückmeldungen zu Favoriten (hinzugefügt / bereits vorhanden), Ergebnisse der Musikerkennung und Update-Hinweise.

Die Einstellung lässt sich unter NVDA-Menü → Optionen → Einstellungen → freeAudio ändern oder jederzeit sofort über eine noch nicht belegte Tastenzuordnung umschalten (zuweisbar unter NVDA-Menü → Optionen → Tastenzuordnungen → freeAudio). Beim Umschalten bestätigt NVDA einmalig mit „Meldungen stummgeschaltet“ bzw. „Meldungen wieder aktiv“.

## Titelwechsel automatisch ansagen

Ist die Option **Titelwechsel automatisch ansagen** in den Einstellungen aktiv, prüft freeAudio den ICY-Metadatenstrom des laufenden Senders etwa alle 5 Sekunden im Hintergrund. Bei einem Titelwechsel liest NVDA den neuen Titel automatisch vor — ganz ohne Tastendruck.

Beim Wechsel zu einem neuen Sender wird die erste Titelinfo angesagt, sobald die Verbindung steht. Sendet ein Sender keine ICY-Metadaten, bleibt es still, und die Titelinfo des vorherigen Senders wird nicht wiederholt.

Diese Funktion ist standardmäßig deaktiviert und lässt sich unter NVDA-Menü → Optionen → Einstellungen → freeAudio umschalten.

## Wiedergabe

freeAudio verwendet **BASS** als einziges Wiedergabe-Backend für alles — Internetradio, Podcasts, Hörbücher und Jukebox-Titel. Eine gesonderte Installation ist nicht nötig, BASS liegt dem Add-on bei. VLC, PotPlayer oder Windows Media Player verwendet freeAudio nicht.

BASS reicht den Ton direkt an den Windows-Audiostapel weiter und erscheint im Windows-Lautstärkemixer als eigenständige Audioquelle namens „pythonw.exe“, getrennt von NVDA. Der freeAudio-Ton fließt damit auf einem völlig eigenen Kanal neben der NVDA-Sprachausgabe: Das Radio setzt nicht aus, mischt sich nicht ein und wird von den Audioeinstellungen von NVDA nicht beeinflusst, während NVDA spricht. Die Radiolautstärke lässt sich im Windows-Lautstärkemixer unabhängig von NVDA regeln. Unterstützt werden HTTP, HTTPS und die meisten eingebetteten Streamformate.

Podcast-Folgen, Hörbuchkapitel und Jukebox-Titel laufen über BASS, weil es den Stream als spulbare Datei öffnen kann (selbst während des Ladens). Das erlaubt genaue Positionsverfolgung, abgestuftes Zurück- und Vorspringen, Wiedergabetempo, Transponieren und das Fortsetzen. Audio-Spiegelung, Timeshift sowie Springen und Fortsetzen bei Podcasts, Hörbüchern und Jukebox-Titeln beruhen alle auf BASS und stehen stets zur Verfügung.

**HLS-Sender, die einen Kompatibilitätsmodus brauchen:** Einige HLS-Sender (`.m3u8`) verpacken ihr Audio so, dass BASS es nicht flüssig lesen kann — der Stream wird ständig neu geöffnet, was wie dauerndes Ruckeln klingt. Bei diesen Sendern (derzeit die Radiostreams von ABC Australien) verpackt freeAudio dasselbe Audio automatisch und ohne Neucodierung in eine herkömmliche Form und spielt diese stattdessen ab; dafür dient ein kleiner Server, der nur auf dem eigenen Computer läuft. Einzurichten ist nichts. Beim ersten Abspielen eines solchen Senders nach dem NVDA-Start sagt NVDA „Dieser Sender läuft in einem besonderen Wiedergabemodus, damit die Wiedergabe nicht ruckelt.“ an. Diese Ansage richtet sich nach der Einstellung **Meldungen stummschalten**.

## Update-Prüfung

freeAudio sucht über GitHub automatisch nach neuen Versionen.

**Automatische Prüfung:** Läuft 15 Sekunden nach dem NVDA-Start unbemerkt im Hintergrund. Gibt es eine neue Version, folgt ein Hinweis; gibt es keine, erscheint keine Meldung.

**Manuelle Prüfung:** Lässt sich bei Bedarf über NVDA-Menü → Werkzeuge → freeAudio → **Nach Updates suchen…** anstoßen. Auf diesem Weg wird das Ergebnis auch dann angesagt, wenn die Version bereits aktuell ist.

**Wenn ein Update gefunden wird:** Ein Dialog nennt die neue Versionsnummer und die installierte Version.

- Liegt bei der GitHub-Veröffentlichung eine direkt herunterladbare `.nvda-addon`-Datei bereit, erscheint eine Schaltfläche **Installieren**. Nach der Bestätigung lädt die Datei im Hintergrund, NVDA meldet den Beginn des Downloads, und das Installationsfenster von NVDA öffnet sich automatisch.
- Fehlt ein direkter Downloadlink, erscheint eine Schaltfläche **Seite öffnen**, und die GitHub-Veröffentlichungsseite öffnet sich im Standardbrowser.

**Automatische Prüfungen abschalten:** Die Option **Beim Start automatisch nach Updates suchen** unter NVDA-Menü → Optionen → Einstellungen → freeAudio deaktivieren.

## Dank und Mitwirkende

* **Ursprüngliche Grundlage und Konzepte:** Herzlicher Dank an **Gary Mp** ([GaryMp/freeradio](https://github.com/GaryMp/freeradio)) für die ursprünglichen Konzepte des Radio-Add-ons und die grundlegenden Strukturen der Favoritenverwaltung, die diesem Projekt als Fundament dienten.
* **KI- und LLM-Werkzeuge:** Dankbare Anerkennung für moderne LLM-Werkzeuge (darunter Claude, ChatGPT und Gemini), die bei Entwicklung, Code-Überarbeitung und Umsetzung der Funktionen geholfen haben.
* **Verzeichnisdienst:** Das Senderverzeichnis stammt von der [Radio-Browser-API](https://www.radio-browser.info/).
* **Community:** Herzlicher Dank an alle Mitglieder der NVDA-Community und an alle Übersetzenden für ihre fortwährende Unterstützung, ihre Rückmeldungen und ihre Beiträge zur Lokalisierung.

## Lizenz

GPL v2