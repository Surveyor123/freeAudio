# freeAudio — dodatek do NVDA

freeAudio to pełnowartościowy dodatek do czytnika ekranu NVDA, łączący radio internetowe, podcasty, audiobooki i lokalny jukebox. To, co zaczęło się jako prosty sposób na odtwarzanie internetowych stacji radiowych, wyrosło na kompletne, w pełni dostępne centrum słuchania — każdy ekran, okno dialogowe i kontrolka zostały zaprojektowane od podstaw z myślą o obsłudze klawiaturą i czytnikiem ekranu, bez konieczności użycia myszy w jakimkolwiek momencie.

## Co potrafi freeAudio

- **Radio internetowe** — przeglądaj i wyszukuj ponad 50 000 stacji z katalogu [Radio Browser](https://www.radio-browser.info/), z wynikami uzupełnianymi o TuneIn i iHeartRadio. Zapisuj ulubione, zmieniaj ich kolejność i przechodź do dowolnej z nich globalnym skrótem klawiszowym z dowolnego miejsca w systemie Windows — zobacz [Katalog Radio Browser](#katalog-radio-browser) i [Ulubione](#ulubione).
- **Podcasty** — subskrybuj dowolny kanał RSS/Atom albo przeszukuj katalog podcastów Apple i odsłuchuj odcinki przed subskrypcją. Pozycja odtwarzania jest zapisywana automatycznie i wznawiana w miejscu, w którym skończyłeś — zobacz [Podcasty](#podcasty).
- **Audiobooki** — wyszukuj, odtwarzaj i pobieraj książki z czterech źródeł: [GETEM](https://getem.boun.edu.tr/), biblioteki cyfrowej Uniwersytetu Boğaziçi dla osób niewidomych i słabowidzących; [LibriVox](https://librivox.org/), projektu audiobooków z domeny publicznej czytanych przez wolontariuszy; Open Audiobook Collection Project Gutenberg; oraz audiobooków w [Internet Archive](https://archive.org/), w tym wielu w innych językach. Konta wymaga tylko GETEM. Dzieła wieloczęściowe są automatycznie wznawiane w miejscu, w którym skończyłeś — zobacz [Audiobooki (GETEM, LibriVox, Project Gutenberg i Internet Archive)](#audiobooki-getem-librivox-project-gutenberg-i-internet-archive).
- **Lokalny Jukebox** — wyszukuj pliki audio zapisane na dowolnym podłączonym dysku według nazwy pliku albo zbuduj osobistą bibliotekę plików i folderów i odtwarzaj je z tymi samymi narzędziami wznawiania, przewijania, prędkości i wysokości dźwięku, których używają podcasty i audiobooki — zobacz [Lokalny Jukebox](#lokalny-jukebox).
- **Zakładki** — Wstaw zakładkę w bieżącym miejscu dowolnej części audiobooka, odcinka podcastu lub utworu z jukeboksa, a później wróć do niej w każdej chwili. Zakładka może zawierać notatkę tekstową lub nagraną notatkę głosową, odtwarzaną, gdy odtwarzanie dojdzie do tego miejsca; można też powtarzać fragment między dwiema zakładkami lub zapisać go jako plik audio — zob. [Zakładki](#zakładki).
- **Nagrywanie** — Nagrywaj to, co gra, natychmiast, nagraj pojedynczy utwór od początku do końca, nagrywaj każdy utwór ze stacji do osobnego pliku, dopóki nie zatrzymasz nagrywania, albo zaplanuj nagrania jednorazowe i cykliczne — a wszystko to bez przerywania odtwarzania — zob. [Nagrywanie](#nagrywanie).
- **Time-shift (cofanie radia na żywo)** — wstrzymuj i cofaj stację na żywo jak w DVR, a następnie wracaj do transmisji na żywo, kiedy chcesz — zobacz [Time-shift (cofanie radia na żywo)](#time-shift-cofanie-radia-na-żywo). Bufor możesz opcjonalnie zachować jako nagranie przy zmianie stacji lub zatrzymaniu.
- **Rozpoznawanie muzyki i polubione utwory** — rozpoznawaj utwory bez metadanych za pomocą rozpoznawania opartego na Shazam, zapisuj polubione utwory do pliku tekstowego i wyszukuj ich teksty — zobacz [Rozpoznawanie muzyki](#rozpoznawanie-muzyki) i [Polubione utwory](#polubione-utwory).
- **Profile audio i efekty** — zapisuj osobne ustawienia głośności, efektów, EQ i prędkości odtwarzania dla każdej stacji, podcastu, audiobooka lub utworu z jukeboksa oraz stosuj efekty w czasie rzeczywistym (Chorus, Pogłos, wzmocnienia EQ i inne) przez backend BASS — zobacz [Profil audio stacji](#profil-audio-stacji).
- **Transpozycja (zmiana wysokości dźwięku)** — podwyższaj lub obniżaj wysokość dźwięku podcastów, audiobooków i utworów z jukeboksa bez zmiany ich prędkości, za pomocą dołączonego komponentu `bass_fx` — zobacz [Transpozycja (zmiana wysokości dźwięku)](#transpozycja-zmiana-wysokości-dźwięku).
- **Kopia dźwięku** — wysyłaj ten sam strumień jednocześnie na dwa urządzenia wyjściowe audio, na przykład na głośniki i słuchawki — zobacz [Kopia dźwięku](#kopia-dźwięku).
- **Tryb Obligato (muzyka w tle)** — odtwarzaj w pętli wybraną ulubioną stację cicho w tle, na własnym urządzeniu wyjściowym i z własną głośnością, niezależnie od tego, co gra (lub nie gra) jako główne media — zobacz [Tryb Obligato](#tryb-obligato).
- **Timery** — zaplanuj rozpoczęcie odtwarzania ulubionej stacji lub zatrzymanie odtwarzania o określonej godzinie — zobacz [Timer](#timer).
- **Warstwa poleceń** — opcjonalny tryb klawiatury, w którym pojedyncze klawisze bez modyfikatorów sterują freeAudio z dowolnego miejsca w systemie Windows, z sterowaniem odtwarzaniem w stylu Winampa (`Z` `X` `C` `V` `B`) i wszystkimi skrótami okna dostępnymi bez jego otwierania — zobacz [Warstwa poleceń](#warstwa-poleceń).
- **Głęboki dostęp z klawiatury i brajla** — każda funkcja jest dostępna wyłącznie z klawiatury, z globalnymi skrótami działającymi z dowolnego miejsca w systemie Windows (w tym `Ctrl+Win+F3` / `Ctrl+Win+F4` do przeskakiwania między stacjami, odcinkami, książkami i utworami bez otwierania okna), bezpośrednimi skrótami do poszczególnych ulubionych stacji, pozycji Jukeboksa i audiobooków oraz opcjonalnym wyjściem brajlowskim dla wszystkich komunikatów głosowych freeAudio.

## Katalog Radio Browser

freeAudio używa otwartej bazy [Radio Browser](https://www.radio-browser.info/) jako katalogu stacji. Radio Browser to bezpłatny katalog zarządzany przez społeczność, zawierający ponad 50 000 internetowych stacji radiowych z całego świata. Nie wymaga rejestracji ani konta, a jego API jest otwarte dla wszystkich. Każda stacja zawiera adres, kraj, gatunek, język i informacje o przepływności; stacje są sortowane według głosów użytkowników. freeAudio łączy się z tym API przez serwery lustrzane w Niemczech, Holandii i Austrii; jeśli jeden serwer jest niedostępny, automatycznie przełącza się na następny.

Aby przeglądarka pozostawała responsywna i nie obciążała API przy każdym wyszukiwaniu lub zmianie kraju, freeAudio przechowuje na dysku lokalną kopię (cache) katalogu stacji. Ta kopia jest automatycznie odświeżana w tle według okresowego harmonogramu, więc wyświetlana lista jest zwykle już aktualna bez żadnego działania z Twojej strony. W dowolnym momencie możesz też wymusić natychmiastową ponowną synchronizację przyciskiem **Aktualizuj listę stacji** — zobacz [Przeglądarka stacji](#przeglądarka-stacji) poniżej.

## Dodawanie stacji do Radio Browser

Jeśli szukanej stacji nie ma w katalogu Radio Browser, możesz dodać ją samodzielnie na stronie [https://www.radio-browser.info/add](https://www.radio-browser.info/add). Konto ani rejestracja nie są potrzebne.

Wypełnij formularz na tej stronie:

- **Stream URL** *(wymagane)* — bezpośredni adres URL strumienia audio, kończący się na przykład na `.mp3`, `.aac`, `.ogg` lub podobnie. Nie jest to adres strony internetowej stacji, tylko surowy adres strumienia, który można wkleić do odtwarzacza multimedialnego. Większość stacji publikuje go na swojej stronie albo w sekcji „Słuchaj na żywo”.
- **Station name** *(wymagane)* — nazwa stacji, która ma pojawić się w katalogu.
- **Homepage** — adres strony internetowej stacji.
- **Country and language** — wybierz kraj i język nadawania z list rozwijanych.
- **Tags** — słowa kluczowe gatunku lub tematu, rozdzielone przecinkami, na przykład `news`, `jazz`, `classical`. Są używane do wyszukiwania i filtrowania.
- **Logo URL** — bezpośredni link do obrazu logo stacji, jeśli jest dostępny.

Po wysłaniu stacja zostanie sprawdzona i dodana do publicznego katalogu. Po zaakceptowaniu pojawi się automatycznie w wyszukiwaniu i listach krajów freeAudio, ponieważ katalog jest odświeżany z aktywnego API.

## Wymagania

- NVDA 2025.1 lub nowszy
- Windows 10 lub nowszy
- Połączenie z internetem

## Instalacja

Pobierz plik `.nvda-addon`, naciśnij na nim Enter i uruchom NVDA ponownie, gdy pojawi się taka prośba.

## Skróty klawiszowe

Wszystkie skróty można zmienić w menu NVDA → Preferencje → Zdarzenia wejścia → freeAudio. Skróty działają z dowolnego miejsca, niezależnie od tego, które okno ma fokus.

Niektóre z tych skrótów pokrywają się ze skrótami używanymi przez sam system Windows. Jeśli wolisz zachować skrót systemu Windows bez zmieniania skrótu freeAudio, naciśnij `NVDA+F2` (przepuść następny klawisz) tuż przed daną kombinacją klawiszy — NVDA przekaże tę jedną kombinację bezpośrednio do systemu Windows, zamiast przechwytywać ją dla freeAudio.

| Skrót | Funkcja | Opis |
|---|---|---|
| `Ctrl+Win+R` | Otwórz przeglądarkę stacji | Otwiera okno przeglądarki, jeśli jest zamknięte, albo przenosi je na wierzch, jeśli jest już otwarte. |
| `Ctrl+Win+F` | Otwórz kartę Ulubione | Otwiera lub przywraca przeglądarkę stacji, wybiera Ulubione i ustawia fokus na liście stacji. |
| `Ctrl+Win+O` | Otwórz kartę Podcasty | Otwiera przeglądarkę stacji (jeśli jest zamknięta) albo przenosi ją na wierzch i przełącza bezpośrednio na kartę **Podcasty**. |
| `Ctrl+Win+L` | Otwórz kartę Audiobooki | Otwiera przeglądarkę stacji (jeśli jest zamknięta) albo przenosi ją na wierzch i przełącza bezpośrednio na kartę **Audiobooki**. |
| `Ctrl+Win+U` | Otwórz kartę Jukebox | Otwiera przeglądarkę stacji (jeśli jest zamknięta) albo przenosi ją na wierzch i przełącza bezpośrednio na kartę **Jukebox**, z fokusem w polu wyszukiwania na urządzeniach. |
| `Ctrl+Win+P` | Wstrzymaj / wznów | Wstrzymuje aktualną stację, jeśli gra; wznawia ją, jeśli jest wstrzymana. Jeśli nic nie gra, uruchamia ostatnią stację albo otwiera listę ulubionych, zależnie od ustawienia. Dwukrotne szybkie naciśnięcie przechodzi bezpośrednio do wybranej karty. Trzykrotne naciśnięcie może wywołać osobną akcję, zależnie od ustawienia. Plik lub folder Jukeboksa, który usunięto z Jukeboksa, nie jest już proponowany do wznowienia. |
| `Ctrl+Win+S` | Stop | Całkowicie zatrzymuje aktualną stację i resetuje odtwarzacz. Jeśli w Ustawieniach włączono zapisywanie bufora (zob. [Zapisywanie bufora przy zmianie stacji lub zatrzymaniu](#zapisywanie-bufora-przy-zmianie-stacji-lub-zatrzymaniu)), bufor stacji jest najpierw zapisywany w folderze nagrań. |
| `Ctrl+Win+→` | Następna ulubiona | Przechodzi do następnej stacji na liście ulubionych. Po dojściu do końca wraca na początek listy. |
| `Ctrl+Win+←` | Poprzednia ulubiona | Przechodzi do poprzedniej stacji na liście ulubionych. Na początku listy skacze na jej koniec. |
| `Ctrl+Win+F3` | Poprzedni element | Klawisz `F3` z przeglądarki stacji, dostępny także przy zamkniętym oknie. Jego działanie zależy od tego, co jest odtwarzane: **radio** — poprzednia stacja; **podcast** — poprzedni odcinek; **audiobook** — poprzedni audiobook; **jukebox** — poprzedni utwór w folderze. Na początku listy komunikuje „To już pierwszy …”. Jeśli nic nie jest odtwarzane, klawisz jest przekazywany dalej bez zmian. Zobacz [Przeskakiwanie elementów przy zamkniętej przeglądarce stacji](#przeskakiwanie-elementów-przy-zamkniętej-przeglądarce-stacji). |
| `Ctrl+Win+F4` | Następny element | Klawisz `F4` z przeglądarki stacji, dostępny także przy zamkniętym oknie: zależnie od odtwarzanej zawartości następna stacja, odcinek podcastu, audiobook lub utwór jukeboksa. |
| `Ctrl+Win+Shift+F3` | Poprzedni kanał / część / element | Klawisz `Shift+F3` z przeglądarki stacji, dostępny także przy zamkniętym oknie: **radio** — poprzednia stacja (jak `Ctrl+Win+F3`); **podcast** — poprzedni subskrybowany podcast; **audiobook** — poprzednia część książki; **jukebox** — poprzedni element jukeboksa (plik lub folder). |
| `Ctrl+Win+Shift+F4` | Następny kanał / część / element | Klawisz `Shift+F4` z przeglądarki stacji, dostępny także przy zamkniętym oknie: zależnie od odtwarzanej zawartości następna stacja, subskrybowany podcast, część audiobooka lub element jukeboksa. |
| `Ctrl+Win+↑` | Głośniej | Zwiększa głośność o 5; maksimum to 200. |
| `Ctrl+Win+↓` | Ciszej | Zmniejsza głośność o 5; minimum to 0. |
| `Ctrl+Win+V` | Dodaj do ulubionych / Pobierz media | Dodaje aktualnie odtwarzaną stację do listy ulubionych albo pobiera aktualnie odtwarzany odcinek podcastu lub audiobook. Informuje, jeśli stacja już jest na liście lub jeśli media zostały już pobrane. Nie dotyczy odtwarzania utworu z jukeboksa: freeAudio informuje wtedy, że skrót jest przeznaczony tylko dla stacji, podcastów i audiobooków. |
| `Ctrl+Win+Shift+K` | Zwiększ prędkość odtwarzania | Zwiększa prędkość odtwarzania odcinka podcastu, audiobooka lub utworu z jukeboksa o 0,1x (z zachowaniem wysokości dźwięku). Zakres: od 0,5x do 2,0x. |
| `Ctrl+Win+Shift+J` | Zmniejsz prędkość odtwarzania | Zmniejsza prędkość odtwarzania odcinka podcastu, audiobooka lub utworu z jukeboksa o 0,1x. |
| `Shift+Win+K` | Transpozycja w górę | Podwyższa wysokość dźwięku odcinka podcastu, audiobooka lub utworu z jukeboksa co 1/8 całego tonu (0,25 półtonu), bez zmiany prędkości. Zakres: od −12,00 do +12,00 półtonów. Zobacz [Transpozycja (zmiana wysokości dźwięku)](#transpozycja-zmiana-wysokości-dźwięku). |
| `Shift+Win+J` | Transpozycja w dół | Obniża wysokość dźwięku co 1/8 całego tonu, bez zmiany prędkości. |
| `Ctrl+Win+F12` | Dodaj zakładkę | Dodaje zakładkę w bieżącej pozycji odtwarzania części audiobooka, odcinka podcastu lub utworu z jukeboksa. Niedostępne dla stacji radiowych na żywo. Zob. [Zakładki](#zakładki). |
| `Ctrl+Win+I` | Informacje o stacji | Odczytuje nazwę aktualnie odtwarzanej stacji, odcinka podcastu, audiobooka lub utworu z jukeboksa. Naciśnij dwa razy, aby pokazać szczegóły, takie jak kraj, gatunek i przepływność, w oknie dialogowym. Naciśnij trzy razy, aby skopiować informacje o aktualnym utworze, czyli metadane ICY, do schowka, jeśli są dostępne; jeśli metadanych nie ma, rozpoczyna rozpoznawanie muzyki przez Shazam. Naciśnij cztery razy, aby wymusić rozpoznawanie muzyki, gdy metadane ICY są błędne. Gdy trwa nagrywanie, ogłaszana jest także jego nazwa; podczas nagrywania każdego utworu jest to utwór nagrywany w tej chwili. |
| `Ctrl+Win+M` | Kopia dźwięku | Kopiuje bieżący strumień lub media równolegle na dodatkowe urządzenie wyjściowe audio. Ponowne naciśnięcie zatrzymuje kopiowanie. |
| `Ctrl+Win+Shift+M` | Tryb Obligato (muzyka w tle) | Odtwarza w pętli wybraną ulubioną stację cicho w tle, na własnym urządzeniu wyjściowym i z własną głośnością, niezależnie od tego, co gra jako główne media. Pierwsze naciśnięcie otwiera okno wyboru stacji, urządzenia wyjściowego i względnej głośności. Naciśnij ponownie, aby je zatrzymać. |
| `Ctrl+Win+E` | Nagrywanie (natychmiastowe / utwór / każdy utwór) | Naciśnij raz, aby rozpocząć nagrywanie bieżącej stacji; naciśnij ponownie, aby zatrzymać. Naciśnij **dwa razy**, aby nagrać **bieżący utwór**: plik otrzymuje nazwę utworu, a nagrywanie zatrzymuje się samo, gdy utwór się zmieni. Naciśnij **trzy razy**, aby nagrywać **każdy utwór**, dopóki nie zatrzymasz nagrywania: każdy utwór trafia do osobnego pliku. Aby zatrzymać nagrywanie utworu lub każdego utworu, naciśnij dwa razy. Odtwarzanie trwa nieprzerwanie we wszystkich trybach nagrywania. Nagrywanie utworu i każdego utworu działa tylko na stacjach, które wysyłają tytuły utworów (metadane ICY) w strumieniu; nagrywanie każdego utworu nie działa na stacjach HLS (`.m3u8`). Zob. [Nagrywanie](#nagrywanie). |
| `Ctrl+Win+W` | Otwórz folder nagrań | Otwiera w Eksploratorze plików folder z nagraniami. |
| `Ctrl+Win+J` | Cofnięcie time-shift / przewijanie wstecz w podcaście, audiobooku i jukeboksie | W radiu na żywo: cofa o 15 sekund. Pierwsze naciśnięcie wchodzi w tryb time-shift; każde kolejne cofa o kolejne 15 sekund, do limitu bufora ustawionego w ustawieniach freeAudio. Wymaga włączonego bufora time-shift w Ustawieniach. W podcaście, audiobooku lub utworze z jukeboksa ten klawisz przewija w obrębie pliku, a długość skoku zależy od sposobu naciśnięcia: **przytrzymanie** przewija wstecz o 5 sekund przy każdym powtórzeniu, tak jak dotychczas; **pojedyncze świadome naciśnięcie** cofa o 12 sekund; **dwa szybkie naciśnięcia** cofają o 1 minutę; **trzy lub więcej naciśnięć** cofa o 5 minut. Dla całej serii naciśnięć wykonywane jest tylko jedno przewinięcie, o długości odpowiadającej liczbie naciśnięć — naciśnięcia nie sumują się. Działa niezależnie od ustawienia time-shift. |
| `Ctrl+Win+K` | Przewijanie do przodu time-shift / przewijanie do przodu w podcaście, audiobooku i jukeboksie | W radiu na żywo: przewija o 15 sekund do przodu w trybie time-shift. Po osiągnięciu krawędzi na żywo odtwarzanie automatycznie wraca do live i polecenie nie działa, dopóki ponownie nie cofniesz. W podcaście, audiobooku lub utworze z jukeboksa ten klawisz przewija do przodu w obrębie pliku, z tym samym skalowaniem naciśnięć i przytrzymania co `Ctrl+Win+J` powyżej (przytrzymanie = 5 sekund na powtórzenie; 1 naciśnięcie = 12 sekund; 2 naciśnięcia = 1 minuta; 3 i więcej = 5 minut). Działa niezależnie od ustawienia time-shift. |
| `Ctrl+Win+Alt+J` | Dokładne przewijanie wstecz (1 sekunda) | Przewija wstecz dokładnie o 1 sekundę, do drobnych poprawek. W podcaście, audiobooku lub utworze z jukeboksa przesuwa o 1 sekundę wstecz w pliku; w radiu na żywo cofa o 1 sekundę w buforze time-shift (bufor time-shift musi być włączony, a pierwsze naciśnięcie wchodzi w tryb time-shift, tak jak `Ctrl+Win+J`). Zob. [Dokładne przewijanie (1 sekunda)](#dokładne-przewijanie-1-sekunda). |
| `Ctrl+Win+Alt+K` | Dokładne przewijanie do przodu (1 sekunda) | Przewija do przodu dokładnie o 1 sekundę. W podcaście, audiobooku lub utworze z jukeboksa przesuwa o 1 sekundę do przodu w pliku; w radiu na żywo przesuwa o 1 sekundę do przodu w trybie time-shift. Zob. [Dokładne przewijanie (1 sekunda)](#dokładne-przewijanie-1-sekunda). |
| `Ctrl+Win+G` | Przejdź do czasu | W odcinku podcastu, części audiobooka lub utworze z jukeboksa otwiera małe okno, w którym wpisujesz czas docelowy: godziny:minuty:sekundy (`1:02:03`), minuty:sekundy (`23:45`) lub same sekundy (`90`). Pole zawiera od razu bieżącą pozycję, już zaznaczoną, więc możesz ją po prostu nadpisać, a długość pliku jest pokazywana, jeśli jest znana. Przycisk **Przejdź na początek** przechodzi od razu na początek pliku. Naciśnij `Enter`, aby przejść; NVDA ogłosi nowy czas, który upłynął, i pozostały. Czas, który nie jest zrozumiały lub wypada na końcu pliku albo za nim, zostanie wyjaśniony w oknie i można go poprawić bez ponownego wpisywania. Niedostępne w radiu na żywo. Zob. [Przejście do wybranego czasu](#przejście-do-wybranego-czasu). |
| `Ctrl+Win+T` | Przełącz bufor time-shift | Włącza lub wyłącza bufor time-shift na bieżąco, odzwierciedlając pole wyboru w Ustawieniach. Wyłączenie natychmiast wraca do live (jeśli w trybie time-shift) i zatrzymuje przechwytywanie w tle. Nie wpływa na odtwarzanie podcastów, audiobooków ani jukeboksa. |
| *(nieprzypisane)* | Wybierz urządzenie wyjściowe | Otwiera na żądanie listę dostępnych głównych urządzeń wyjściowych. Lista pojawia się tylko wtedy, gdy BASS wykryje więcej niż jedno fizyczne urządzenie wyjściowe. Skrót można przypisać w menu NVDA → Preferencje → Zdarzenia wejścia → freeAudio. |
| *(nieprzypisane)* | Przełącz warstwę poleceń | Włącza lub wyłącza [Warstwa poleceń](#warstwa-poleceń). W tej warstwie pojedyncze klawisze, takie jak `Z`, `X`, `C`, `V` i `B`, sterują odtwarzaniem. Przypisz skrót w menu NVDA → Preferencje → Zdarzenia wejścia → freeAudio. |
| *(nieprzypisane)* | Przełącz wyciszenie powiadomień | Przełącza ustawienie Wycisz powiadomienia w locie. Przypisz skrót w menu NVDA → Preferencje → Zdarzenia wejścia → freeAudio. |
| *(nieprzypisane)* | Odtwórz ulubioną stację bezpośrednio | Każda stacja z listy ulubionych pojawia się jako osobna pozycja w menu NVDA → Preferencje → Zdarzenia wejścia → **freeAudio Stations**. Przypisz skrót klawiszowy dowolnej stacji i uruchamiaj ją natychmiast z dowolnego miejsca, bez otwierania przeglądarki. |
| *(nieprzypisane)* | Odtwórz pozycję Jukeboksa bezpośrednio | Każdy plik lub folder z listy Jukebox pojawia się jako osobna pozycja w menu NVDA → Preferencje → Zdarzenia wejścia → **freeAudio Jukebox**. Zobacz [Bezpośrednie skróty klawiszowe do pozycji Jukeboksa](#bezpośrednie-skróty-klawiszowe-do-pozycji-jukeboksa). |
| *(nieprzypisane)* | Odtwórz audiobook bezpośrednio | Każda książka z Twojej biblioteki audiobooków — z GETEM, LibriVox, Project Gutenberg lub Internet Archive — pojawia się jako osobna pozycja w menu NVDA → Preferencje → Zdarzenia wejścia → **freeAudio Audio Books**. Przypisz skrót klawiszowy dowolnej książce i wznawiaj ją natychmiast z dowolnego miejsca, bez otwierania przeglądarki. Zobacz [Bezpośrednie skróty klawiszowe do audiobooków](#bezpośrednie-skróty-klawiszowe-do-audiobooków). |

`Ctrl+Win+→` / `Ctrl+Win+←` poruszają się tylko po liście ulubionych; nie działają z listą wszystkich stacji — aby przechodzić po liście, z której uruchomiono bieżącą stację, użyj `Ctrl+Win+F4` / `Ctrl+Win+F3` (patrz niżej). Gdy fokus znajduje się na liście w oknie przeglądarki, lewa i prawa strzałka pełnią tę samą funkcję — zobacz Skróty w oknie dialogowym.

### Przeskakiwanie elementów przy zamkniętej przeglądarce stacji

W przeglądarce stacji klawisze `F3`, `F4`, `Shift+F3` i `Shift+F4` robią różne rzeczy w zależności od aktywnej karty. Ich globalne odpowiedniki — `Ctrl+Win+F3`, `Ctrl+Win+F4`, `Ctrl+Win+Shift+F3` i `Ctrl+Win+Shift+F4` — działają z dowolnego miejsca w systemie Windows, niezależnie od tego, czy okno jest otwarte. Ponieważ nie ma karty, na którą można by spojrzeć, freeAudio decyduje na podstawie tego, **co jest aktualnie odtwarzane**:

| Odtwarzane | `Ctrl+Win+F3` / `Ctrl+Win+F4` | `Ctrl+Win+Shift+F3` / `Ctrl+Win+Shift+F4` |
|---|---|---|
| Stacja radiowa | Poprzednia / następna stacja na liście, z której została ostatnio uruchomiona (wyniki z Wszystkich stacji lub Ulubione), z zawijaniem na końcach. Jeśli stacji nie ma na tej liście, używana jest lista ulubionych. | Tak samo jak bez `Shift`. |
| Odcinek podcastu | Poprzedni / następny odcinek tego samego kanału. | Poprzedni / następny subskrybowany podcast. Ponieważ nie ma listy, na której można by zaznaczyć kanał, odtwarzany jest jego pierwszy odcinek z listy. |
| Audiobook | Poprzednia / następna książka w bibliotece, wznawiana od ostatnio słuchanej części. | Poprzednia / następna część bieżącej książki. |
| Utwór jukeboksa | Poprzedni / następny utwór odtwarzanego folderu. | Poprzedni / następny element na liście Jukebox; folder jest wznawiany od miejsca, w którym został ostatnio przerwany. |

Warto wiedzieć:

- Jeśli nic nie jest odtwarzane, kombinacja klawiszy jest przekazywana do systemu Windows bez zmian, tak samo jak w przypadku `Ctrl+Win+→` / `Ctrl+Win+←`.
- Na obu końcach listy (poza radiem, które zawija) NVDA komunikuje „To już pierwszy …” lub „To już ostatni …” i nic się nie zmienia. Utwór jukeboksa, który nie został uruchomiony jako część folderu, nie ma sąsiadów i zgłasza to samo.
- **Automatyczne przechodzenie nie jest przerywane.** Po przeskoku w folderze jukeboksa lub w audiobooku następny utwór lub część nadal uruchamia się samoczynnie, gdy bieżący się kończy — przy otwartej i zamkniętej przeglądarce stacji. Naciśnięcie „następny” na ostatnim utworze folderu nie resetuje zapisanej pozycji folderu.
- **Wielokrotne naciskanie klawisza pomijania działa krok po kroku.** Każde naciśnięcie przesuwa o jeden element dalej od miejsca, w którym zakończyło się poprzednie, nawet jeśli ten element jeszcze nie zaczął grać, a odtwarzany jest tylko ostatni. Dotyczy to także polecenia głosowego lub makra powtarzającego polecenie, na przykład „następna stacja” cztery razy.
- Lista odcinków podcastu jest przechowywana w pamięci tylko przez bieżącą sesję NVDA. Jeśli nie została jeszcze załadowana — na przykład tuż po uruchomieniu NVDA — NVDA prosi o otwarcie przeglądarki stacji i jednorazowe wybranie tego podcastu; potem klawisze działają także przy zamkniętym oknie.
- Jeśli przeglądarka stacji jest otwarta, przeskoczenie audiobooka z klawiatury aktualizuje także informację „teraz odtwarzane” (książka i część) w oknie, dzięki czemu jego własne automatyczne przechodzenie kontynuuje od właściwego miejsca.

Podobnie jak każde polecenie freeAudio, można je przypisać na nowo w menu NVDA → Preferencje → Zdarzenia wejścia → freeAudio.

## Warstwa poleceń

Warstwa poleceń to tryb klawiatury, w którym zwykłe klawisze, bez przedrostka `Ctrl+Win`, sterują freeAudio z dowolnego miejsca w systemie Windows. Jest przeznaczona do słuchania: włącz ją raz, a potem używaj pojedynczych klawiszy, aż skończysz.

Warstwa nie ma domyślnego skrótu. Przypisz go do polecenia **Przełącz warstwę poleceń freeAudio** w menu NVDA → Preferencje → Zdarzenia wejścia → freeAudio. NVDA odtwarza rosnący sygnał dźwiękowy po uruchomieniu warstwy i opadający po jej zakończeniu. Komunikaty „Warstwa poleceń włączona/wyłączona” podlegają ustawieniu **Wycisz powiadomienia**.

### Zachowanie warstwy

- **Warstwa pozostaje włączona**, gdy używasz poleceń odtwarzania, takich jak `Z`, `X`, `C`, `V`, klawisze strzałek lub klawisze głośności, więc możesz je naciskać tyle razy, ile chcesz.
- **Warstwa sama się wyłącza**, gdy polecenie otwiera nowe okno, selektor lub folder, aby nowe okno normalnie otrzymywało klawiaturę. Dotyczy to klawiszy `R`, `F`, `L`, `O`, `U`, `W`, `G`, `Enter`, `F1`, `F9`, `F11`, `Ctrl+P`, `Ctrl+M` i `Shift+M`. Wyłącza ją także `Esc`.
- **Każdy klawisz, którego warstwa nie używa**, wyłącza warstwę, a następnie robi to, co zwykle: litera zostaje wpisana, `Alt+Tab` przełącza okna, uruchamia się polecenie NVDA i tak dalej. Warstwa nigdy nie połyka klawisza.
- **Trzy rzeczy pozostawiają warstwę włączoną:** klawisze modyfikujące naciskane samodzielnie (dzięki temu działają kombinacje takie jak `Shift+V`), systemowe klawisze głośności i multimediów (głośniej, ciszej, wyciszenie, odtwarzaj/wstrzymaj, zatrzymaj, następny i poprzedni), które działają jak zwykle, oraz `NVDA+F12`, dzięki czemu można usłyszeć godzinę i datę (naciśnij dwa razy, aby usłyszeć datę) bez opuszczania warstwy.
- **Skrót przypisany do warstwy** działa zawsze, nawet jeśli jest zwykłym klawiszem, więc możesz go użyć także do wyłączenia warstwy.
- Gdy włączona jest Pomoc wejścia NVDA, warstwa jest pomijana, abyś mógł normalnie poznawać klawisze.
- Wszystkie skróty `Numpad` warstwy poleceń działają tak samo niezależnie od tego, czy NumLock jest włączony, czy wyłączony. Klawisze klawiatury numerycznej zachowują własne polecenia, nawet gdy wyłączony NumLock sprawia, że wysyłają klawisze nawigacyjne, takie jak `Home`, `End`, `Insert` czy `Page Up`. Jedynym wyjątkiem jest wprowadzanie liczb uruchamiane klawiszem `NumLock`, opisane w sekcji [Odtwarzanie elementu według numeru](#odtwarzanie-elementu-według-numeru).

### Klawisze sterowania odtwarzaniem (styl Winampa)

| Klawisz | Funkcja |
|---|---|
| `Z` lub `Numpad4` | Poprzedni element (jak `Ctrl+Win+F3`) |
| `X` | Odtwarzaj od początku: odcinek podcastu, część audiobooka lub utwór jukeboksa zaczyna się od nowa, niezależnie od tego, czy jest odtwarzany, wstrzymany czy zatrzymany. Radio nie ma początku: wznawia, jeśli wstrzymano, uruchamia ostatnią stację, jeśli zatrzymano, a w przeciwnym razie mówi „Już odtwarzane”. |
| `C`, `Spacja` lub `Numpad0` | Wstrzymaj / wznów (jak `Ctrl+Win+P`) |
| `V` | Zatrzymaj tylko odtwarzany element: nagrania trwają, nie pada żadne pytanie, nic nie jest ogłaszane, a lista, z której odtwarzano, zostaje zachowana. Zobacz [Po zatrzymaniu klawiszem V](#po-zatrzymaniu-klawiszem-v). |
| `Shift+V` | Wyciszenie i zatrzymanie, jak `V`: głośność opada do ciszy w ciągu około dwóch sekund, odtwarzanie się zatrzymuje, a głośność zostaje przywrócona |
| `B` lub `Numpad6` | Następny element (jak `Ctrl+Win+F4`) |
| `Numpad1` / `Numpad3` | Przeskok o 10 elementów wstecz / naprzód na odtwarzanej liście: stacji, odcinków podcastu, audiobooków lub utworów jukeboksa. Przeskok zatrzymuje się na pierwszym lub ostatnim elemencie i o tym informuje. |
| `←` / `→` | Przewiń wstecz / do przodu (jak `Ctrl+Win+J` / `Ctrl+Win+K`) |
| `Alt+←` / `Alt+→` lub `Numpad/` / `Numpad*` | Dokładne przewijanie wstecz / naprzód, 1 sekunda |
| `Ctrl+←` / `Ctrl+→` | Poprzedni / następny element (jak `F3` / `F4`) |
| `Shift+←` / `Shift+→` | Transpozycja w dół / w górę (jak `Shift+Win+J` / `K`) |
| `Page Up` / `Page Down` | Szybsze / wolniejsze odtwarzanie (jak `Ctrl+Win+Shift+K` / `J`) |
| `↑` / `↓` lub `Numpad8` / `Numpad2` | Głośniej / ciszej |

### Po zatrzymaniu klawiszem V

`V` i `Shift+V` zatrzymują tylko to, co jest odtwarzane. W przeciwieństwie do `F8` (i `Ctrl+Win+S`), które całkowicie zatrzymują freeAudio, pytają, co zrobić z aktywnymi nagraniami, i zapominają listę odtwarzania, pozostawiają wszystko inne bez zmian. Zatrzymany element pozostaje bieżący, więc kolejne naciśnięcie `X` odtwarza go od początku, a `Z`, `B`, `S`, `D`, `Numpad4` / `Numpad6`, `Numpad7` / `Numpad9`, `F3` / `F4`, `Shift+F3` / `Shift+F4`, wpisywane numery, `Home` / `End` oraz `Alt+1` do `Alt+5` działają od niego: uruchamiany jest poprzedni lub następny odcinek, książka, część, utwór, kanał lub stacja. Trwa to do odtworzenia czegoś innego.

Przewijanie zatrzymanego elementu nie jest dostępne. Wstrzymywanie i wznawianie pozostaje pod `C`, `Spacja` i `Numpad0`, które kontynuują od miejsca, w którym był element.

### Odtwarzanie elementu według numeru

Wpisz numer klawiszami cyfr od `1` do `0` (rząd nad literami, nie klawiatura numeryczna). NVDA wymawia każdą cyfrę w trakcie pisania; po krótkiej przerwie odtwarzany jest element o tym numerze, licząc od 1. To, w której liście liczony jest numer, zależy od tego, co jest odtwarzane, tak samo jak przy `Numpad1` / `Numpad3`: **radio** — lista stacji, z której je uruchomiono; **podcast** — odcinek o tym numerze, zgodnie z numeracją w kanale (w kanale, którego odcinki nie są numerowane, pozycja na liście); **audiobook** — książki w Twojej bibliotece; **jukebox** — utwory folderu. Na przykład gdy odtwarzany jest podcast, wpisanie `1` `2` odtwarza odcinek 12. Nieistniejący numer jest ogłaszany („Brak elementu 12” lub „Brak odcinka 12” w przypadku podcastu) i nic się nie zmienia. Przytrzymaj `Shift` podczas wpisywania cyfry z rzędu cyfr albo naciśnij sam `Shift` w sposób opisany niżej, aby zamiast tego wybrać element na poziomie grupy: gdy odtwarzany jest **podcast** — numer subskrybowanego podcastu, którego pierwszy wymieniony odcinek zostaje odtworzony; w **jukeboksie** — numer pozycji na głównej liście jukeboksa (folder wznawia od miejsca, w którym go ostatnio zostawiono); w **audiobooku** — numer części odtwarzanej książki. Radio nie ma grup, więc `Shift` nic tam nie zmienia. Można wpisać do pięciu cyfr, a wyłączenie warstwy przed końcem przerwy anuluje numer.

**Wpisywanie z klawiatury numerycznej:** naciśnij `NumLock`, a NVDA powie „Wprowadzanie liczb”. Cyfry od `Numpad0` do `Numpad9` (`Insert` liczy się jako 0 przy wyłączonym NumLock) wpisują wtedy numer tak jak rząd cyfr, aż numer zostanie odtworzony. Ponowny `NumLock`, `Esc` lub wyłączenie warstwy kończy wprowadzanie bez odtwarzania; kończy się ono też samo po około czterech sekundach bez cyfry, więc klawisze nie pozostają cyframi. Klawisz `NumLock` w warstwie nie dociera do systemu Windows, więc rzeczywisty stan NumLock się nie zmienia, a komunikat NVDA o włączeniu lub wyłączeniu NumLock jest tam pomijany.

**Numery grup po naciśnięciu Shift:** podczas wpisywania numeru, na klawiaturze numerycznej lub w rzędzie cyfr, naciśnięcie i puszczenie samego `Shift` przełącza między numerem elementu a numerem grupy, z krótkim sygnałem (wysokim dla grupy, niskim dla elementu) i słowami „Numer grupy” lub „Numer pozycji”. `Shift` użyty razem z innym klawiszem, np. `Shift+4`, jest tylko modyfikatorem i niczego nie zmienia.

### Przełączanie rodzaju elementu klawiszami Home i End lub Numpad Minus i Plus

`End` / `Numpad+` i `Home` / `Numpad-` przechodzą do przodu i do tyłu przez rodzaje elementów odtwarzanych przez freeAudio: **Wszystkie stacje**, **Ulubione**, **Podcasty**, **Audiobooki** i **Jukebox**, zawijając się na końcach. Każdy krok jest ogłaszany wraz z liczbą elementów na tej liście, na przykład „Podcasty, 8 elementów” („Podcasty, 1 element” dla pojedynczego). Przejście obok jakiegoś rodzaju niczego nie odtwarza: około sekundy po ostatnim naciśnięciu zaczyna się rodzaj, na którym się zatrzymano. `Alt+1` do `Alt+5` przechodzą bezpośrednio do jednego z tych rodzajów, w tej samej kolejności: `Alt+1` Wszystkie stacje, `Alt+2` Ulubione, `Alt+3` Podcasty, `Alt+4` Audiobooki i `Alt+5` Jukebox. Naciśnięcie klawisza rodzaju, który już jest odtwarzany, tylko ogłasza liczbę jego elementów. Dzięki temu możesz przejść z radia na podcast lub audiobook bez otwierania Przeglądarki stacji, a wszystkie pozostałe klawisze warstwy (`Z`, `B`, `S`, `D`, numery, `Numpad1` / `Numpad3`) działają wtedy na nowym rodzaju.

- **Co się zaczyna:** element tego rodzaju, który odtwarzano ostatnio w tej sesji NVDA. Jeśli takiego nie ma, pierwszy element jego listy: pierwsza stacja z listy stacji Przeglądarki stacji (jeśli jest pusta, najpierw wyszukaj coś w oknie), pierwsza ulubiona stacja bieżącej kategorii, pierwszy wymieniony odcinek pierwszego subskrybowanego podcastu, pierwszy audiobook w bibliotece albo pierwsza pozycja jukeboksa. Odcinki podcastów, audiobooki i foldery jukeboksa wznawiają od miejsca, w którym przerwano, tak jak wszędzie indziej. Subskrybowany podcast ma swoje odcinki dopiero po pobraniu w tej sesji (okno robi to przy otwarciu karty Podcasty), więc jeśli jeszcze ich nie ma, freeAudio najpierw odświeża go w tle („Odświeżanie kanału: …”), a potem odtwarza. To samo dotyczy numerów wpisywanych z `Shift` dla podcastów.
- **Przechodzenie zaczyna się od odtwarzanego elementu:** jeśli odtwarzana jest ulubiona stacja, `End` przechodzi do Podcastów. Gdy nic nie jest odtwarzane, `End` przechodzi do Wszystkich stacji, a `Home` do Jukeboksa.
- Wyłączenie warstwy przed upływem tej sekundy anuluje przełączenie.

### Klawisze z okna Przeglądarki stacji

To odpowiedniki skrótów Przeglądarki stacji w warstwie poleceń. Bez aktywnej listy działają na to, co jest odtwarzane; w podcastach `Shift+F3` / `Shift+F4` oraz `Numpad7` / `Numpad9` przełączają kanały i uruchamiają pierwszy odcinek, w razie potrzeby odświeżając niezaładowany kanał. Jeśli okno nie zostało otwarte w tej sesji, freeAudio przygotowuje je w tle, nie pokazując go.

| Klawisz | Funkcja |
|---|---|
| `F1` | Otwiera pomoc |
| `F2` | Ogłasza, co jest odtwarzane |
| `F3` / `F4` | Poprzedni / następny element |
| `Shift+F3` / `Shift+F4` | Poprzedni / następny kanał, część lub pozycja. W podcastach uruchamia pierwszy odcinek nowego kanału i najpierw go odświeża, jeśli jego lista odcinków nie została załadowana. |
| `F5` / `F6` | Ciszej / głośniej |
| `F7` | Wstrzymaj / wznów |
| `F8` | Całkowicie zatrzymaj freeAudio, jak `Ctrl+Win+S` (aby zatrzymać tylko odtwarzany element, użyj `V`) |
| `Enter` lub `Numpad Enter` | Otwórz Przeglądarkę stacji na karcie aktywnej listy: rodzaju wybranego przez `Home` / `End` lub `Alt+1` do `Alt+5`, w przeciwnym razie odtwarzanego, a w ostateczności Wszystkich stacji. Jeśli odtwarzany element jest na tej liście, fokus klawiatury trafia na niego. |
| `F9` | Otwiera kartę Ulubione (zmiana nazwy ulubionej stacji odbywa się w oknie) |
| `F11` | Wybiera urządzenie wyjściowe |
| `F12` | Dodaje zakładkę |
| `Ctrl+E` | Włącza lub wyłącza korektor |
| `Ctrl+P` | Wybiera ustawienie wstępne korektora |
| `Ctrl+1` do `Ctrl+0` | Przełącza dziesięć efektów dźwiękowych, jak w [Skróty efektów](#skróty-efektów) |

### Klawisze ze skrótów Ctrl+Win

| Klawisz | To samo co | Funkcja |
|---|---|---|
| `R` | `Ctrl+Win+R` | Otwiera przeglądarkę stacji |
| `F` | `Ctrl+Win+F` | Otwiera kartę Ulubione |
| `O` | `Ctrl+Win+O` | Otwiera kartę Podcasty |
| `L` | `Ctrl+Win+L` | Otwiera kartę Audiobooki |
| `U` | `Ctrl+Win+U` | Otwiera kartę Jukebox |
| `W` | `Ctrl+Win+W` | Otwiera folder nagrań |
| `E` | `Ctrl+Win+E` | Nagrywanie |
| `T` | `Ctrl+Win+T` | Włącza / wyłącza bufor przesunięcia czasowego |
| `I` lub `Numpad5` | `Ctrl+Win+I` | Informacje o stacji; kolejne naciśnięcia dają te same szczegóły oraz akcje kopiowania i rozpoznawania |
| `P` | `Ctrl+Win+P` | Wstrzymaj / wznów |
| `G` | `Ctrl+Win+G` | Przejdź do czasu |
| `J` / `K` | `Ctrl+Win+J` / `K` | Przewiń wstecz / do przodu |
| `Alt+J` / `Alt+K` | `Ctrl+Win+Alt+J` / `K` | Dokładne przewijanie wstecz / do przodu (1 sekunda) |
| `Shift+J` / `Shift+K` | `Ctrl+Win+Shift+J` / `K` | Wolniejsze / szybsze odtwarzanie |
| `Ctrl+J` / `Ctrl+K` | `Shift+Win+J` / `K` | Transpozycja w dół / w górę |
| `S` / `D` lub `Numpad7` / `Numpad9` | `Ctrl+Win+Shift+F3` / `F4` | Poprzedni / następny kanał, część lub pozycja, jak `Shift+F3` / `Shift+F4` w oknie |
| `Ctrl+Page Up` / `Ctrl+Page Down` | `Ctrl+Win+Page Up` / `Page Down` | Poprzednia / następna kategoria ulubionych |

Dwukrotne naciśnięcie z rzędu `F2`, `I` / `Numpad5` lub `P` robi to, co podwójne naciśnięcie zwykłego skrótu, a warstwa wyłącza się przy drugim naciśnięciu. Trzecie naciśnięcie w krótkim czasie nadal jest liczone jako część tego samego wielokrotnego naciśnięcia (na przykład `Ctrl+Win+P` naciśnięte trzy razy).

### Dodatkowe klawisze

| Klawisz | Funkcja |
|---|---|
| `M` | Wycisza / przywraca dźwięk. Zapisane ustawienie głośności się nie zmienia. |
| `N` | Wycisza / przywraca powiadomienia freeAudio (zob. [Wyciszanie powiadomień](#wyciszanie-powiadomień)) |
| `A` | Dodaje do ulubionych lub pobiera odtwarzany odcinek podcastu albo audiobook (jak `Ctrl+Win+V`) |
| `Q` | Od razu uruchamia rozpoznawanie muzyki Shazam, nawet jeśli stacja wysyła informacje o utworze (jak czterokrotne naciśnięcie `Ctrl+Win+I`); zob. [Rozpoznawanie muzyki](#rozpoznawanie-muzyki) |
| `Ctrl+M` | Kopia dźwięku (jak `Ctrl+Win+M`) |
| `Shift+M` | Tryb Obligato (jak `Ctrl+Win+Shift+M`) |

## Przeglądarka stacji

freeAudio dodaje też podmenu **freeAudio** do menu Narzędzia NVDA. Można z niego bezpośrednio otworzyć przeglądarkę stacji i ustawienia freeAudio.

Okno otwierane skrótem `Ctrl+Win+R` zawiera dziewięć kart: Wszystkie stacje, Ulubione, Nagrywanie, Timer, Polubione utwory, Podcasty, Audiobooki, Jukebox i Korektor. Między kartami można przełączać się skrótem `Ctrl+Tab` albo skrótami od `Alt+1` do `Alt+9`; skróty działają na każdej karcie, także na karcie Korektor. Karty Podcasty, Audiobooki i Jukebox można wyłączyć ustawieniem **Moduły** (zob. [Ustawienia](#ustawienia)); wyłączone karty nie są wyświetlane, a karty po nich przesuwają się o jeden numer w górę.

Po otwarciu karty Wszystkie stacje automatycznie ładowanych jest 1000 najczęściej głosowanych stacji z Radio Browser. Wybranie kraju z listy rozwijanej aktualizuje listę i pokazuje stacje z tego kraju. Pisanie w polu wyszukiwania natychmiast uruchamia pełne wyszukiwanie w całej bazie Radio Browser, jednocześnie po nazwie, kraju i gatunku.

Podczas wyszukiwania wyniki z Radio Browser są uzupełniane stacjami z TuneIn i iHeartRadio (gdy są dostępne). Te zewnętrzne źródła są przeszukiwane w tle, a ich wyniki są automatycznie dołączane do listy, dzięki czemu masz dostęp do jeszcze większej liczby stacji bez żadnych dodatkowych działań.

Lista **Sortuj** obok filtrów oferuje trzy porządki: alfabetyczny, według oceny (głosów) oraz **Najlepsze dopasowanie**. Najlepsze dopasowanie umieszcza na początku stacje, których nazwa jest równa wyszukiwanemu tekstowi, następnie nazwy zaczynające się od niego, potem nazwy zawierające słowo zaczynające się od niego, a resztę alfabetycznie. freeAudio zapamiętuje wybrany porządek na następne otwarcie okna. Po wyszukiwaniu pierwsza stacja jest już zaznaczona, więc możesz nacisnąć `Tab` w polu wyszukiwania, a potem `Enter`, aby ją odtworzyć. Wiersz stanu ogłasza, ile stacji znaleziono.

Lista **Urządzenie wyjściowe** na dole okna przeglądarki, poza kartami, zawiera wszystkie urządzenia audio rozpoznane przez BASS. Wybranie urządzenia natychmiast przekierowuje na nie dźwięk i zapisuje wybór na stałe; to samo urządzenie będzie użyte automatycznie w następnej sesji. Jeśli wybrane urządzenie nie jest podłączone, dodatek sam wraca do domyślnego urządzenia systemowego. Naciśnij `F11`, aby z dowolnego miejsca w Przeglądarce stacji otworzyć prostsze okno wyboru urządzenia. Nie pojawia się ono automatycznie i jest otwierane tylko wtedy, gdy BASS wykryje więcej niż jedno fizyczne urządzenie wyjściowe. Gdy dostępne jest tylko jedno urządzenie, wybór nie jest potrzebny, a freeAudio korzysta z domyślnego urządzenia systemowego.

Kontrolki **Głośność** (0–200) i **Efekty** w tym samym obszarze można zmieniać w dowolnej chwili, gdy okno jest otwarte. Z listy efektów można jednocześnie włączyć Chorus, Kompresor, Przesterowanie, Echo, Flanger, Gargle, Pogłos, Dziwny, EQ: wzmocnienie basu, EQ: wzmocnienie sopranów i EQ: wzmocnienie wokalu; zmiany są natychmiast stosowane do aktywnego strumienia. Każdy efekt można też natychmiast przełączyć skrótami od `Ctrl+1` do `Ctrl+0`, bez odrywania rąk od klawiatury — zobacz [Skróty efektów](#skróty-efektów).

Gdy włączony jest co najmniej jeden efekt EQ, dla każdego aktywnego pasma pojawia się **kontrolka wzmocnienia**. Wzmocnienie można ustawić od −15 dB do +15 dB; wartości domyślne to bas +9 dB, soprany +9 dB i wokal +6 dB. Kontrolki są widoczne tylko dla aktualnie zaznaczonych pasm EQ i znikają automatycznie po odznaczeniu efektu. Wartości wzmocnienia są zapisywane globalnie i przywracane w następnej sesji.

Przycisk **Odtwórz/Wstrzymaj** również znajduje się na dole okna. Jeśli nic nie gra, uruchamia zaznaczoną stację; jeśli stacja już gra, wstrzymuje odtwarzanie.

Przycisk **Aktualizuj listę stacji** natychmiast synchronizuje ponownie lokalny katalog stacji z API Radio Browser, zamiast czekać na okresowe odświeżanie w tle. Podczas odświeżania przycisk jest nieaktywny, a NVDA ogłasza, że trwa odświeżanie; jeśli naciśniesz go ponownie przed zakończeniem bieżącego odświeżania, NVDA poinformuje, że jedno jest już w toku. Po zakończeniu odświeżania NVDA ogłasza, że lista stacji została zaktualizowana, a aktualnie wyświetlane wyniki wyszukiwania lub lista danego kraju są automatycznie odświeżane, aby odzwierciedlić nowe dane.

Naciśnięcie `Alt+Enter` na stacji na liście (lub wybranie **Szczegóły stacji** z jej menu kontekstowego) pokazuje informacje takie jak kraj, język, gatunek, format, przepływność, strona internetowa i adres URL strumienia w osobnym oknie. Każde pole znajduje się w osobnym, tylko do odczytu, polu tekstowym; można przechodzić między nimi klawiszem Tab i skopiować wszystkie informacje naraz przyciskiem **Kopiuj wszystko do schowka**. Działa to na kartach Wszystkie stacje i Ulubione. Okno zawiera także pole **Teraz gra** z utworem, który stacja aktualnie nadaje; jeśli stacja nie jest odtwarzana, freeAudio krótko sprawdza jej strumień w tle i uzupełnia pole, gdy zna odpowiedź.

### Menu kontekstowe stacji

Kliknij prawym przyciskiem myszy stację na liście Wszystkie stacje lub Ulubione, albo zaznacz ją i naciśnij klawisz Menu kontekstowe (Applications) lub `Shift+F10`, aby otworzyć menu kontekstowe z szybkimi akcjami:

- **Szczegóły stacji** — to samo, co opisane wyżej `Alt+Enter` na liście stacji.
- **Dodaj do ulubionych** *(karta Wszystkie stacje)* / **Usuń stację** *(karta Ulubione)*.
- **Zmień nazwę stacji** *(karta Ulubione)* — to samo, co `F9`.
- **Zapisz profil audio dla tej stacji** / **Wyczyść profil audio** *(karta Ulubione)* — zobacz [Profil audio stacji](#profil-audio-stacji).
- **Testuj adres URL** — sprawdza, czy strumień wybranej stacji jest aktualnie dostępny, bez rozpoczynania odtwarzania, i ogłasza wynik (dostępny albo powód niepowodzenia, np. błąd HTTP lub przekroczenie limitu czasu sieci).

Wyświetlane są tylko pozycje odpowiednie dla bieżącej karty i zaznaczenia; pozycje, które nie mają zastosowania (na przykład Usuń stację dla stacji, która nie jest ulubiona), są pomijane w menu.

### Skróty w oknie dialogowym

Poniższe klawisze działają tylko wtedy, gdy aktywne jest okno Przeglądarka stacji.

#### Klawisze funkcyjne

| Skrót | Funkcja | Opis |
|---|---|---|
| `F1` | Pomoc | Otwiera plik pomocy dodatku w domyślnej przeglądarce. Najpierw szukana jest pomoc w aktywnym języku NVDA; jeśli jej nie ma, otwierana jest wersja domyślna. |
| `F2` | Co jest odtwarzane | Odczytuje aktualnie odtwarzaną stację i nazwę utworu. Dwukrotne naciśnięcie pokazuje szczegóły, takie jak kraj, gatunek i przepływność, w oknie dialogowym. Trzykrotne naciśnięcie kopiuje informacje o utworze, czyli metadane ICY, do schowka, jeśli są dostępne; jeśli ich nie ma, uruchamia rozpoznawanie muzyki przez Shazam. Czterokrotne naciśnięcie wymusza rozpoznawanie muzyki przy błędnych metadanych ICY. Gdy trwa nagrywanie, ogłaszana jest także jego nazwa. |
| `F3` | Poprzedni element | Na kartach Wszystkie stacje i Ulubione: przechodzi do poprzedniej stacji i natychmiast rozpoczyna odtwarzanie. Na karcie Podcasty: przechodzi do poprzedniego odcinka na liście odcinków i go odtwarza. Na karcie Audiobooki: przechodzi do poprzedniej książki i zaczyna ją odtwarzać. Na karcie Jukebox: przechodzi do poprzedniego utworu w zaznaczonym elemencie jukeboksa i go odtwarza. Na karcie Jukebox w folderze kolejne utwory nadal uruchamiają się automatycznie. Globalnym odpowiednikiem jest `Ctrl+Win+F3` — zobacz [Przeskakiwanie elementów przy zamkniętej przeglądarce stacji](#przeskakiwanie-elementów-przy-zamkniętej-przeglądarce-stacji). |
| `F4` | Następny element | Na kartach Wszystkie stacje i Ulubione: przechodzi do następnej stacji i natychmiast rozpoczyna odtwarzanie. Na karcie Podcasty: przechodzi do następnego odcinka i go odtwarza. Na karcie Audiobooki: przechodzi do następnej książki i zaczyna ją odtwarzać. Na karcie Jukebox: przechodzi do następnego utworu w zaznaczonym elemencie jukeboksa i go odtwarza. Na karcie Jukebox w folderze kolejne utwory nadal uruchamiają się automatycznie. Globalnym odpowiednikiem jest `Ctrl+Win+F4`. |
| `Shift+F3` | Poprzedni kanał / część / element | Na karcie Podcasty: przechodzi o jeden kanał w górę na liście subskrypcji. Na karcie Audiobooki: przechodzi do poprzedniej części aktualnie odtwarzanej książki. Na karcie Jukebox: przechodzi o jeden element jukeboksa (plik lub folder) w górę na liście głównej. Globalnym odpowiednikiem jest `Ctrl+Win+Shift+F3`, który dodatkowo odtwarza element. |
| `Shift+F4` | Następny kanał / część / element | Na karcie Podcasty: przechodzi o jeden kanał w dół na liście subskrypcji. Na karcie Audiobooki: przechodzi do następnej części aktualnie odtwarzanej książki. Na karcie Jukebox: przechodzi o jeden element jukeboksa w dół na liście głównej. Globalnym odpowiednikiem jest `Ctrl+Win+Shift+F4`, który dodatkowo odtwarza element. |
| `F5` | Ciszej | Zmniejsza głośność o 5, minimum 0. |
| `F6` | Głośniej | Zwiększa głośność o 5, maksimum 200. |
| `F7` | Wstrzymaj / wznów | Wstrzymuje, jeśli stacja gra; wznawia, jeśli odtwarzanie jest wstrzymane i media są załadowane. |
| `F8` | Stop | Całkowicie zatrzymuje aktualną stację i resetuje odtwarzacz. |
| `F9` | Zmień nazwę | Otwiera okno zmiany nazwy dla stacji z fokusem na karcie Ulubione. |
| `F11` | Wybierz urządzenie wyjściowe | Otwiera okno wyboru głównego urządzenia wyjściowego, gdy BASS wykryje więcej niż jedno fizyczne urządzenie. Bieżące urządzenie jest wstępnie zaznaczone; Enter stosuje i zapisuje wybór. |
| `F12` | Dodaj zakładkę | Dodaje zakładkę w bieżącej pozycji odtwarzania części audiobooka, odcinka podcastu lub utworu z jukeboksa — odpowiednik `Ctrl+Win+F12` w oknie przeglądarki. Zob. [Zakładki](#zakładki). |

#### Skróty listy i nawigacji

| Skrót | Funkcja | Opis |
|---|---|---|
| `→` | Następny element / przewiń do przodu | Na liście stacji (Wszystkie stacje / Ulubione) przechodzi do następnej stacji i odtwarza ją natychmiast, wracając na początek po dojściu do końca listy. Na listach elementów Podcastów, Audiobooków lub Jukeboksa, gdy coś jest załadowane i gra, zamiast tego przewija do przodu — tak samo jak globalne polecenie `Ctrl+Win+K` (zobacz Przewijanie stopniowane powyżej). Na liście odcinków Podcastów, jeśli nic jeszcze nie jest załadowane, przechodzi do następnego odcinka i go odtwarza. To samo dotyczy list zakładek pod tymi listami (zob. [Zakładki](#zakładki)). |
| `←` | Poprzedni element / przewiń wstecz | Na liście stacji przechodzi do poprzedniej stacji i odtwarza ją, skacząc na koniec listy po dojściu do jej początku. Na listach elementów Podcastów, Audiobooków lub Jukeboksa, gdy coś jest załadowane i gra, zamiast tego przewija wstecz — tak samo jak globalne polecenie `Ctrl+Win+J`. Na liście odcinków Podcastów, jeśli nic jeszcze nie jest załadowane, przechodzi do poprzedniego odcinka i go odtwarza. To samo dotyczy list zakładek pod tymi listami (zob. [Zakładki](#zakładki)). |
| `Shift+→` | Transpozycja w górę | Na listach elementów Podcastów, Audiobooków lub Jukeboksa: podwyższa wysokość bieżącego odtwarzania o jeden krok (0,25 półtonu), tak samo jak globalne polecenie `Shift+Win+K`. To samo dotyczy list zakładek pod tymi listami (zob. [Zakładki](#zakładki)). |
| `Shift+←` | Transpozycja w dół | Na listach elementów Podcastów, Audiobooków lub Jukeboksa: obniża wysokość bieżącego odtwarzania o jeden krok (0,25 półtonu), tak samo jak globalne polecenie `Shift+Win+J`. To samo dotyczy list zakładek pod tymi listami (zob. [Zakładki](#zakładki)). |
| `Page Up` | Zwiększ prędkość odtwarzania | Na listach elementów Podcastów, Audiobooków lub Jukeboksa: zwiększa prędkość odtwarzania, tak samo jak globalne polecenie `Ctrl+Win+Shift+K`. To samo dotyczy list zakładek pod tymi listami (zob. [Zakładki](#zakładki)). |
| `Page Down` | Zmniejsz prędkość odtwarzania | Na listach elementów Podcastów, Audiobooków lub Jukeboksa: zmniejsza prędkość odtwarzania, tak samo jak globalne polecenie `Ctrl+Win+Shift+J`. To samo dotyczy list zakładek pod tymi listami (zob. [Zakładki](#zakładki)). |
| `Alt+→` | Dokładne przewijanie do przodu (1 sekunda) | Na dowolnej karcie Przeglądarki stacji, gdy coś jest wczytane: przewija do przodu dokładnie o 1 sekundę, tak samo jak globalne polecenie `Ctrl+Win+Alt+K`. Zob. [Dokładne przewijanie (1 sekunda)](#dokładne-przewijanie-1-sekunda). |
| `Alt+←` | Dokładne przewijanie wstecz (1 sekunda) | Na dowolnej karcie Przeglądarki stacji, gdy coś jest wczytane: przewija wstecz dokładnie o 1 sekundę, tak samo jak globalne polecenie `Ctrl+Win+Alt+J`. |
| `Ctrl+→` | Następny odcinek / książka / utwór | Na karcie Podcasty: przechodzi do następnego odcinka i go odtwarza. Na karcie Audiobooki (fokus na liście biblioteki): przechodzi do następnej książki. Na karcie Jukebox (fokus na liście elementów albo utworów): przechodzi do następnego utworu w zaznaczonym elemencie jukeboksa i go odtwarza. |
| `Ctrl+←` | Poprzedni odcinek / książka / utwór | Na karcie Podcasty: przechodzi do poprzedniego odcinka i go odtwarza. Na karcie Audiobooki: przechodzi do poprzedniej książki. Na karcie Jukebox: przechodzi do poprzedniego utworu w zaznaczonym elemencie jukeboksa i go odtwarza. |
| `Enter` | Odtwórz / dodaj | Na liście stacji lub odcinków: natychmiast odtwarza zaznaczony element. W wynikach wyszukiwania na karcie Jukebox: dodaje zaznaczony plik do jukeboksa. Na liście elementów lub utworów na karcie Jukebox: odtwarza zaznaczony element bezpośrednio. Na listach Wszystkie stacje i Ulubione `Shift+Enter` odczytuje utwór, który wybrana stacja aktualnie nadaje, bez rozpoczynania odtwarzania. |
| `Space` | Odtwórz / wstrzymaj / podgląd | Wstrzymuje, jeśli coś gra; w przeciwnym razie rozpoczyna odtwarzanie zaznaczonego elementu. W wynikach wyszukiwania na karcie Jukebox: przełącza podgląd (odtwarzanie/zatrzymanie) zaznaczonego pliku. Na liście elementów lub utworów na karcie Jukebox: wstrzymuje, jeśli coś gra, w przeciwnym razie odtwarza zaznaczony element. |
| `Ctrl+Tab` | Następna karta | Przełącza na następną kartę (Wszystkie stacje → Ulubione → Nagrywanie → Timer → Polubione utwory → Podcasty → Audiobooki → Jukebox → Korektor). |
| `Ctrl+Shift+Tab` | Poprzednia karta | Przełącza na poprzednią kartę. |
| `Escape` | Ukryj | Ukrywa okno; dodatek nadal odtwarza w tle. |

#### Skróty głośności

| Skrót | Funkcja | Opis |
|---|---|---|
| `Ctrl+↑` | Głośniej | Zwiększa głośność o 5. Działa tylko wtedy, gdy okno przeglądarki jest otwarte. |
| `Ctrl+↓` | Ciszej | Zmniejsza głośność o 5. Działa tylko wtedy, gdy okno przeglądarki jest otwarte. |

#### Skróty efektów

| Skrót | Funkcja | Opis |
|---|---|---|
| `Ctrl+1` | Przełącz Chorus | Włącza lub wyłącza efekt Chorus i natychmiast stosuje go do aktywnego strumienia. |
| `Ctrl+2` | Przełącz Kompresor | Włącza lub wyłącza efekt Kompresor i natychmiast stosuje go do aktywnego strumienia. |
| `Ctrl+3` | Przełącz Przesterowanie | Włącza lub wyłącza efekt Przesterowanie i natychmiast stosuje go do aktywnego strumienia. |
| `Ctrl+4` | Przełącz Echo | Włącza lub wyłącza efekt Echo i natychmiast stosuje go do aktywnego strumienia. |
| `Ctrl+5` | Przełącz Flanger | Włącza lub wyłącza efekt Flanger i natychmiast stosuje go do aktywnego strumienia. |
| `Ctrl+6` | Przełącz Gargle | Włącza lub wyłącza efekt Gargle i natychmiast stosuje go do aktywnego strumienia. |
| `Ctrl+7` | Przełącz Pogłos | Włącza lub wyłącza efekt Pogłos i natychmiast stosuje go do aktywnego strumienia. |
| `Ctrl+8` | Przełącz EQ: wzmocnienie basu | Włącza lub wyłącza pasmo EQ: wzmocnienie basu i natychmiast stosuje je do aktywnego strumienia. |
| `Ctrl+9` | Przełącz EQ: wzmocnienie sopranów | Włącza lub wyłącza pasmo EQ: wzmocnienie sopranów i natychmiast stosuje je do aktywnego strumienia. |
| `Ctrl+0` | Przełącz EQ: wzmocnienie wokalu | Włącza lub wyłącza pasmo EQ: wzmocnienie wokalu i natychmiast stosuje je do aktywnego strumienia. |

Każdy skrót odpowiada zaznaczeniu lub odznaczeniu odpowiedniej pozycji na liście **Efekty**: NVDA ogłasza, czy efekt został włączony czy wyłączony, zmiana jest zapisywana automatycznie, a kontrolka wzmocnienia dla danego pasma (jeśli dotyczy) pojawia się lub znika odpowiednio.

#### Skróty korektora

| Skrót | Funkcja | Opis |
|---|---|---|
| `Ctrl+E` | Przełącz korektor | Na każdej karcie: włącza lub wyłącza jedenastopasmowy korektor bez opuszczania bieżącej karty. NVDA ogłasza, czy został włączony, czy wyłączony. |
| `Ctrl+P` | Wybierz ustawienie wstępne | Na każdej karcie: otwiera okno z ustawieniami wstępnymi korektora. Wybranie jednego stosuje je, włącza korektor, jeśli był wyłączony, i ogłasza jego nazwę. Zob. [Jedenastopasmowy korektor](#jedenastopasmowy-korektor). |
| `Ctrl+S` | Zapisz ustawienie wstępne | Na karcie Korektor: zapisuje suwaki do wybranego ustawienia wstępnego (Zapisz ustawienie wstępne jako, gdy wybrano **Własne**). |
| `Ctrl+Shift+S` | Zapisz ustawienie wstępne jako | Na karcie Korektor: prosi o nazwę i zapisuje suwaki jako nowe ustawienie wstępne. |

#### Skróty Alt

| Skrót | Funkcja | Opis |
|---|---|---|
| `Alt+R` | Przejdź do pola wyszukiwania | Przenosi fokus do pola wyszukiwania. Radio Browser przeszukuje tekst z tego pola jednocześnie po nazwie, kraju i gatunku. |
| `Alt+V` | Dodaj / usuń ulubioną | Dodaje zaznaczoną stację do ulubionych; usuwa ją, jeśli jest już na liście. |
| `Alt+1` | Wszystkie stacje | Przełącza na kartę Wszystkie stacje. |
| `Alt+2` | Ulubione | Przełącza na kartę Ulubione. |
| `Alt+3` | Nagrywanie | Przełącza na kartę Nagrywanie. |
| `Alt+4` | Timer | Przełącza na kartę Timer. |
| `Alt+5` | Polubione utwory | Przełącza na kartę Polubione utwory. |
| `Alt+6` | Podcasty | Przełącza na kartę Podcasty. |
| `Alt+7` | Audiobooki | Przełącza na kartę Audiobooki. |
| `Alt+8` | Jukebox | Przełącza na kartę Jukebox, z fokusem w polu wyszukiwania na urządzeniach. |
| `Alt+9` | Korektor | Przełącza na kartę Korektor. |
| `Alt+K` | Zamknij | Zamyka okno; dodatek nadal odtwarza w tle. |

## Ulubione

Lista ulubionych to osobista kolekcja stacji zapisywana na stałe. Aby dodać stację, zaznacz ją na liście i naciśnij przycisk Dodaj do ulubionych albo użyj skrótu `Alt+V`. Ten sam skrót usuwa stację, która już jest na liście, gdy jest zaznaczona.

Ulubione można odtwarzać skrótami `Ctrl+Win+→` i `Ctrl+Win+←`; działają one nawet wtedy, gdy okno przeglądarki nie jest otwarte.

Aby usunąć stację z listy ulubionych, zaznacz ją i naciśnij przycisk **Usuń stację** albo klawisz `Delete`. Po usunięciu fokus i zaznaczenie automatycznie przechodzą na następną stację na liście. Jeśli usunięto ostatnią stację, fokus przechodzi na poprzednią. Jeśli lista stanie się pusta, fokus przechodzi na przycisk Odtwórz.

### Kategorie ulubionych

**Wszystkie** to stała główna lista Ulubionych. Nowe ulubione są dodawane tylko
do Wszystkich. Użyj listy **Kategoria** i jej menu kontekstowego (klawisz Menu
kontekstowe, **Shift+F10** lub kliknięcie prawym przyciskiem), aby wybrać Nowa, Zmień nazwę, Usuń,
Przenieś kategorię w górę i Przenieś kategorię w dół. Te akcje nie mają osobnych przycisków.
Usunięcie kategorii nigdy nie usuwa jej stacji. Stacja może należeć do kilku kategorii;
każda kategoria zachowuje własną kolejność. Istniejące etykiety Grupy pozostają
oddzielne i nie są konwertowane.

Gdy fokus jest na liście Kategoria, naciśnij **przecinek**, aby podnieść własną kategorię,
strzałkami wybierz jej nową pozycję i ponownie naciśnij **przecinek**, aby
upuścić ją na tej pozycji. Kategoria i zapamiętany kursor jej stacji
pozostają aktywne podczas wybierania celu. Klawisz Escape, opuszczenie listy lub upuszczenie
na tej samej pozycji anuluje przeniesienie. Wszystkie są zawsze pierwsze i nie można ich podnieść
ani użyć jako celu upuszczenia. Kolejność jest zapisywana natychmiast; przynależność do kategorii
i kursor stacji każdej kategorii pozostają bez zmian.

Na liście stacji zaznacz stacje klawiszem **`.`**, a następnie naciśnij **Ctrl+C**. Wybierz własną
kategorię, wróć do jej listy stacji i naciśnij **Ctrl+V**. Te operacje kopiują
odwołania, a nie rekordy stacji; duplikaty są pomijane. Bez zaznaczenia Ctrl+C
kopiuje stację z fokusem. Menu kontekstowe listy stacji Ulubionych udostępnia
te same akcje Kopiuj/Wklej, w tym Wklej w pustej własnej kategorii.
Te akcje nie mają osobnych przycisków.
Wewnętrzny bufor kopiowania przetrwa ukrycie okna, ale nie ponowne uruchomienie NVDA.
Dotychczasowe odtwarzanie strzałkami w lewo/prawo, Spacja, Enter, zaznaczanie zakresów oraz zmiana kolejności
przecinkiem (podnieś/upuść) pozostają dostępne. Na liście stacji przecinek zmienia kolejność tylko w bieżącej kategorii.
Delete we własnej kategorii usuwa przynależność po potwierdzeniu; Delete we
Wszystkich usuwa ulubioną i jej przynależność do kategorii po potwierdzeniu.

**Ctrl+Win+PageUp / PageDown** przełącza kategorie, w tym Wszystkie. Na aktywnej
stronie Ulubionych aktualizuje to listę i przywraca jej kursor bez odtwarzania.
Poza nią zaczyna grać pierwsza stacja; pusta kategoria nie zmienia
odtwarzania. Te skróty ogłaszają tylko nazwę kategorii. Bezpośrednie przeglądanie
listy Kategoria udostępnia jej nazwę i liczbę stacji. **Ctrl+Win+Left/Right**
nawiguje następnie w obrębie wybranej kategorii. Nawigacja odtwarzania synchronizuje
zaznaczenie w Ulubionych bez przenoszenia fokusu klawiatury; filtr ukrywający tę stację
jest czyszczony. Okno zapisu profilu wskazuje wybraną stację docelową.

Po usunięciu z własnej kategorii fokus pozostaje na liście stacji, a zaznaczana jest
następna ocalała stacja albo poprzednia, jeśli nie ma następnej.
Usuwanie zbiorcze i filtry zachowują ocalały punkt kotwiczenia kursora. Jeśli
kategoria stanie się pusta, fokus przechodzi na Odtwórz, tak jak we Wszystkich.

Przy pierwszym zwykłym wejściu na listę w każdej kategorii na ponownie użyte okno
natywne ogłaszanie listy/stacji przez NVDA odbywa się przed krótką pomocą klawiaturową. Zwykła nawigacja,
odświeżanie i powtórne powroty nie powtarzają pomocy. Naciśnij **Strzałkę w górę** bez
modyfikatorów na pierwszej stacji, aby zażądać jej ponownie bez zmiany zaznaczenia.
Strzałka w górę w innych miejscach zachowuje natywne działanie. Pomoc we Wszystkich pomija Wklej, które
jest tam niedostępne. Pomoc używa komunikatów NVDA o normalnym priorytecie po natywnej obsłudze fokusu elementu,
bez stałych opóźnień czasowych i bez zastępowania ogłoszenia stacji.

Ostatnia kategoria, każdy kursor i obie kolejności kategorii/elementów są zapisywane w
`favoriteCategories.json` obok `freeAudio_favorites.json`. Ich przywrócenie
nie uruchamia odtwarzania. Oryginalny plik ulubionych pozostaje wstecznie zgodny.
Kategorie odwołują się do UUID, a dla starszych stacji bez UUID do skrótu adresu URL;
zmiana takiego starszego adresu może wymagać ponownego dodania przynależności. UUID muszą
jednoznacznie identyfikować stacje, tak jak w istniejącej architekturze ulubionych.
Brakujące/usunięte odwołania są usuwane. Nieprawidłowe metadane kategorii wracają do
Wszystkich i są kopiowane przed pierwszym zapisem zastępującym. Wykonaj kopię **obu** plików:
istniejące eksporty JSON/M3U nadal eksportują Wszystkie bez metadanych kategorii. Starsze
wersje dodatku ignorują kategorie. Nazwy kategorii użytkownika nie są tłumaczone.

### Zaznaczanie i usuwanie wielu elementów

Ulubione, Polubione utwory, biblioteka Audiobooków i lista Jukeboksa umożliwiają zaznaczenie kilku elementów i usunięcie ich razem jednym krokiem:

- Naciśnij **`.`** (kropka) na wyróżnionym elemencie, aby go zaznaczyć lub odznaczyć. Ulubione stacje używają istniejącego przetłumaczonego komunikatu „Zaznaczono: …” lub „Odznaczono: …” jeden raz, bez dodanej liczby zaznaczonych i bez drugiego sztucznego odczytu wiersza. Wiersz zaznaczonego elementu jest oznaczany jako „(zaznaczony)”, dzięki czemu jego stan pozostaje czytelny, gdy poruszasz się dalej po liście.
- Naciśnij **`Shift+Home`**, aby zaznaczyć lub odznaczyć wszystkie elementy od bieżącego do pierwszego na liście, albo **`Shift+End`**, aby zrobić to samo do ostatniego elementu. To, czy zakres zostanie zaznaczony, czy odznaczony, zależy od stanu bieżącego elementu, więc cały zakres zawsze zmienia się w jedną stronę w jednej akcji. Po wykonaniu fokus przechodzi na dalszy koniec zakresu, a NVDA ogłasza, ile elementów się zmieniło.
- Naciśnij **`Delete`**, aby usunąć wszystkie zaznaczone elementy naraz. Jeśli nic nie jest zaznaczone, `Delete` nadal usuwa tylko aktualnie wybrany element, tak jak dotychczas; w bibliotece Audiobooków freeAudio najpierw prosi o potwierdzenie.
- Menu kontekstowe każdej listy (klawisz Menu kontekstowe / `Shift+F10`) zawiera polecenie **Usuń zaznaczone**, aktywne tylko wtedy, gdy zaznaczony jest co najmniej jeden element, które robi to samo.
- Przed usunięciem pojawia się jedno okno potwierdzenia podsumowujące, ile elementów zostanie usuniętych.

Zaznaczenia są przypisane do danej listy i znikają po usunięciu elementów (lub po ich indywidualnym odznaczeniu); nie są zapisywane między sesjami.

Listy zakładek na kartach Podcasty, Audiobooki i Jukebox używają tego samego zaznaczania klawiszem `.`, a zaznaczone zakładki są tymi, na których działają polecenia **Usuń zaznaczone**, **Powtarzaj między zaznaczonymi zakładkami** i **Zapisz fragment między zaznaczonymi zakładkami** — zob. [Zakładki](#zakładki).

### Eksportowanie i importowanie ulubionych

Karta Ulubione zawiera dwa przyciski do tworzenia kopii zapasowej listy stacji i jej przywracania:

**Eksportuj ulubione…** — zapisuje całą listę ulubionych do pliku. Okno dialogowe zapisu umożliwia wybór jednego z dwóch formatów:

- **JSON** (`.json`) — pełna kopia zapasowa zachowująca nazwy stacji, adresy URL strumieni i wszystkie metadane. Zalecany do późniejszego przywrócenia listy lub przeniesienia jej na inny komputer.
- **Lista odtwarzania M3U** (`.m3u`) — standardowy format listy odtwarzania zgodny z większością odtwarzaczy multimedialnych i aplikacji radiowych. Należy pamiętać, że format M3U nie przechowuje wszystkich metadanych stacji, więc przywracanie z pliku M3U może skutkować mniejszą ilością szczegółów niż kopia zapasowa JSON.

**Importuj ulubione…** — ładuje stacje z wcześniej wyeksportowanego pliku JSON lub M3U. Po wybraniu pliku pojawi się pytanie o sposób dodania stacji:

- **Tak (Scal)** — dodaje importowane stacje do istniejącej listy bez usuwania bieżących ulubionych. Zduplikowane stacje nie są dodawane dwukrotnie.
- **Nie (Zastąp)** — całkowicie usuwa bieżącą listę ulubionych i zastępuje ją zawartością importowanego pliku.
- **Anuluj** — powraca do przeglądarki bez wprowadzania żadnych zmian.

Po udanym imporcie lista ulubionych, lista stacji zaplanowanych nagrań i lista stacji timera są odświeżane automatycznie.

### Porządkowanie ulubionych w grupy

Ulubione mogą należeć do folderu/grupy, pokazywanej na liście jako przyrostek „— Grupa” po nazwie stacji (na przykład „NPR Newscast — NPR”).

- **Import z M3U** — jeśli plik używa znacznika `group-title` (konwencji stosowanej przez DVBViewer i większość innych edytorów oraz odtwarzaczy M3U) do porządkowania stacji w foldery, freeAudio odczytuje go i podczas importu zachowuje grupę każdej stacji. Eksport ulubionych z powrotem do M3U zapisuje ten sam znacznik, więc struktura folderów przetrwa pełny cykl przez freeAudio.
- **Ręczne przypisywanie lub usuwanie grupy** — zaznacz jedno lub więcej ulubionych klawiszem `.` (zobacz [Zaznaczanie i usuwanie wielu elementów](#zaznaczanie-i-usuwanie-wielu-elementów) powyżej), a następnie wybierz **Przypisz do grupy…** z menu kontekstowego (klawisz Menu kontekstowe / `Shift+F10`) i wpisz nazwę grupy. Pozostaw pole puste, aby zamiast tego usunąć zaznaczone ulubione z ich grupy. Jeśli nic nie jest zaznaczone, polecenie dotyczy aktualnie wybranej ulubionej.
- **Filtrowanie według grupy** — pole Filtr nad listą ulubionych dopasowuje również nazwy grup i akceptuje wiele słów, z których każde może pasować do innego pola. Na przykład wpisanie `Houston Classical` znajdzie „Houston Public Media Classical”, chociaż ta dokładna fraza nigdzie nie występuje — „Houston” pasuje do grupy, a „Classical” do nazwy stacji.

### Zmiana kolejności ulubionych

Po zaznaczeniu stacji na karcie Ulubione naciśnij `przecinek`, aby wejść w tryb przenoszenia — usłyszysz sygnał. Przejdź strzałkami do pozycji docelowej, a następnie naciśnij `przecinek` ponownie. Stacja zostanie umieszczona w wybranym miejscu, a nowa kolejność zapisana natychmiast. Ponowne naciśnięcie przecinka w tej samej pozycji anuluje przenoszenie.

### Bezpośrednie skróty klawiszowe do ulubionych stacji

Każda stacja z listy ulubionych jest zarejestrowana jako osobny skrypt w oknie Zdarzeń wejścia NVDA, w kategorii **freeAudio Stations**. Możesz przypisać dowolny skrót klawiszowy do dowolnej stacji i nacisnąć go z dowolnego miejsca — bez konieczności otwierania okna przeglądarki.

Aby przypisać skrót:

1. Otwórz menu NVDA → Preferencje → Zdarzenia wejścia.
2. Rozwiń kategorię **freeAudio Stations**.
3. Znajdź stację po nazwie, zaznacz ją i naciśnij **Dodaj**.
4. Naciśnij żądaną kombinację klawiszy i potwierdź.

Po naciśnięciu skrótu stacja uruchamia się natychmiast. Jeśli stacja zostanie usunięta z ulubionych, jej wpis zniknie z kategorii, a przypisany skrót zostanie automatycznie wyczyszczony przez NVDA. Po dodaniu nowej stacji do ulubionych pojawia się ona w kategorii od razu — nie trzeba ponownie otwierać okna Zdarzeń wejścia.

### Dodawanie własnej stacji

Aby dodać stację, której nie ma w Radio Browser, użyj przycisku Dodaj własną stację. W wyświetlonym oknie wpisz nazwę stacji i adres URL strumienia, aby dodać ją bezpośrednio do ulubionych. Własne stacje można odtwarzać i przenosić tak samo jak pozostałe ulubione.

W tym oknie dialogowym dostępne są dwa dodatkowe przyciski:

- **Testuj adres URL** — sprawdza wpisany adres URL strumienia przed dodaniem stacji i ogłasza, czy jest on dostępny. Przydatne do wykrycia literówki lub martwego łącza, zanim trafi ono do listy ulubionych.
- **Dodaj do katalogu Radio Browser…** — otwiera [stronę zgłoszeniową Radio Browser](https://www.radio-browser.info/add) w domyślnej przeglądarce, dzięki czemu po potwierdzeniu działania stacji można podzielić się nią z szerszą społecznością Radio Browser. Zobacz sekcję [Dodawanie stacji do Radio Browser](#dodawanie-stacji-do-radio-browser) powyżej, aby dowiedzieć się, czego oczekuje formularz zgłoszeniowy.

### Profil audio stacji

**Zapisz profil audio dla tej stacji** wskazuje wybraną stację docelową
i oferuje sześć niezależnie scalanych wariantów:

| Wariant | Aktualizowane ustawienia |
| --- | --- |
| Tylko głośność | Głośność odtwarzania |
| Tylko efekty | Aktywne efekty i ich parametry wzmocnienia |
| Głośność i efekty | Oba powyższe |
| Tylko korektor | Włączenie/wyłączenie korektora graficznego i wzmocnienia wszystkich jedenastu pasm |
| Głośność i korektor | Głośność i korektor graficzny |
| Głośność, korektor i efekty | Wszystkie trzy grupy |

Niewybrane grupy i nieznane starsze pola są zachowywane. Przy zmianie stacji
brakujące grupy korzystają z konfiguracji globalnej, a nie z nadpisań
poprzedniej stacji. Zastosowanie profilu aktualizuje odtwarzacz i wyświetlane
wartości, nie zapisując ich w konfiguracji globalnej. Stacja ma jeden profil
wspólny dla Wszystkich i każdej własnej kategorii. Pozostałe media zachowują
swoje wybory prędkości/transpozycji.

Starsze pola `volume`, `fx` i `eq_gains` nadal się wczytują bez destrukcyjnej migracji.
Dawne `eq_gains` to parametry efektów Wzmocnienie basów/sopranów/wokalu, **a nie** jedenaście
pasm korektora graficznego; pozostają w Efektach. Nowe `graphic_eq` przechowuje `enabled` i jedenaście
uporządkowanych wartości `gains`. Starszy profil bez niego używa globalnego korektora graficznego. Starsze wersje dodatku
bez graficznego korektora stacji ignorują to pole, ale zachowują pierwotne pola profilu. Czytniki profili dziesięciopasmowych nie rozumieją profili z jedenastoma wzmocnieniami i wracają do globalnego korektora. Jeśli możesz wrócić do starszej wersji, wykonaj kopię zapasową profili stacji przed ich nadpisaniem. Istniejące profile z dziewięcioma i dziesięcioma wzmocnieniami wczytują się z nowymi pasmami płaskimi, bez przepisywania zapisanych danych.

Ręczne kontrolki korektora aktualizują odpowiednie globalne wartości domyślne jak dotąd,
zachowując pozostałe aktualnie wyświetlane pasma stacji. Przycisk Zapisz na stronie
korektora zapisuje całą wyświetlaną krzywą jako konfigurację globalną, a nie jako
profil stacji. Zapisz profil audio przechwytuje bieżące ustawienia odtwarzacza.
**Wyczyść profil audio** usuwa cały profil stacji; następne odtwarzanie
używa wartości globalnych. Nie wprowadzono osobnego polecenia czyszczenia jednej grupy.
Oba przyciski profilu wymagają zaznaczonej ulubionej stacji.

Jeśli nie można wczytać głównego pliku ulubionych, odwołania do kategorii są zachowywane, a plik jest chroniony przed zapisem do końca sesji. Sprawdź dziennik NVDA, przywróć lub napraw plik i uruchom ponownie NVDA, zanim ponownie zapiszesz ulubione. Pliki ulubionych UTF-8 z BOM są akceptowane.

## Jedenastopasmowy korektor

Karta **Korektor** jest ostatnią kartą w przeglądarce stacji (`Alt+9`, gdy wszystkie moduły są włączone). Użyj **Korektor wł./wył.**, aby go włączyć lub wyłączyć. Wyłączenie zachowuje ustawienia pasm. `Ctrl+E` robi to samo z dowolnej karty.

Jedenaście suwaków steruje pasmami **32, 64, 125, 250, 500, 1000, 2000, 4000, 8000, 12000 i 16000 Hz**, od **−20 do +20 dB** w krokach co 1 dB. Użyj Tab i Shift+Tab, aby dojść do suwaka, a następnie reguluj go tak jak własne suwaki głosu NVDA: `↑` i `Page Up` zwiększają wartość, `↓` i `Page Down` ją zmniejszają, `Page Up` i `Page Down` zmieniają ją co 3 dB, a `Home` i `End` przeskakują do najwyższej i najniższej wartości. NVDA ogłasza częstotliwość, gdy pasmo otrzymuje fokus, także przy nawigacji klawiszem Tab. Regulacje strzałkami ogłaszają wyłącznie wartość ze znakiem w dB przez natywny dostępny suwak, bez drugiego komunikatu w kolejce. Zmiany działają podczas odtwarzania.

Lista **Ustawienie wstępne** znajduje się między polem wyboru a suwakami. Wybranie ustawienia wstępnego ustawia wszystkie jedenaście suwaków na jego krzywą i, jeśli korektor jest wyłączony, włącza go. Wbudowane ustawienia wstępne to Płaski, Klasyczny, Klub, Dance, Wzmocnienie basów, Wzmocnienie wysokich, Słuchawki, Na żywo, Impreza, Pop, Reggae, Rock, Ska, Łagodny, Techno i Mowa (mniej dudnienia i wyraźniejsze głosy, przydatne w podcastach i audiobookach), a po nich ustawienia dodane przez Ciebie. To punkty wyjścia: wbudowane krzywe są umiarkowane i żadne pasmo nie przekracza +9 dB. **Własne** oznacza, że suwaki nie należą do żadnego ustawienia wstępnego; ponowne wybranie go przywraca ostatnią ręcznie utworzoną krzywą. Poruszenie suwakiem przy wybranym ustawieniu wstępnym pozostawia je wybrane i oznacza jako „(zmodyfikowane)”, dopóki go nie zapiszesz lub nie wybierzesz innego. Wybierz **Płaski**, aby ustawić wszystkie jedenaście pasm z powrotem na 0 dB.

Ustawienia wstępne można edytować, usuwać i dodawać:

- **`Ctrl+S`** zapisuje suwaki do wybranego ustawienia wstępnego, także wbudowanego. Gdy wybrano **Własne**, działa jak Zapisz ustawienie wstępne jako.
- **`Ctrl+Shift+S`** prosi o nazwę i zapisuje suwaki jako nowe ustawienie wstępne. Jeśli nazwa jest już używana, przed zastąpieniem zostaniesz o to zapytany.
- Menu kontekstowe listy ustawień wstępnych (klawisz Aplikacji, `Shift+F10` lub prawy przycisk myszy) oferuje **Zapisz ustawienie wstępne**, **Zapisz ustawienie wstępne jako**, **Usuń ustawienie wstępne** i **Przywróć domyślne ustawienia wstępne**. Usuń usuwa wybrane ustawienie wstępne po potwierdzeniu, także wbudowane. Przywróć domyślne ustawienia wstępne przywraca usunięte wbudowane ustawienia wstępne i odrzuca Twoje zmiany w nich; utworzone przez Ciebie ustawienia są zachowywane.
- Twoje zmiany są przechowywane w pliku `freeAudio_eq_presets.json` w folderze konfiguracji NVDA. Wbudowane ustawienia wstępne, których nigdy nie zmieniłeś, mogą więc nadal być ulepszane przez aktualizacje dodatku.
- Ustawienie wstępne tylko wypełnia suwaki. Aby zachować krzywą dla jednej stacji, zapisz ją w profilu audio stacji (zob. [Profil audio stacji](#profil-audio-stacji)).

`Ctrl+E` (korektor wł./wył.) i `Ctrl+P` (wybór ustawienia wstępnego w oknie) działają na każdej karcie Przeglądarki stacji, więc możesz zmieniać ustawienia wstępne bez przełączania kart.

Wartości suwaków są stosowane i zapisywane w konfiguracji NVDA na bieżąco podczas zmiany i są przywracane po uruchomieniu NVDA. Korektor zapewnia globalne wartości domyślne dla stacji i innych mediów; element z zapisanym profilem korektora graficznego zastępuje te wartości domyślne. Edycja lub przełączanie krzywej załadowanej stacji zachowuje jej pozostałe pasma. Istniejące ustawienia wzmocnienia zachowują położenie pasm, w tym 16000 Hz. Dawne wzmocnienie 62 Hz steruje teraz pasmem 64 Hz. Nowe 32 Hz zaczyna od 0 dB; starsze ustawienia dziewięciopasmowe dostają też płaskie pasmo 12000 Hz.

Gdy wszystkie pasma są na 0 dB, korektor zachowuje pierwotną głośność. Każdy suwak reguluje swój filtr szczytowy bez automatycznej zmiany ogólnej głośności. Strumienie odtwarzania i wywołania zwrotne DSP używają 32-bitowych liczb zmiennoprzecinkowych, zachowując wartości korektora powyżej pełnej skali aż do końcowego miksowania głośności kanałów. Niższa głośność odtwarzania zapobiega więc możliwemu do uniknięcia wewnętrznemu przesterowaniu PCM16; wystarczająco duże podbicia nadal mogą przeciążyć wyjście końcowe. Nie ma stałego przedwzmacniacza, automatycznej normalizacji ani nowego limitera. Efekt Dziwny zachowuje swoją pierwotną charakterystykę w dziedzinie PCM16 dzięki jawnej konwersji bufora zmiennoprzecinkowego.

Aby przełączać korektor przy zamkniętej przeglądarce, przypisz gest do polecenia **Włącz lub wyłącz korektor** w menu NVDA → Preferencje → Zdarzenia wejścia → **freeAudio**. To polecenie nie ma domyślnego gestu. Istniejące efekty wzmocnienia basów, wysokich tonów i wokalu pozostają dostępne obok jedenastopasmowego korektora.

## Efekt Dziwny

**Dziwny** pojawia się na liście efektów w przeglądarce stacji i w ustawieniach freeAudio zaraz po **Reverb**. Zaznacz lub odznacz go, aby włączyć lub wyłączyć jego wyprostowany, nieliniowy dźwięk. Można go łączyć z korektorem i innymi efektami.

Aby zapisać jego stan dla ulubionej stacji, użyj **Zapisz profil audio** i wybierz **Tylko efekty** lub **Głośność i efekty**. Zapisany stan włączenia jest przywracany razem z pozostałymi efektami stacji. Stacje bez profilu używają globalnych ustawień efektów. **Włącz lub wyłącz efekt Dziwny** jest też dostępne w oknie Zdarzenia wejścia NVDA w kategorii **freeAudio**, bez domyślnego gestu.

## Rozpoznawanie muzyki

Trzykrotne naciśnięcie `Ctrl+Win+I` uruchamia rozpoznawanie muzyki przez Shazam dla aktualnie odtwarzanego strumienia. Rozpoznawanie zaczyna się tylko wtedy, gdy nie są dostępne metadane ICY, czyli informacje o utworze nadawane przez stację; jeśli metadane są dostępne, zostaną zamiast tego skopiowane do schowka. Czterokrotne naciśnięcie `Ctrl+Win+I` wymusza rozpoznawanie, nawet gdy stacja wysyła metadane, co pomaga, gdy są błędne.

Rozpoznawanie działa następująco: za pomocą ffmpeg ze strumienia pobierana jest krótka próbka dźwięku (ffmpeg przedstawia się tak jak odtwarzacz multimedialny, więc stacje odmawiające obsługi nieznanych programów nadal odpowiadają), stosowany jest algorytm odcisków palców Shazam, a wynik jest wysyłany na serwery Shazam. Jeśli rozpoznanie się powiedzie, tytuł utworu, wykonawca, album i rok wydania są ogłaszane przez NVDA i automatycznie kopiowane do schowka. Jeśli włączona jest opcja **Zapisuj polubione utwory do pliku tekstowego**, wynik rozpoznawania jest także dopisywany do pliku `likedSongs.txt`.

Rozpoznawanie pobiera próbkę z dźwięku, którego faktycznie słuchasz. Jeśli cofnięto stację na żywo za pomocą przesunięcia czasowego, próbka pochodzi z miejsca, którego słuchasz, a nie z krawędzi na żywo; w odcinkach podcastów, audiobookach i utworach jukeboksa pochodzi z bieżącej pozycji odtwarzania.

Jeśli ffmpeg nie może odczytać strumienia bezpośrednio — na przykład dlatego, że stacja odrzuca jego połączenie, albo dlatego, że adres strumienia kończy się na `.nsv` (typowe dla serwerów SHOUTcast), co powoduje błędne rozpoznanie formatu dźwięku przez ffmpeg — freeAudio sam nagrywa krótką próbkę ze strumienia i każe ffmpeg zdekodować ten plik. Dzieje się to automatycznie; nie ma na to żadnego ustawienia.

**Informacja dźwiękowa:** dwa rosnące sygnały oznaczają start rozpoznawania, a dwa opadające sygnały jego koniec. Krótki sygnał jest odtwarzany co 2 sekundy, gdy proces trwa.

**Wymaganie:** potrzebny jest `ffmpeg.exe`. Plik `ffmpeg.exe` umieszczony w folderze dodatku zostanie użyty automatycznie; jeśli znajduje się gdzie indziej, ścieżkę można ustawić w Ustawieniach. Pobierz ffmpeg ze strony [ffmpeg.org](https://ffmpeg.org/download.html).

**Uwaga dotycząca stacji wstawiających reklamy:** niektóre stacje wysyłają krótką reklamę do każdego nowego połączenia nawiązanego z ich strumieniem, oddzielnie od audycji, której już słuchasz. Rozpoznawanie unika próbkowania tej reklamy, ponownie wykorzystując istniejące połączenie freeAudio ze strumieniem w tle (to samo, które jest używane dla [Time-shift (cofanie radia na żywo)](#time-shift-cofanie-radia-na-żywo)) zamiast otwierać nowe, dzięki czemu rozpoznaje to, co faktycznie gra, a nie reklamę. Działa to automatycznie i nie wymaga konfiguracji.

## Kopia dźwięku

Skrót `Ctrl+Win+M` kopiuje aktualnie odtwarzany strumień na drugie urządzenie wyjściowe audio równocześnie z głównym odtwarzaniem. Przydaje się to do słuchania na dwóch różnych urządzeniach jednocześnie, na przykład przez głośniki i słuchawki.

Po pierwszym naciśnięciu pojawia się okno wyboru z listą dostępnych urządzeń wyjściowych. Po wybraniu urządzenia rozpoczyna się kopiowanie, a główne odtwarzanie trwa bez przerwy. Ponowne naciśnięcie skrótu zatrzymuje kopiowanie.

**Przykłady użycia:**

- **Głośniki + słuchawki** — pozwól drugiej osobie słuchać tej samej audycji w słuchawkach, podczas gdy Ty słuchasz przez głośniki komputera.
- **Konfiguracja nagrywania** — skieruj główne wyjście na głośniki, a drugie na zewnętrzny rejestrator albo interfejs audio w celu zewnętrznego nagrywania.
- **Kilka pomieszczeń** — odtwarzaj równocześnie przez głośnik Bluetooth i wbudowany głośnik; bez dodatkowego oprogramowania, aby przenieść dźwięk do innego pomieszczenia.
- **Monitorowanie zdalne** — podczas udostępniania ekranu albo pracy przez zdalny pulpit strumień może być słyszany jednocześnie po stronie lokalnej i zdalnej.

## Tryb Obligato

Skrót `Ctrl+Win+Shift+M` odtwarza ulubioną stację cicho w tle, na zupełnie osobnym silniku audio niż główny odtwarzacz — jak delikatne tło muzyczne grające pod tym, co akurat robisz.

Po pierwszym naciśnięciu otwiera się okno z trzema kontrolkami:

- **Stacja w tle** — lista Twoich ulubionych stacji, z której wybierasz, która ma grać w pętli w tle. Wymaga co najmniej jednej ulubionej; jeśli lista ulubionych jest pusta, freeAudio informuje, że najpierw trzeba dodać stację (`Ctrl+Win+V`, gdy stacja gra).
- **Wyjście audio** — urządzenie, przez które gra stacja w tle: **Takie samo jak główne wyjście** (domyślnie), **Domyślne systemowe** albo dowolne konkretne urządzenie widoczne dla freeAudio.
- **Głośność w tle** — jak głośno gra stacja w tle, jako procent bieżącej głośności głównego odtwarzacza (25%, 50%, 75%, 100%, 125% lub 150%). Twoje wybory są zapamiętywane na przyszłość.

Po uruchomieniu stacja w tle gra niezależnie od głównego odtwarzacza — przełączanie stacji, podcastów lub audiobooków w głównym odtwarzaczu albo jego całkowite zatrzymanie nie przerywa trybu Obligato. Dwie rzeczy pozostają automatycznie powiązane z głównym odtwarzaczem:

- **Głośność** — głośność w tle jest stale utrzymywana na wybranym procencie aktualnej głośności głównego odtwarzacza, więc zwiększanie lub zmniejszanie głośności głównej (`Ctrl+Win+↑`/`↓`) skaluje muzykę w tle w ten sam sposób.
- **Pauza** — wstrzymanie głównego odtwarzacza (`Ctrl+Win+P`) wstrzymuje też stację w tle, a wznowienie głównego odtwarzacza ją wznawia. Pełne zatrzymanie głównego odtwarzacza nie jest traktowane jako pauza, więc stacja w tle gra dalej.

Naciśnij `Ctrl+Win+Shift+M` ponownie w dowolnym momencie, aby zatrzymać tryb Obligato.

## Nagrywanie

Nagrania są domyślnie zapisywane w `Documents\freeAudio Recordings\`. Nazwa pliku zawiera nazwę stacji albo tytuł utworu w trybie nagrywania utworu oraz czas rozpoczęcia nagrywania. Folder nagrań można w dowolnej chwili zmienić w menu NVDA → Preferencje → Ustawienia → freeAudio → **Folder nagrań**.

Ustawienie **Format zapisu nagrań** określa sposób zapisywania zakończonych nagrań:

- **Oryginalny format strumienia** zapisuje transmisję dokładnie tak, jak została odebrana. Dlatego transmisja HLS może utworzyć plik `.ts`.
- **Tylko dźwięk, oryginalny kodek** usuwa warstwę obrazu lub kontenera bez ponownego kodowania dźwięku. Na przykład dźwięk AAC z nagrania HLS w pliku `.ts` jest zwykle zapisywany jako `.m4a`, z zachowaniem jakości transmisji.
- **MP3** po zakończeniu nagrania konwertuje dźwięk z wybraną przepływnością. Konwersja korzysta z pliku `ffmpeg.exe` dołączonego do freeAudio i działa w tle, aby NVDA pozostawał responsywny. Jeśli konwersja się nie powiedzie, zachowany zostanie plik oryginalny.

**Nagrywanie natychmiastowe:** podczas odtwarzania stacji naciśnij `Ctrl+Win+E` raz. Naciśnij ponownie, aby zatrzymać. Odtwarzanie trwa bez przerwy.

**Nagrywanie utworu (bieżący utwór):** Naciśnij szybko `Ctrl+Win+E` **dwa razy**, gdy gra stacja nadająca metadane ICY. Nagrywanie rozpoczyna się chwilę po drugim naciśnięciu — freeAudio czeka krótko na wypadek trzeciego naciśnięcia — a plik otrzymuje nazwę bieżącego tytułu utworu. Gdy stacja zapowie następny utwór, nagrywanie w tym miejscu się kończy, a NVDA ogłasza nazwę zapisanego pliku. Aby zakończyć wcześniej, ponownie naciśnij `Ctrl+Win+E` dwa razy. Jeśli bieżąca stacja nie nadaje metadanych ICY, nagrywanie utworu jest niedostępne, a NVDA poinformuje cię o tym.

**Nagrywanie każdego utworu:** Naciśnij szybko `Ctrl+Win+E` **trzy razy**, aby nagrywać każdy utwór, który gra stacja, dopóki nie zatrzymasz nagrywania. freeAudio utrzymuje jedno połączenie i rozpoczyna nowy plik przy każdej zmianie utworu, więc nic nie ginie między utworami. Każdy utwór jest zapisywany jako osobny plik, nazwany od tytułu i czasu rozpoczęcia. Gdy nagrywanie się zaczyna, NVDA ogłasza, że nagrywany jest każdy utwór, i podaje bieżący tytuł. Aby zatrzymać, naciśnij `Ctrl+Win+E` dwa razy; NVDA ogłosi, ile utworów zapisano.

Kilka szczegółów o nagrywaniu każdego utworu:

- Pierwszy utwór (nagrywany od chwili naciśnięcia klawiszy) i ostatni (urwany w chwili zatrzymania) są niekompletne, dlatego ich nazwy plików zawierają **(partial)** — na przykład `Artist - Title (partial) - 2026-10-09 10-15.mp3`.
- Fragmenty krótsze niż 15 sekund — dżingle, zapowiedzi reklam lub tytuł migający między dwiema wartościami — są odrzucane zamiast zapisywane.
- Wymaga to, by stacja wysyłała tytuły utworów wewnątrz samego strumienia audio (metadane ICY). Stacji HLS (`.m3u8`) ani serwerów, które nie wysyłają tytułów w ten sposób, nie da się podzielić na utwory; NVDA poinformuje o tym i nic nie zostanie nagrane.
- Gdy nagrywanie trwa, `Ctrl+Win+I` ogłasza utwór nagrywany w tej chwili, a nie ten, od którego nagrywanie się zaczęło.

**Nagrywanie zaplanowane:** otwórz kartę Nagrywanie w przeglądarce. Wybierz stację z ulubionych, wpisz godzinę rozpoczęcia w formacie GG:MM i czas trwania w minutach, wybierz jeden lub więcej aktywnych dni, a następnie ustaw tryb powtarzania i tryb nagrywania:

Pole **Filtr** nad listą stacji pozwala zawężać listę ulubionych w czasie rzeczywistym, aby szybko znaleźć stację, którą chcesz zaplanować.

**Aktywne dni:** zaznacz jeden lub więcej dni tygodnia. W trybie jednorazowym dla każdego wybranego dnia tworzona jest osobna pozycja, ustawiona na najbliższe wystąpienie tego dnia. W trybie cyklicznym nagrywanie powtarza się tylko w zaznaczonych dniach. Jeśli nie zaznaczono żadnych dni, nagrywanie nie jest ograniczone do konkretnych dni.

**Tryb powtarzania:**

- **Nagraj raz** — nagrywa jednorazowo w każdym wybranym dniu. Każda pozycja jest ustawiona na najbliższe wystąpienie tego dnia; jeśli dzisiejsza godzina już minęła, pozycja jest automatycznie przenoszona na ten sam dzień następnego tygodnia.
- **Powtarzaj co tydzień** — powtarza się co tydzień w wybranych aktywnych dniach, dopóki nie zostanie usunięte z listy harmonogramu.

**Zapisz nagranie w:** dla każdego zaplanowanego nagrania możesz wybrać zapis w domyślnym folderze nagrań albo we własnym folderze. Przycisk **Przeglądaj...** pozwala wybrać folder interaktywnie. Jeśli wybrany folder stanie się niedostępny, nagranie zostanie zapisane w folderze domyślnym, a Ty zostaniesz o tym powiadomiony.

**Tryb nagrywania:**

- **Nagrywaj podczas słuchania** — odtwarza i nagrywa jednocześnie przez backend BASS.
- **Tylko nagrywaj** — nagrywa cicho w tle bez wyjścia audio; silnik nagrywania łączy się bezpośrednio ze strumieniem.

Po dodaniu harmonogramu pojawia się on na liście poniżej. Przycisk **Usuń zaznaczone** usuwa harmonogram, a **Edytuj zaznaczone** pozwala zmienić jego godzinę, czas trwania, tryb powtarzania, aktywne dni, tryb nagrywania lub folder docelowy.

NVDA ogłasza rozpoczęcie i zakończenie nagrywania. Jeśli NVDA zostanie uruchomiony ponownie podczas aktywnego zaplanowanego nagrywania, nagrywanie zostanie automatycznie wznowione po uruchomieniu.

**Jak łączą się nagrania:** Nagrania natychmiastowe, utworów i każdego utworu otwierają własne połączenie ze stacją zamiast kopiować to, czego słuchasz, więc nagranie natychmiastowe lub każdego utworu trwa dalej, gdy wstrzymasz odtwarzanie lub przełączysz się na inną stację — kontynuuje ze stacją, od której się zaczęło. Zatrzymanie odtwarzania przez `Ctrl+Win+S` podczas nagrywania najpierw prosi o potwierdzenie, ponieważ kończy to również nagrywanie. Ceną osobnego połączenia jest to, że stacja serwująca krótką reklamę każdemu nowemu połączeniu może umieścić tę reklamę na początku pliku.

**Zachowywanie bufora time-shift:** oprócz opisanych wyżej trybów nagrywania freeAudio może zapisać bufor time-shift stacji jako zwykłe nagranie, gdy przełączasz się na inną stację lub zatrzymujesz odtwarzanie. Domyślnie ta opcja jest wyłączona — zob. [Zapisywanie bufora przy zmianie stacji lub zatrzymaniu](#zapisywanie-bufora-przy-zmianie-stacji-lub-zatrzymaniu).

## Time-shift (cofanie radia na żywo)

Time-shift pozwala cofnąć aktualnie słuchaną stację jak DVR lub kaseta magnetofonowa — zatrzymaj chwilę, cofnij się o kilka minut i dogoń transmisję na żywo, kiedy chcesz. Odtwarzanie nie musi się zatrzymywać: cofanie i przewijanie do przodu odbywają się natychmiast na tym samym strumieniu audio.

Ta funkcja jest **domyślnie wyłączona**. Włącz ją w menu NVDA → Preferencje → Ustawienia → freeAudio → **Włącz bufor time-shift (cofanie radia na żywo)** lub przełącz natychmiast w dowolnym momencie za pomocą `Ctrl+Win+T`.

> **Uwaga:** freeAudio przez cały czas utrzymuje niewielkie przechwytywanie w tle aktualnie odtwarzanej stacji — nie tylko wtedy, gdy to ustawienie jest włączone — ponieważ [Rozpoznawanie muzyki](#rozpoznawanie-muzyki) polega na nim, aby unikać reklam, jak opisano w tej sekcji. Gdy to ustawienie jest **wyłączone**, przechwytywanie w tle obejmuje około ostatnich 45 sekund, a `Ctrl+Win+J`/`Ctrl+Win+K` pozostają niedostępne — zmienia się tylko rozmiar bufora, a nie to, czy działa. Włączenie ustawienia powiększa to samo przechwytywanie do pełnego bufora cofania opisanego poniżej.

### Jak to działa

Po włączeniu freeAudio ciągle przechwytuje aktualnie odtwarzaną stację do lokalnego, obrotowego bufora w tle, niezależnie od zwykłego odtwarzania. Bufor przechowuje najnowszy dźwięk, do długości ustawionej w opcji **Czas trwania bufora time-shift**; starszy dźwięk jest automatycznie usuwany z początku w miarę nadchodzenia nowego, więc bufor zawsze przedstawia „niedaleką przeszłość” względem krawędzi transmisji na żywo. Czas bufora określa się w ustawieniach.

- **`Ctrl+Win+J`** — cofnij o 15 sekund. Pierwsze naciśnięcie przełącza z odtwarzania na żywo na odtwarzanie z time-shiftem, zaczynając 15 sekund za krawędzią na żywo. Każde kolejne naciśnięcie cofa o kolejne 15 sekund, do limitu bufora.
- **`Ctrl+Win+K`** — przewiń do przodu o 15 sekund w trybie time-shift. Po osiągnięciu krawędzi na żywo odtwarzanie automatycznie przełącza się z powrotem do strumienia na żywo, a NVDA ogłasza „Powrót do transmisji na żywo” — nie musisz robić nic więcej, aby wrócić do normalnego słuchania.
- **`Ctrl+Win+Alt+J`** / **`Ctrl+Win+Alt+K`** — To samo przewijanie wstecz i do przodu, ale krokami co 1 sekundę zamiast 15, do dokładnych korekt. Zob. [Dokładne przewijanie (1 sekunda)](#dokładne-przewijanie-1-sekunda).
- **`Ctrl+Win+T`** — włącza lub wyłącza całą funkcję. Wyłączenie w trybie time-shift natychmiast wraca do live i zatrzymuje przechwytywanie w tle dla bieżącej stacji.

Przechwytywanie w tle działa przez cały czas, gdy jesteś w time-shifcie, więc krawędź na żywo przesuwa się do przodu, nawet gdy słuchasz czegoś sprzed kilku minut — dokładnie jak prawdziwy DVR.

### Włączenie i rozgrzewanie bufora

Bufor zaczyna się wypełniać, gdy tylko stacja zaczyna grać (po włączeniu funkcji) lub w momencie, gdy włączasz funkcję już podczas słuchania stacji. Dlatego cofanie jest możliwe dopiero po rzeczywistym przechwyceniu kilku sekund audio — jeśli naciśniesz `Ctrl+Win+J` natychmiast po przełączeniu stacji, NVDA poinformuje, że w buforze nie ma jeszcze wystarczająco dużo audio. Poczekaj kilka sekund i spróbuj ponownie.

Przełączenie na inną stację zawsze restartuje bufor dla nowej stacji; zbuforowane audio poprzedniej stacji jest odrzucane. Jeśli włączono zapisywanie bufora, dźwięk poprzedniej stacji nie jest odrzucany, lecz zachowywany — zob. [Zapisywanie bufora przy zmianie stacji lub zatrzymaniu](#zapisywanie-bufora-przy-zmianie-stacji-lub-zatrzymaniu).

### Obsługiwane strumienie

Time-shift działa z tą samą gamą strumieni, które freeAudio już obsługuje:

- Zwykłe strumienie HTTP/HTTPS (MP3, AAC, OGG itd.), w tym serwery w stylu Shoutcast/Icecast.
- **Strumienie HLS (`.m3u8`)** — freeAudio rozwiązuje główną playlistę stacji, śledzi playlistę mediów i pobiera segmenty w tle, aby bufor był stale wypełniony, tak samo jak w przypadku zwykłych strumieni.

W rzadkim przypadku, gdy playlista stacji nie może zostać w ogóle odczytana (np. uszkodzony lub niedostępny manifest `.m3u8`), NVDA poinformuje, że cofanie nie jest dostępne dla tej konkretnej stacji.

### Zapisywanie bufora przy zmianie stacji lub zatrzymaniu

Domyślnie bufor jest usuwany, gdy opuszczasz stację. Jeśli chcesz zachować jego zawartość, włącz opcję **Zapisuj bufor time-shift w folderze nagrań przy zmianie stacji lub zatrzymaniu** w menu NVDA → Preferencje → Ustawienia → freeAudio. Opcja jest **domyślnie wyłączona** i można z niej korzystać tylko wtedy, gdy sam bufor time-shift jest włączony (w przeciwnym razie pole wyboru jest wyszarzone).

Gdy jest włączona:

- Gdy przełączasz się na inną stację lub zatrzymujesz odtwarzanie skrótem `Ctrl+Win+S`, freeAudio zapisuje bufor opuszczanej stacji zamiast go usuwać. Przejście ze stacji na żywo do odcinka podcastu, audiobooka lub utworu z jukeboksa również liczy się jako przełączenie. Gdy plik trafi na miejsce, NVDA ogłasza „Bufor time-shift zapisany:” i nazwę pliku.
- Plik trafia do folderu nagrań (domyślnie `Documents\freeAudio Recordings\` lub folder ustawiony w Ustawieniach) i jest nazywany jak nagranie natychmiastowe: nazwa stacji oraz data i godzina zapisu. Jeśli plik o takiej nazwie już istnieje, dodawany jest numer, na przykład `(2)`.
- Ustawienie **Format zapisu nagrań** działa dokładnie tak jak przy nagraniach natychmiastowych: oryginalny strumień, wyodrębniony dźwięk lub MP3. Konwersja odbywa się w tle, więc zmiana stacji nigdy nie jest opóźniana.
- Zapisywany jest tylko dźwięk, który nadal znajduje się w buforze — co najwyżej tyle, ile wynosi **Czas trwania bufora time-shift**, bo starszy dźwięk został już odrzucony.
- Bufor zawierający mniej niż 10 sekund dźwięku nie jest zapisywany, aby szybkie przełączanie stacji nie zapełniało folderu nagrań maleńkimi plikami.

Bufor **nie** jest zapisywany, gdy odtwarzanie kończy się bez Twojego udziału — na przykład po trwałej utracie połączenia ze stacją — ani gdy NVDA jest zamykany lub uruchamiany ponownie. Wstrzymanie i wznowienie albo ponowne połączenie z tą samą stacją również niczego nie zapisują, ponieważ bufor działa wtedy dalej.

### Wymagania i ograniczenia

- **Wymaga backendu BASS**, którego freeAudio zawsze używa do odtwarzania (zobacz [Odtwarzanie](#odtwarzanie)).
- Długość bufora jest ustawiana w opcji **Czas trwania bufora time-shift** — zob. [Ustawienia](#ustawienia).
- Bufor jest przypisany do stacji: zmiana stacji, zatrzymanie odtwarzania lub restart NVDA czyści go i zaczyna od nowa. Wyjątkiem jest włączone zapisywanie bufora (zob. [Zapisywanie bufora przy zmianie stacji lub zatrzymaniu](#zapisywanie-bufora-przy-zmianie-stacji-lub-zatrzymaniu)): wtedy bufor jest zachowywany przy zmianie stacji lub zatrzymaniu, ale nie przy ponownym uruchomieniu NVDA.
- Odtwarzanie z time-shiftem używa własnego tymczasowego lokalnego pliku bufora. Domyślnie nie tworzy zapisanego nagrania — włącz zapisywanie bufora (zob. [Zapisywanie bufora przy zmianie stacji lub zatrzymaniu](#zapisywanie-bufora-przy-zmianie-stacji-lub-zatrzymaniu)), aby zachowywać go przy zmianie stacji lub zatrzymaniu, albo użyj Nagrywania natychmiastowego (`Ctrl+Win+E`), aby nagrywać w trakcie słuchania.

## Timer

Otwórz kartę Timer w przeglądarce stacji (`Alt+4`). Można dodać dwa typy timerów:

Podczas wybierania stacji dla timera alarmowego pole **Filtr** nad listą stacji pozwala zawężać listę ulubionych w czasie rzeczywistym.

**Alarm — uruchom radio:** automatycznie zaczyna odtwarzać wybraną stację z ulubionych o wskazanej godzinie. Wybierz stację i wpisz czas w formacie GG:MM.

**Uśpienie — zatrzymaj radio:** zatrzymuje odtwarzanie o wskazanej godzinie. Po uruchomieniu timera głośność jest stopniowo zmniejszana przez 60 sekund, zanim odtwarzanie zostanie zatrzymane. Nie trzeba wybierać stacji; wystarczy wpisać czas.

Dla obu typów, jeśli podana godzina już minęła, akcja zostanie zaplanowana na następny dzień. Jeśli o tej samej godzinie istnieje już timer (niezależnie od typu), dodanie nowego jest zablokowane; zostaniesz poinformowany o konflikcie i poproszony o usunięcie istniejącej pozycji. Oczekujące timery są widoczne na karcie; zaznacz jeden i naciśnij przycisk Usuń wybrany timer, aby go anulować.

**Timery cykliczne:** w polu **Powtarzanie** wybierz **Powtarzaj co tydzień** zamiast domyślnej opcji jednorazowej, aby timer uruchamiał się co tydzień, a nie jednorazowo. Lista **Aktywne dni** pozwala wtedy wybrać dni tygodnia, w które timer się powtarza; pozostawienie wszystkich dni niezaznaczonych powtarza go codziennie. Timer cykliczny uruchamia się zgodnie z harmonogramem, dopóki nie usuniesz go z listy oczekujących timerów — nie jest jednorazową pozycją, która znika po uruchomieniu.

## Podcasty

freeAudio zawiera pełnowartościowy odtwarzacz podcastów. Możesz subskrybować dowolny kanał podcastu RSS lub Atom, przeglądać odcinki, odtwarzać je, pobierać i wznawiać odtwarzanie od miejsca, w którym skończyłeś — wszystko w pełni dostępne.

### Dostęp do karty Podcasty

Otwórz przeglądarkę stacji skrótem `Ctrl+Win+R` i przełącz się na kartę **Podcasty** za pomocą `Ctrl+Tab` lub `Alt+6`. Karta składa się z trzech głównych obszarów:

1. **Wyszukiwanie i dodawanie** — górna część do odkrywania nowych podcastów, wraz z listą podglądu pokazującą odcinki aktualnie zaznaczonego wyniku wyszukiwania.
2. **Subskrypcje** — lista subskrybowanych kanałów.
3. **Odcinki** — lista odcinków zaznaczonego kanału, z kontrolkami odtwarzania. Lista **Zakładki** tuż pod nią pokazuje zakładki zaznaczonego odcinka — zob. [Zakładki](#zakładki).

### Dodawanie kanału podcastu

Kanał podcastu można dodać na dwa sposoby:

**Przez adres URL:**

- W polu **Szukaj** wklej pełny adres URL kanału RSS lub Atom (np. `https://example.com/feed.xml`).
- Naciśnij Enter.
- freeAudio pobiera kanał, sprawdza go i dodaje do Twoich subskrypcji. Jeśli kanał jest poprawny, usłyszysz potwierdzenie z tytułem kanału. Jeśli się nie powiedzie, komunikat o błędzie wyjaśni dlaczego.

**Przez wyszukiwanie:**

- W polu **Szukaj** wpisz słowo kluczowe (tytuł podcastu, temat lub nazwę prowadzącego) i naciśnij Enter.
- freeAudio przeszukuje katalog podcastów iTunes i wyświetla pasujące podcasty na liście **Wyniki wyszukiwania**.
- Zaznaczenie wyniku pobiera ten kanał w tle i wyświetla jego odcinki na liście **Odcinki w zaznaczonym wyniku** tuż poniżej, dzięki czemu możesz zobaczyć, co faktycznie zawiera audycja, zanim zdecydujesz się na subskrypcję — zobacz [Podgląd odcinków przed subskrypcją](#podgląd-odcinków-przed-subskrypcją) poniżej.
- Gdy będziesz zadowolony z tego, co widzisz, zaznacz wynik i naciśnij `Enter` albo otwórz jego menu kontekstowe (klawisz Menu kontekstowe / `Shift+F10` lub prawy przycisk myszy) i wybierz **Subskrybuj**, aby dodać go do subskrypcji. Kanał jest dodawany natychmiast i pojawia się na liście subskrypcji. Nie ma osobnego przycisku „Dodaj zaznaczone z wyszukiwania” — jedynym sposobem subskrypcji z wyników wyszukiwania jest `Enter` lub menu kontekstowe, co utrzymuje interfejs czytelny i dostępny.

> **Wskazówka:** Adres URL kanału możesz też wpisać bezpośrednio w polu wyszukiwania — jeśli wygląda na poprawny adres URL, dodatek spróbuje dodać go jako kanał bez wyszukiwania.

**Menu kontekstowe wyników wyszukiwania:** kliknij prawym przyciskiem myszy wynik wyszukiwania albo zaznacz go i naciśnij klawisz Menu kontekstowe / `Shift+F10`, aby otworzyć menu z jedną akcją **Subskrybuj**, identyczną z naciśnięciem `Enter` na wyniku.

### Podgląd odcinków przed subskrypcją

Zanim zdecydujesz się na subskrypcję, możesz odsłuchać odcinki podcastu bezpośrednio z wyników wyszukiwania. Za każdym razem, gdy zaznaczysz podcast na liście **Wyniki wyszukiwania**, freeAudio pobiera ten kanał i pokazuje jego odcinki — tytuł i datę publikacji — na liście **Odcinki w zaznaczonym wyniku** poniżej.

- Zaznacz odcinek na liście podglądu i naciśnij `Enter` albo otwórz jego menu kontekstowe (klawisz Menu kontekstowe / `Shift+F10` lub prawy przycisk myszy) i wybierz **Podgląd**, aby zacząć go odtwarzać w normalnym odtwarzaczu. Wszystkie zwykłe kontrolki odtwarzania (pauza, głośność, time-shift itd.) działają na nim dokładnie tak samo jak na każdej innej stacji lub odcinku.
- Gdy odtwarzany jest odcinek z listy podglądu, `←` / `→` przewijają, a `Shift+←` / `Shift+→` zmieniają wysokość dźwięku także tam, tak samo jak na liście subskrybowanych odcinków.
- Podczas podglądu odcinka to samo menu kontekstowe pokazuje **Zatrzymaj podgląd** zamiast **Podgląd** — wybierz tę pozycję albo naciśnij ponownie `Enter` na tym odcinku, aby zatrzymać.
- Podgląd nie subskrybuje niczego; służy wyłącznie do posłuchania przed decyzją. Sama lista podglądu jest tymczasowa — jest zastępowana, gdy tylko zaznaczysz inny wynik wyszukiwania, i nie jest nigdzie zapisywana tak jak Twoje faktyczne subskrypcje.

### Zarządzanie subskrypcjami

Po dodaniu kilku kanałów pojawiają się one na liście **Subskrypcje**. Każda pozycja pokazuje tytuł kanału i liczbę dostępnych odcinków.

- **Zaznacz kanał**, aby zobaczyć jego odcinki na liście poniżej. Tylko do odczytu pole tekstowe **Szczegóły kanału** pod listą subskrypcji pokazuje tytuł kanału, autora, opis, liczbę odcinków i adres URL.
- **Odśwież kanał** — zaznacz go i naciśnij przycisk **Odśwież kanał** (dostępny przez menu kontekstowe, zobacz niżej), aby pobrać najnowsze odcinki. Wszystkie kanały są też automatycznie odświeżane w tle po otwarciu karty Podcasty, więc zwykle widzisz najnowsze odcinki bez ręcznej interwencji.
- **Usuń kanał** — zaznacz go i naciśnij `Delete` albo użyj menu kontekstowego, aby usunąć go z subskrypcji. Przed usunięciem zostaniesz poproszony o potwierdzenie.

**Menu kontekstowe kanałów:** kliknij prawym przyciskiem myszy kanał albo zaznacz go i naciśnij klawisz Menu kontekstowe / `Shift+F10`, aby otworzyć menu z pozycjami:

- **Odśwież kanał** — pobierz nowe odcinki teraz.
- **Zapisz profil audio dla tego podcastu** / **Wyczyść profil audio** — zobacz [Profil audio podcastu](#profil-audio-podcastu).
- **Usuń kanał** — usuń subskrypcję.
- **Kopiuj adres URL kanału** — skopiuj adres URL kanału do schowka.

### Przeglądanie i odtwarzanie odcinków

Zaznacz kanał na liście subskrypcji; jego odcinki pojawią się na liście **Odcinki** poniżej. Każdy odcinek pokazuje:

- Numer odcinka (1 = najstarszy odcinek w kanale, numeracja rośnie do najnowszego).
- Datę publikacji (jeśli jest dostępna).
- Tytuł.
- Przedrostek **„Przesłuchany”**, jeśli odcinek został w pełni odtworzony.
- Przyrostek z czasem trwania: całkowity czas (jeśli nigdy nie odtwarzano) albo postęp upłynęło/łącznie (jeśli odtworzono częściowo).

**Odtwarzanie:**

- Zaznacz odcinek i naciśnij `Enter` lub `Space`, aby go odtworzyć. Jeśli odcinek był wcześniej częściowo odtwarzany, wznawia od miejsca, w którym skończyłeś.
- Wiersz *nie* aktualizuje się podczas odtwarzania odcinka — jest to celowe, aby NVDA nie odczytywał wielokrotnie wiersza, na którym się znajdujesz. Jego flaga „Przesłuchany” i czas trwania są odświeżane natychmiast po wstrzymaniu odcinka albo gdy się skończy, więc wyświetlane dane są zawsze dokładne dokładnie wtedy, gdy mają znaczenie; po prostu nie odliczają sekund podczas odtwarzania.
- Użyj `F3` / `F4` na karcie Podcasty, aby przejść do poprzedniego / następnego odcinka i natychmiast go odtworzyć. Możesz też użyć `←` / `→`, gdy fokus jest na liście odcinków, albo `Ctrl+←` / `Ctrl+→` w dowolnym miejscu karty Podcasty — oba sposoby działają identycznie.
- Użyj `Shift+F3` / `Shift+F4`, aby przechodzić między kanałami bez odtwarzania odcinków.
- Naciśnij `Space` podczas odtwarzania odcinka, aby wstrzymać lub wznowić odtwarzanie.

**Wznawianie odtwarzania:** freeAudio zapisuje Twoją pozycję w każdym odcinku podcastu automatycznie — natychmiast po wstrzymaniu lub zakończeniu odcinka oraz co 15 sekund w tle, gdy dalej słuchasz, więc awaria lub nieoczekiwany restart nie spowoduje utraty dużej części postępu. Jeśli zatrzymasz lub wstrzymasz odtwarzanie i wrócisz później, odcinek wznowi się od zapisanej pozycji. Jeśli odtworzysz odcinek do samego końca (w ostatnich 3 sekundach), zostanie oznaczony jako „Przesłuchany” i nie będzie wznawiany — następnym razem zacznie się od początku, a na liście pojawi się przedrostek „Przesłuchany”.

**Menu kontekstowe odcinków:** kliknij prawym przyciskiem myszy odcinek albo zaznacz go i naciśnij klawisz Menu kontekstowe / `Shift+F10`, aby otworzyć menu z pozycjami:

- **Odtwórz odcinek** — rozpocznij odtwarzanie.
- **Pobierz odcinek** — pobierz plik odcinka do folderu nagrań.
- **Zapisz profil audio dla tego podcastu** / **Wyczyść profil audio** — te same polecenia co w menu kontekstowym kanału, umieszczone tu dla wygody, aby nie trzeba było wracać do listy subskrypcji. Nadal zapisują jeden profil dla całego podcastu, a nie osobny dla tego odcinka — zobacz [Profil audio podcastu](#profil-audio-podcastu).
- **Kopiuj adres URL odcinka** — skopiuj bezpośredni adres URL audio do schowka.

### Pobieranie odcinków

Zaznacz odcinek i kliknij przycisk **Pobierz odcinek** (albo użyj menu kontekstowego). Odcinek zostanie pobrany do folderu nagrań (domyślnie `Documents\freeAudio Recordings\`). Nazwa pliku jest oparta na tytule odcinka i wykrytym rozszerzeniu pliku (`.mp3`, `.m4a`, `.ogg` itd.). NVDA ogłasza rozpoczęcie i zakończenie pobierania. Jeśli plik już istnieje, zostaniesz o tym poinformowany, a pobieranie zostanie pominięte.

### Filtrowanie odcinków

Nad listą odcinków znajduje się pole **Filtr**. Podczas pisania lista odcinków jest filtrowana w czasie rzeczywistym i pokazuje odcinki, których tytuł zawiera wpisany tekst lub których numer dokładnie mu odpowiada — więc wpisanie `47` przenosi od razu do odcinka 47, nawet jeśli „47” nie występuje nigdzie w jego tytule. NVDA ogłasza liczbę pasujących odcinków po każdej zmianie. Naciśnij strzałkę `w dół` w polu filtru, aby przenieść fokus bezpośrednio do przefiltrowanej listy.

### Szczegóły odtwarzania podcastów

Odcinki podcastów są odtwarzane przez **backend BASS** (ten sam silnik, który obsługuje strumienie radiowe i — w tej wersji — jedyny backend odtwarzania używany przez freeAudio). Ponieważ odcinki są pobierane progresywnie i można w nich przewijać, podczas odtwarzania podcastu możesz używać skrótów cofania/przewijania time-shift (`Ctrl+Win+J`/`Ctrl+Win+K`), aby przewijać w obrębie odcinka. Pozycja jest zapisywana automatycznie, więc możesz wznowić później.

**Przewijanie stopniowane:** w przeciwieństwie do stałego 15-sekundowego cofania w radiu na żywo, przewijanie w podcaście, audiobooku lub utworze z jukeboksa zależy od sposobu naciśnięcia klawisza, dzięki czemu możesz wykonać małą korektę albo skoczyć daleko bez wielokrotnych naciśnięć:

- **Przytrzymanie klawisza** (autopowtarzanie) przewija wstecz lub do przodu o **5 sekund** przy każdym powtórzeniu — tyle samo, ile ten skrót zawsze robił dla plików.
- **Jedno świadome naciśnięcie** przewija o **12 sekund**.
- **Dwa naciśnięcia** w krótkim odstępie przewijają o **1 minutę**.
- **Trzy lub więcej naciśnięć** przewija o **5 minut**; kolejne naciśnięcia w tej samej serii nie zwiększają już skoku.

Świadome naciśnięcie jest przez krótką chwilę wstrzymywane, zanim faktycznie przewinie, na wypadek gdyby miało nastąpić kolejne — dla całej serii naciśnięć wykonywane jest tylko jedno przewinięcie, o długości odpowiadającej ostatecznej liczbie naciśnięć, a nie sumie ich wartości. Po przewinięciu NVDA ogłasza uzyskaną pozycję upłynęło/pozostało w odcinku, a nie tylko „X sekund do przodu/wstecz”.

### Dokładne przewijanie (1 sekunda)

Do drobnych poprawek — na przykład aby ponownie odsłuchać słowo, które właśnie umknęło — freeAudio ma osobną parę poleceń, które zawsze przesuwają dokładnie o **1 sekundę**, niezależnie od sposobu naciskania:

- **`Ctrl+Win+Alt+J`** — 1 sekunda wstecz, z dowolnego miejsca w systemie Windows.
- **`Ctrl+Win+Alt+K`** — 1 sekunda do przodu, z dowolnego miejsca w systemie Windows.
- **`Alt+←`** / **`Alt+→`** — te same dwa polecenia wewnątrz Przeglądarki stacji, na dowolnej karcie.

W odcinku podcastu, części audiobooka lub utworze z jukeboksa działają dokładnie jak zwykłe polecenia przewijania, tylko z krokiem 1 sekundy: NVDA ogłasza uzyskaną pozycję (upłynęło/pozostało), a w audiobooku lub folderze jukeboksa granice części i utworów zachowują się tak, jak opisano dla `Ctrl+Win+J` / `Ctrl+Win+K` (przewinięcie do przodu poza koniec przechodzi do następnej części lub utworu; przewinięcie wstecz poza początek najpierw zatrzymuje się na 0:00, a dopiero drugie przewinięcie wstecz w ciągu 10 sekund wraca do poprzedniej części lub utworu).

W stacji radiowej na żywo przesuwają o 1 sekundę w buforze time-shift. Tak jak w przypadku `Ctrl+Win+J`, bufor musi być włączony w ustawieniach, a pierwsze przewinięcie wstecz przełącza z odtwarzania na żywo na odtwarzanie z przesunięciem czasowym. Przewinięcie do przodu, które kończy się w odległości około 2 sekund od krawędzi transmisji na żywo, wraca do transmisji na żywo i ogłasza „Powrót do transmisji na żywo”.

**Prędkość odtwarzania:** prędkość odtwarzania odcinków podcastów, audiobooków i utworów z jukeboksa można zmieniać skrótami `Ctrl+Win+Shift+K` (szybciej) i `Ctrl+Win+Shift+J` (wolniej). Prędkość zmienia się co 0,1x, w zakresie od 0,5x do 2,0x, z zachowaniem wysokości dźwięku.

**Transpozycja (zmiana wysokości dźwięku):** niezależnie od prędkości odtwarzania możesz podwyższać lub obniżać wysokość dźwięku odcinka podcastu, audiobooka lub utworu z jukeboksa skrótami `Shift+Win+K` / `Shift+Win+J` — zobacz [Transpozycja (zmiana wysokości dźwięku)](#transpozycja-zmiana-wysokości-dźwięku).

**Dźwięk wznowienia:** za każdym razem, gdy odcinek jest wznawiany od zapisanej pozycji, freeAudio na krótko odtwarza na osobnym kanale cichy dźwięk wkładanej kasety, podczas gdy przewija do zapisanego miejsca, zamiast pozwalać, aby własne audio odcinka było w międzyczasie słyszalnie odtwarzane od 0:00. Jest to niezależne od ustawienia **Sposób przełączania stacji** — to ustawienie dotyczy tylko przełączania między stacjami radiowymi na żywo, a nie wznawiania podcastów lub audiobooków.

### Przejście do wybranego czasu

Aby od razu przejść do znanej pozycji zamiast przewijać krok po kroku, naciśnij **`Ctrl+Win+G`**, gdy załadowany jest odcinek podcastu, część audiobooka lub utwór z jukeboksa. Otworzy się małe okno **Przejdź do czasu** z wpisaną i zaznaczoną bieżącą pozycją — wystarczy ją nadpisać.

- Wpisz czas jako godziny:minuty:sekundy, minuty:sekundy lub same sekundy — na przykład `1:02:03`, `23:45` lub `90`. Pierwsza liczba może być większa niż 59, więc `90:00` oznacza dziewięćdziesiąt minut, co przydaje się przy długich audiobookach.
- Jeśli długość pliku jest znana, jest pokazywana w oknie. Gdy wpisany czas jest niezrozumiały albo wypada na końcu pliku lub za nim, okno wyjaśnia powód i pozostaje otwarte z Twoim tekstem w polu, abyś mógł go poprawić.
- Naciśnij `Enter`, aby przejść, lub `Escape`, aby zamknąć okno bez przesuwania. NVDA ogłosi wtedy czas, który upłynął, i pozostały, tak jak po każdym innym przewinięciu.
- Przycisk **Przejdź na początek** (`Alt+P`) przechodzi od razu na początek bieżącego pliku, bez wpisywania czasu.
- Odtwarzanie trwa przy otwartym oknie. Przejście prowadzi dokładnie do wpisanego czasu, niezależnie od tego, jak daleko odtwarzanie zdążyło tymczasem dojść.
- W przeciwieństwie do klawiszy przewijania `Ctrl+Win+G` nigdy nie przechodzi do poprzedniej ani następnej części audiobooka czy utworu z jukeboksa — zawsze pozostaje w bieżącym pliku. Nowa pozycja jest zapamiętywana na potrzeby wznowienia, jak po każdym przewinięciu.
- W radiu na żywo lub gdy nic nie gra, NVDA informuje, że przejście do czasu jest dostępne tylko dla podcastów, audiobooków i plików jukeboksa.

### Profil audio podcastu

Kliknij prawym przyciskiem myszy podcast na liście Subskrypcje albo dowolny z jego odcinków i wybierz **Zapisz profil audio dla tego podcastu**, aby zapisać bieżącą głośność, efekty, wzmocnienia EQ i/lub prędkość odtwarzania jako profil przypisany do tego podcastu. Za każdym razem, gdy odtwarzany jest dowolny odcinek tego podcastu, zapisane ustawienia są stosowane automatycznie, zastępując ustawienia globalne. Ponieważ polecenie jest dostępne zarówno w menu kontekstowym kanału, jak i odcinka, możesz je wywołać bez wracania do listy subskrypcji — w obu przypadkach zapisuje ono jeden profil dla całego podcastu, a nie osobny dla każdego odcinka.

Okno z 15 opcjami pozwala wybrać dokładnie, co zapisać:

- **Tylko głośność**
- **Tylko efekty**
- **Głośność i efekty**
- **Głośność i prędkość odtwarzania**
- **Efekty i prędkość odtwarzania**
- **Tylko prędkość odtwarzania**
- **Głośność, efekty i prędkość odtwarzania**
- **Tylko transpozycja wysokości**
- **Głośność i transpozycja wysokości**
- **Efekty i transpozycja wysokości**
- **Prędkość odtwarzania i transpozycja wysokości**
- **Głośność, efekty i transpozycja wysokości**
- **Głośność, prędkość odtwarzania i transpozycja wysokości**
- **Efekty, prędkość odtwarzania i transpozycja wysokości**
- **Głośność, efekty, prędkość odtwarzania i transpozycja wysokości**

Do profilu zapisywane są tylko wybrane elementy; wszystko, co pominiesz, zachowuje to, co było już zapisane. Na przykład wybranie **Tylko prędkość odtwarzania** dla podcastu, który ma już zapisany profil głośności/efektów, zaktualizuje tylko prędkość i pozostawi resztę bez zmian.

**Wyczyść profil audio** usuwa zapisany profil podcastu z obu menu kontekstowych. Pozycja jest aktywna tylko wtedy, gdy podcast ma obecnie zapisany profil.

### Przechowywanie danych podcastów

Subskrypcje są zapisywane w pliku `freeAudio_podcasts.json` w folderze konfiguracji użytkownika NVDA. Pozycje odcinków są przechowywane osobno w `podcast_positions.json` w tej samej lokalizacji. Oba pliki są zwykłym JSON i można je archiwizować lub przenosić na inny komputer.

## Audiobooki (GETEM, LibriVox, Project Gutenberg i Internet Archive)

freeAudio zawiera odtwarzacz audiobooków, który wyszukuje, odtwarza i pobiera książki z czterech źródeł:

- **[GETEM](https://getem.boun.edu.tr/)** — biblioteka cyfrowa prowadzona przez Centrum Osób z Dysfunkcją Wzroku Uniwersytetu Boğaziçi. Strumieniowanie lub pobieranie dźwięku książki wymaga bezpłatnego członkostwa (przeglądanie go nie wymaga) — zobacz [Logowanie](#logowanie) poniżej.
- **[LibriVox](https://librivox.org/)** — wolontariacki projekt audiobooków z domeny publicznej. Nie jest potrzebne żadne konto ani logowanie; cały jego katalog, łącznie z samymi plikami audio, należy do domeny publicznej i jest otwarcie dostępny.
- **Project Gutenberg Open Audiobook Collection** — audiobooki z domeny publicznej czytane przez lektorów lub syntezator, hostowane na [archive.org](https://archive.org/), towarzysz biblioteki tekstów Projektu Gutenberg. Podobnie jak w LibriVox, nie jest potrzebne konto ani logowanie.
- **Internet Archive** — audiobooki przesłane do [archive.org](https://archive.org/) i oznaczone „audiobook” lub „podcast”, których nie obejmują jeszcze LibriVox ani Project Gutenberg. Dzięki temu pojawiają się audiobooki w innych językach, w tym po turecku. Konto ani logowanie nie jest potrzebne. To pliki przesłane przez pojedyncze osoby, więc kompletność części i szczegółów książki może się różnić między pozycjami.

Wyniki ze wszystkich czterech źródeł pojawiają się razem na jednej połączonej liście **Wyniki wyszukiwania** i jednej połączonej liście **Biblioteka** — nie ma osobnej karty ani listy rozwijanej do przełączania między nimi. Źródło każdej książki (GETEM, LibriVox, Project Gutenberg lub Internet Archive) jest pokazywane jako etykieta obok jej tytułu oraz w jej szczegółach, więc zawsze wiesz, na co paczterysz. Możesz wyszukiwać, podglądać, dodawać, odtwarzać i pobierać książki z dowolnego źródła dokładnie w ten sam sposób; odtwarzać dzieła wieloczęściowe z automatycznym wznawianiem między częściami; oraz pobierać książki do słuchania offline — wszystko w pełni dostępne.

Każde źródło można osobno wyłączyć w menu **NVDA → Preferencje → Ustawienia → freeAudio** za pomocą listy **Źródła audiobooków**, jeśli chcesz przeszukiwać tylko niektóre z nich. Wszystkie cztery są domyślnie włączone.

> **Uwaga:** Słuchanie książki z GETEM wymaga bezpłatnego członkostwa w GETEM. Przeglądanie katalogu GETEM nie wymaga konta, ale uzyskanie i odtwarzanie dźwięku książki z GETEM — tak — zobacz [Logowanie](#logowanie) poniżej. Książki z LibriVox, Project Gutenberg i Internet Archive nigdy nie wymagają konta.

### Dostęp do karty Audiobooki

Otwórz przeglądarkę stacji skrótem `Ctrl+Win+R` i przełącz się na kartę **Audiobooki** za pomocą `Ctrl+Tab` lub `Alt+7`. Karta ma trzy główne obszary:

1. **Szukaj** — pole tekstowe do przeszukiwania wszystkich włączonych katalogów naraz, z listą wyników, która pojawia się po uruchomieniu wyszukiwania.
2. **Biblioteka** — lista książek dodanych z dowolnego źródła, na której je odtwarzasz, pobierasz i nimi zarządzasz. Lista **Zakładki** tuż pod nią pokazuje zakładki zaznaczonej książki — zob. [Zakładki](#zakładki).
3. **Szczegóły** — pole tylko do odczytu pokazujące źródło, tytuł, autora, lektora, wydawcę, format, liczbę części, opis i adres URL katalogu zaznaczonej książki, na obu listach.

### Logowanie

GETEM wymaga bycia zarejestrowanym członkiem, aby strumieniować lub pobierać faktyczny dźwięk książki, chociaż sam katalog można swobodnie przeszukiwać. Wpisz swoją nazwę użytkownika i hasło GETEM jeden raz w menu **NVDA → Preferencje → Ustawienia → freeAudio**; są one przechowywane na dysku w postaci zaszyfrowanej (przez Windows Data Protection API, powiązane z Twoim kontem użytkownika systemu Windows) i automatycznie używane później. Jeśli spróbujesz odtworzyć lub pobrać książkę z GETEM przed wpisaniem danych logowania, freeAudio poinformuje, że najpierw trzeba je dodać w Ustawieniach.

LibriVox, Project Gutenberg i Internet Archive w ogóle nie wymagają logowania — ich wyniki i dźwięk można wyszukiwać, podglądać, odtwarzać i pobierać od razu, bez wpisywania żadnych danych logowania.

### Wyszukiwanie audiobooków

Wpisz wyszukiwane hasło w polu wyszukiwania i naciśnij `Enter`. freeAudio przeszukuje źródła włączone w Ustawieniach i łączy wyniki w jedną listę:

- **GETEM** jest przeszukiwany jednocześnie po tytule, autorze, lektorze, temacie i wydawcy, ponieważ formularz wyszukiwania GETEM pozwala tylko zawężać według wszystkich tych pól razem, a nie przeszukiwać pojedynczo dowolne z nich. Pokazywane są tylko dzieła faktycznie dostępne jako audio (narracja ludzka lub komputerowa, audiodeskrypcja, słuchowisko radiowe, książki mówione DAISY itd.); braille, duży druk i inne formaty bez dźwięku są automatycznie odfiltrowywane.
- **LibriVox** jest przeszukiwany po tytule lub autorze/lektorze w jego katalogu z domeny publicznej.
- **Project Gutenberg** jest przeszukiwany po tytule lub autorze w Open Audiobook Collection na archive.org.
- **Internet Archive** jest przeszukiwane według tytułu lub autora wśród pozycji audio oznaczonych „audiobook” lub „podcast” w archive.org. Tytuły z LibriVox i Project Gutenberg są pomijane w tych wynikach, więc żadna książka nie pojawia się dwa razy.

Wyszukiwania w LibriVox, Project Gutenberg i Internet Archive najpierw próbują dokładnie wpisanych słów. Dopiero gdy nic nie znajdą, przechodzą do bardziej tolerancyjnego dopasowania: tytuł taki jak „Moonstone, The” jest też próbowany jako „The Moonstone”, autor zapisany jako „Doyle, Arthur Conan” także jako „Arthur Conan Doyle”, tytuły i interpunkcja są pomijane, a na końcu każde słowo jest dopasowywane osobno w tytule i autorze.

Wklejenie adresu URL strony katalogowej/szczegółów książki bezpośrednio w polu wyszukiwania (strony katalogu GETEM albo strony „details” na archive.org dla tytułu z LibriVox, Project Gutenberg lub Internet Archive) rozpoznaje tę jedną książkę bezpośrednio, zamiast uruchamiać wyszukiwanie po słowach kluczowych. Jeśli strona archive.org nie jest audiobookiem, freeAudio o tym informuje.

NVDA ogłasza, ile audiobooków znaleziono łącznie.

Zaznaczenie wyniku pokazuje jego szczegóły — autora, lektora, wydawcę, format i liczbę części — w polu szczegółów poniżej.

**Podgląd:** zaznacz wynik i naciśnij `Space` albo otwórz jego menu kontekstowe (klawisz Menu kontekstowe / `Shift+F10` lub prawy przycisk myszy) i wybierz **Podgląd**, aby zacząć odtwarzanie od jego pierwszej części bez dodawania do biblioteki. Podczas podglądu książki to samo menu kontekstowe pokazuje w jego miejsce **Zatrzymaj podgląd** — wybierz tę pozycję albo naciśnij ponownie `Space`, aby zatrzymać. Podgląd książki nie zapisuje pozycji odsłuchu, ponieważ jest ona śledzona tylko dla książek znajdujących się już w bibliotece.

**Dodawanie do biblioteki:** zaznacz wynik i naciśnij `Enter` albo użyj jego menu kontekstowego i wybierz **Dodaj do biblioteki**, aby go dodać. freeAudio informuje, jeśli książka już tam jest.

### Twoja biblioteka

Dodane książki pojawiają się na liście **Biblioteka**, z tytułem, autorem i formatem. Zaznaczenie jednej pokazuje jej szczegóły poniżej.

- Naciśnij `Enter` lub `Space`, aby odtworzyć zaznaczoną książkę. Jeśli nic nie jest załadowane, `Space` ją uruchamia; jeśli coś już gra, `Space` zamiast tego wstrzymuje odtwarzanie, zgodnie z resztą odtwarzacza.
- Użyj `F3` / `F4` na karcie Audiobooki, aby przejść do poprzedniej / następnej **książki** w bibliotece i zacząć ją odtwarzać. `Ctrl+←` / `Ctrl+→` robią to samo, gdy fokus jest na liście biblioteki.
- Użyj `Shift+F3` / `Shift+F4`, aby zamiast tego przechodzić między **częściami** aktualnie odtwarzanej książki — odwrotnie niż na karcie Podcasty, gdzie F3/F4 przechodzą między odcinkami, a Shift+F3/F4 między kanałami. Dzieje się tak, ponieważ książka jest jedną pozycją biblioteki nawet wtedy, gdy ma kilka części, więc dokładniejsza nawigacja po „częściach” znajduje się tu na klawiszach z Shiftem.
- Przy zamkniętej przeglądarce stacji to samo robią `Ctrl+Win+F3` / `Ctrl+Win+F4` (poprzednia / następna książka) oraz `Ctrl+Win+Shift+F3` / `Ctrl+Win+Shift+F4` (poprzednia / następna część) — zobacz [Przeskakiwanie elementów przy zamkniętej przeglądarce stacji](#przeskakiwanie-elementów-przy-zamkniętej-przeglądarce-stacji).

**Menu kontekstowe pozycji biblioteki:** kliknij prawym przyciskiem myszy książkę albo zaznacz ją i naciśnij klawisz Menu kontekstowe / `Shift+F10`, aby otworzyć menu z pozycjami:

- **Odtwórz media** — rozpocznij odtwarzanie, tak samo jak `Enter`.
- **Pobierz książkę** — pobierz wszystkie części książki; zobacz [Pobieranie audiobooków](#pobieranie-audiobooków) poniżej.
- **Kopiuj adres URL** — skopiuj adres URL strony katalogowej książki do schowka (stronę katalogu GETEM dla książki z GETEM albo stronę szczegółów archive.org dla książki z LibriVox, Project Gutenberg lub Internet Archive).
- **Zapisz profil audio dla tej książki** / **Wyczyść profil audio** — zobacz [Profil audio audiobooka](#profil-audio-audiobooka) poniżej.
- **Usuń z biblioteki** — usuń książkę z biblioteki.

Możesz też zaznaczyć kilka książek naraz i usunąć je razem — zobacz [Zaznaczanie i usuwanie wielu elementów](#zaznaczanie-i-usuwanie-wielu-elementów) w sekcji Ulubione.

### Odtwarzanie i wznawianie

Dzieło wieloczęściowe jest w odtwarzaczu traktowane jako jedna pozycja, a nie osobny wiersz dla każdej części — tak samo jak odcinek podcastu jest jedną pozycją niezależnie od sposobu dostarczenia. freeAudio zapamiętuje, której części słuchałeś ostatnio, i wznawia od niej automatycznie przy następnym odtwarzaniu tej książki, nawet po restarcie NVDA.

Gdy jedna część się kończy, freeAudio automatycznie uruchamia następną część tej samej książki — nie musisz jej zaznaczać ręcznie. Dzieje się tak nawet wtedy, gdy okno Przeglądarki stacji jest w tym czasie zamknięte; „aktualnie odtwarzana” część pokazana na liście Biblioteka jest automatycznie synchronizowana przy następnym otwarciu okna.

Odtwarzanie jest strumieniowane przez niewielki lokalny przekaźnik, zamiast najpierw pobierać całą część, więc słuchanie zaczyna się, gdy tylko dotrą pierwsze bajty — tak samo natychmiastowy start, jak w podcastach. Wszystkie zwykłe kontrolki odtwarzacza (pauza, głośność, time-shift, prędkość odtwarzania, transpozycja, urządzenie wyjściowe itd.) działają na audiobooku dokładnie tak samo jak na stacji lub odcinku podcastu.

Podobnie jak w podcastach, wznowienie książki od zapisanej pozycji odtwarza krótki dźwięk wkładanej kasety, gdy freeAudio przewija do zapisanego miejsca — zobacz uwagę o **Dźwięku wznowienia** w [Szczegółach odtwarzania podcastów](#szczegóły-odtwarzania-podcastów).

### Profil audio audiobooka

Kliknij prawym przyciskiem myszy książkę na liście Biblioteka i wybierz **Zapisz profil audio dla tej książki**, aby zapisać bieżącą głośność, efekty, wzmocnienia EQ i/lub prędkość odtwarzania jako profil przypisany do tej książki. Za każdym razem, gdy książka (lub dowolna z jej części) jest odtwarzana, zapisane ustawienia są stosowane automatycznie, zastępując ustawienia globalne. Działa to dokładnie tak samo jak [Profil audio podcastu](#profil-audio-podcastu) powyżej, łącznie z tym samym zestawem opcji zapisu (głośność, efekty i/lub prędkość odtwarzania, w dowolnej kombinacji) i tym samym zachowaniem częściowej aktualizacji.

**Wyczyść profil audio** usuwa zapisany profil książki; pozycja jest aktywna tylko wtedy, gdy książka ma obecnie zapisany profil.

### Pobieranie audiobooków

Zaznacz książkę w bibliotece i wybierz **Pobierz książkę** z jej menu kontekstowego, aby zapisać każdą część w osobnym folderze (nazwanym od książki) wewnątrz folderu nagrań (domyślnie `Documents\freeAudio Recordings\`). Pliki są numerowane, aby części zawsze układały się w kolejności słuchania, niezależnie od tego, jak nazywa je sam GETEM. NVDA ogłasza, ile części zapisano po zakończeniu pobierania; jeśli któraś część się nie powiedzie, obok liczby zgłaszany jest ostatni błąd.

### Bezpośrednie skróty klawiszowe do audiobooków

Każda książka w Twojej bibliotece audiobooków — niezależnie od tego, czy pochodzi z GETEM, LibriVox, Project Gutenberg czy Internet Archive — jest zarejestrowana jako osobny skrypt w oknie Zdarzeń wejścia NVDA, w kategorii **freeAudio Audio Books**, dokładnie tak jak w [Bezpośrednie skróty klawiszowe do ulubionych stacji](#bezpośrednie-skróty-klawiszowe-do-ulubionych-stacji) i [Bezpośrednie skróty klawiszowe do pozycji Jukeboksa](#bezpośrednie-skróty-klawiszowe-do-pozycji-jukeboksa). Możesz przypisać dowolny skrót klawiszowy dowolnej książce i naciskać go z dowolnego miejsca — bez konieczności wcześniejszego otwierania okna przeglądarki. Domyślnie żaden skrót nie jest przypisany.

Aby przypisać skrót:

1. Otwórz menu NVDA → Preferencje → Zdarzenia wejścia.
2. Rozwiń kategorię **freeAudio Audio Books**.
3. Znajdź książkę po tytule (każda pozycja nazywa się „*tytuł* playback shortcut”), zaznacz ją i naciśnij **Dodaj**.
4. Naciśnij żądaną kombinację klawiszy i potwierdź.

Skrót natychmiast uruchamia książkę, wznawiając od ostatnio słuchanej części; pozycja w obrębie tej części jest przywracana tak samo, jak przy odtwarzaniu książki z listy biblioteki. Jeśli lista części książki nie została jeszcze pobrana, NVDA mówi „Ładowanie: *tytuł*”, a odtwarzanie rozpoczyna się, gdy tylko będzie gotowa (książka z GETEM wymaga zapisanych danych logowania — zobacz [Logowanie](#logowanie)). Gdy część się kończy, następna uruchamia się automatycznie — przy otwartej i zamkniętej przeglądarce stacji.

Gdy dodasz książkę do biblioteki lub ją usuniesz, kategoria **freeAudio Audio Books** jest aktualizowana od razu — okna Zdarzeń wejścia nie trzeba ponownie otwierać. Jeśli książka zostanie usunięta, jej wpis znika, a przypisany do niej skrót jest automatycznie czyszczony przez NVDA; gdyby nieaktualny skrót mimo to zadziałał, NVDA powie, że audiobooka nie ma już w bibliotece.

### Przechowywanie danych audiobooków

Każde źródło ma własny plik biblioteki, chociaż na karcie Audiobooki są wyświetlane razem. Twoja biblioteka GETEM (dodane książki i postęp słuchania) jest zapisywana w `freeAudio_getem_library.json`, biblioteka LibriVox jest zapisywana osobno w `freeAudio_librivox_library.json`, a biblioteka Project Gutenberg osobno w `freeAudio_gutenberg_library.json` i biblioteka Internet Archive osobno w `freeAudio_archive_audiobooks_library.json` — wszystkie cztery w folderze konfiguracji użytkownika NVDA. Zaszyfrowane dane logowania GETEM są przechowywane osobno w `freeAudio_getem_credentials.bin` w tej samej lokalizacji i mogą zostać odszyfrowane tylko przez to samo konto użytkownika systemu Windows, które je zapisało. LibriVox, Project Gutenberg i Internet Archive nie mają pliku z danymi logowania, ponieważ żaden z nich nie wymaga konta.

## Lokalny Jukebox

Karta **Jukebox** we freeAudio daje dwa sposoby odtwarzania plików audio, które już znajdują się na Twoim komputerze: wyszukiwanie plików według nazwy na każdym podłączonym dysku albo budowanie trwałej osobistej biblioteki plików i folderów. Wszystko, co odtwarzasz stąd, jest traktowane tak samo jak podcast lub audiobook — automatyczne wznawianie, stopniowane przewijanie wstecz/do przodu, prędkość odtwarzania, transpozycja wysokości dźwięku i profile audio dla poszczególnych elementów działają dokładnie tak samo.

### Dostęp do karty Jukebox

Otwórz przeglądarkę stacji skrótem `Ctrl+Win+R` i przełącz się na kartę **Jukebox** za pomocą `Ctrl+Tab` lub `Alt+8`, albo otwórz ją bezpośrednio z dowolnego miejsca globalnym skrótem `Ctrl+Win+U`. Karta składa się z trzech głównych obszarów:

1. **Szukaj na urządzeniach** — pole tekstowe, które przeszukuje każdy lokalnie podłączony, gotowy dysk w poszukiwaniu plików audio, których nazwa zawiera wpisany tekst. Naciśnij `Enter`, aby rozpocząć wyszukiwanie.
2. **Wyniki wyszukiwania** — lista pojawiająca się po uruchomieniu wyszukiwania, pokazująca pasujące pliki. Do tego czasu jest ukryta, aby karta pozostawała przejrzysta, gdy nie ma czego szukać.
3. **Jukebox i Utwory** — trwała lista dodanych elementów, a za nią lista utworów w zaznaczonej pozycji (dla pliku — tylko ten jeden plik; dla folderu — każdy plik audio znaleziony w jego wnętrzu). Za listą utworów następuje lista **Zakładki**, pokazująca zakładki zaznaczonego utworu — zob. [Zakładki](#zakładki).

Przyciski **Dodaj plik…**, **Dodaj folder…**, **Usuń**, **Eksportuj Jukebox…** i **Importuj Jukebox…** znajdują się u dołu karty.

### Wyszukiwanie plików na urządzeniach

Wpisz dowolną część nazwy pliku w polu **Szukaj na urządzeniach** i naciśnij `Enter`. freeAudio przeszukuje każdy lokalnie podłączony dysk — dyski stałe, dyski USB, karty pamięci — w poszukiwaniu plików audio (`.mp3`, `.wav`, `.ogg`, `.flac`, `.m4a`, `.m4b`, `.aac`, `.wma`, `.opus` i kilku innych), których nazwa zawiera szukany tekst. Wyszukiwanie działa w tle, więc NVDA pozostaje responsywny. Dyski sieciowe są domyślnie pomijane, ponieważ przeszukiwanie udziału sieciowego może zamienić jednosekundowe wyszukiwanie w trwające minuty albo zawiesić je, jeśli udział jest nieosiągalny. Aby je uwzględnić, włącz w ustawieniach opcję **Uwzględniaj dyski sieciowe podczas wyszukiwania w jukeboksie**.

Wyszukiwanie na dużym dysku może trochę potrwać. Mniej więcej co 10 sekund NVDA ogłasza, że wyszukiwanie nadal trwa, i podaje, ile plików sprawdzono do tej pory. Każdy wynik pokazuje nazwę pliku, a po niej folder, w którym się znajduje, na przykład `song.mp3 – D:\Music\Album`.

- **Space** na wyniku wyszukiwania uruchamia podgląd — rozpoczyna odtwarzanie w normalnym odtwarzaczu. Naciśnij **Space** ponownie na tym samym pliku, aby zatrzymać podgląd.
- **Enter** na wyniku wyszukiwania dodaje go do jukeboksa.
- Menu kontekstowe (klawisz Menu kontekstowe / `Shift+F10` lub prawy przycisk myszy) oferuje te same dwie akcje: **Podgląd** / **Zatrzymaj podgląd** i **Dodaj do Jukeboksa**.
- Rozpoczęcie nowego wyszukiwania anuluje każde wyszukiwanie, które jeszcze trwa, więc wolne przeszukiwanie dużego dysku nigdy nie opóźnia świeżego.

### Budowanie jukeboksa

Lista Jukebox to Twoja trwała osobista biblioteka. Można dodać dwa rodzaje elementów:

- **Dodaj plik…** — otwiera okno wyboru plików, w którym możesz dodać jeden lub więcej pojedynczych plików audio. Wszystkie wybrane pliki są dodawane naraz.
- **Dodaj folder…** — otwiera okno wyboru folderów, w którym możesz wybrać kilka folderów naraz. Każdy plik audio znaleziony wewnątrz każdego wybranego folderu, także w jego podfolderach, jest traktowany jako jeden z **utworów** tego folderu. Każdy folder jest dodawany jako osobna pojedyncza pozycja na liście Jukebox; pliki w nim zawarte są wyświetlane na liście Utwory po zaznaczeniu folderu. NVDA ogłasza, ile folderów dodano po zamknięciu okna wyboru.
- **Usuń** — usuwa aktualnie zaznaczoną pozycję z jukeboksa. Usunięcie pozycji folderu nie usuwa żadnych plików z dysku ani urządzenia; jedynie zapomina folder. Możesz też zaznaczyć kilka pozycji naraz i usunąć je razem — zobacz [Zaznaczanie i usuwanie wielu elementów](#zaznaczanie-i-usuwanie-wielu-elementów) w sekcji Ulubione.

Lista Jukebox jest zapisywana automatycznie, więc przetrwa restarty NVDA. Zawartość folderów jest skanowana na żądanie i buforowana, więc dodanie folderu jest natychmiastowe nawet dla bardzo dużych kolekcji — pełne skanowanie odbywa się przy pierwszym zaznaczeniu tego folderu. Jeśli dodasz pliki do folderu poza freeAudio, użyj pozycji **Przeskanuj folder ponownie** w menu kontekstowym folderu, aby je uwzględnić.

### Dodawanie elementów z Eksploratora Windows

Dwa dodatkowe polecenia, dostępne tylko wtedy, gdy w liście plików Eksploratora Windows (liście Szczegóły/Ikony — nie na pasku adresu, w drzewie folderów, we wstążce ani w polu wyszukiwania) zaznaczony jest plik lub folder, pozwalają całkowicie pominąć opisane wyżej okna Dodaj plik…/Dodaj folder…:

- **Odtwórz zaznaczony plik we freeAudio** — odtwarza wyróżniony plik audio bezpośrednio, bez konieczności wcześniejszego dodawania go do listy Jukebox. Działa tylko na plikach; użycie go na folderze informuje, że folder należy zamiast tego dodać do jukeboksa.
- **Dodaj zaznaczony element do jukeboksa freeAudio** — dodaje wyróżniony plik lub folder do listy Jukebox, dokładnie tak, jakbyś użył **Dodaj plik…** lub **Dodaj folder…** powyżej.

Żadne z tych poleceń nie ma domyślnego skrótu. Przypisz skrót w menu NVDA → Preferencje → Zdarzenia wejścia → freeAudio **podczas gdy fokus jest w oknie Eksploratora plików**.

### Odtwarzanie z jukeboksa

- **Enter** na pozycji Jukeboksa odtwarza ją bezpośrednio: dla pliku — sam plik; dla folderu — folder po kolei, zaczynając od utworu zaznaczonego na liście Utwory lub, jeśli żaden nie jest zaznaczony, od miejsca, w którym folder ostatnio przerwano (od pierwszego utworu, jeśli nigdy go nie odtwarzano). Gdy utwór się kończy, następny utwór w folderze uruchamia się automatycznie.
- **Space** na pozycji Jukeboksa wstrzymuje odtwarzanie, jeśli cokolwiek gra; w przeciwnym razie odtwarza zaznaczoną pozycję.
- **Enter** lub **Space** na liście Utwory odtwarza zaznaczony utwór. **Space** najpierw wstrzymuje, jeśli coś już gra. Tak uruchomiony utwór gra samodzielnie i po zakończeniu nie przechodzi do następnego; aby odtwarzać bez przerw, użyj `F3` / `F4` albo odtwórz samą pozycję folderu.
- **F3 / F4** na karcie Jukebox przechodzą między utworami w obrębie aktualnie zaznaczonej pozycji i odtwarzają je natychmiast. W pozycji folderu utwór jest odtwarzany jako część folderu, więc kolejne utwory nadal uruchamiają się automatycznie po jego zakończeniu.
- **Shift+F3 / Shift+F4** przechodzą między pozycjami na liście Jukebox (plikami i folderami), podobnie jak te klawisze przechodzą między kanałami na karcie Podcasty.
- **Ctrl+← / Ctrl+→**, gdy fokus jest na liście pozycji lub utworów, robią to samo co F3/F4 na liście utworów — poprzedni / następny utwór, w folderze z automatyczną kontynuacją.
- Przy zamkniętej przeglądarce stacji to samo robią `Ctrl+Win+F3` / `Ctrl+Win+F4` (poprzedni / następny utwór) oraz `Ctrl+Win+Shift+F3` / `Ctrl+Win+Shift+F4` (poprzedni / następny element) — zobacz [Przeskakiwanie elementów przy zamkniętej przeglądarce stacji](#przeskakiwanie-elementów-przy-zamkniętej-przeglądarce-stacji).

### Szczegóły odtwarzania z jukeboksa

Każdy utwór odtwarzany z Jukeboksa otrzymuje pełne traktowanie lokalnych mediów:

- **Wznawianie:** freeAudio zapamiętuje Twoją pozycję w każdym utworze, zapisuje ją przy pauzie i okresowo podczas odtwarzania, a następnie wznawia od tego miejsca przy ponownym odtwarzaniu — nawet po restarcie NVDA.
- **Automatyczny następny utwór:** gdy utwór odtwarzany jako część folderu się kończy, następny utwór w tym folderze uruchamia się sam — niezależnie od tego, czy przeglądarka stacji jest otwarta — i robi to także po przeskakiwaniu utworów za pomocą `F3` / `F4` lub `Ctrl+Win+F3` / `Ctrl+Win+F4`. Po zakończeniu ostatniego utworu zapisana pozycja folderu jest czyszczona i następnym razem folder zaczyna się od pierwszego utworu. Ręczne naciśnięcie „następny” na ostatnim utworze jej nie czyści.
- **Przewijanie stopniowane:** `Ctrl+Win+J` / `Ctrl+Win+K` przewijają w obrębie utworu z tym samym skalowaniem naciśnięć/przytrzymania co w podcastach i audiobookach — przytrzymanie: 5 sekund na powtórzenie, jedno naciśnięcie: 12 sekund, dwa naciśnięcia: 1 minuta, trzy lub więcej: 5 minut. `Ctrl+Win+Alt+J` / `Ctrl+Win+Alt+K` przewijają dokładnie o 1 sekundę — zob. [Dokładne przewijanie (1 sekunda)](#dokładne-przewijanie-1-sekunda).
- **Przejście do czasu:** `Ctrl+Win+G` prosi o czas (godziny:minuty:sekundy, minuty:sekundy lub sekundy) i przechodzi bezpośrednio do niego w bieżącym utworze — zob. [Przejście do wybranego czasu](#przejście-do-wybranego-czasu).
- **Prędkość odtwarzania:** `Ctrl+Win+Shift+J` / `Ctrl+Win+Shift+K` zmieniają prędkość co 0,1x od 0,5x do 2,0x, z zachowaniem wysokości dźwięku.
- **Transpozycja:** `Shift+Win+J` / `Shift+Win+K` zmieniają wysokość dźwięku bez zmiany prędkości — zobacz [Transpozycja (zmiana wysokości dźwięku)](#transpozycja-zmiana-wysokości-dźwięku).


> **Uwaga:** bufor time-shift (używany do cofania radia na żywo) celowo **nie** jest uruchamiany dla utworów z Jukeboksa — są to lokalne pliki, w których i tak można przewijać, więc przechwytywanie w tle nie miałoby sensu i tylko zajmowałoby miejsce na dysku. Cofanie i przewijanie do przodu nadal działają, ponieważ operują bezpośrednio na odtwarzanym pliku.

### Zmiana nazw pozycji Jukeboksa

Wybierz **Zmień nazwę…** z menu kontekstowego pozycji Jukeboksa (klawisz Menu kontekstowe / `Shift+F10`), aby nadać jej własną nazwę wyświetlaną. Własna nazwa zastępuje nazwę pliku lub folderu na liście Jukebox i jest zapisywana w wierszu `#EXTINF` podczas eksportu pozycji do M3U (zobacz [Eksportowanie i importowanie biblioteki Jukeboksa](#eksportowanie-i-importowanie-biblioteki-jukeboksa) poniżej). Pozostaw pole puste, aby usunąć własną nazwę i wrócić do oryginalnej nazwy pliku lub folderu.

### Porządkowanie Jukeboksa w grupy

Pozycje Jukeboksa mogą należeć do grupy, pokazywanej na liście jako przyrostek „— Grupa” po nazwie pozycji, dokładnie tak jak w [Porządkowaniu ulubionych w grupy](#porządkowanie-ulubionych-w-grupy):

- Zaznacz jedną lub więcej pozycji klawiszem `.` (zobacz [Zaznaczanie i usuwanie wielu elementów](#zaznaczanie-i-usuwanie-wielu-elementów) powyżej), a następnie wybierz **Przypisz do grupy…** z menu kontekstowego i wpisz nazwę grupy. Pozostaw pole puste, aby zamiast tego usunąć zaznaczone pozycje z ich grupy. Jeśli nic nie jest zaznaczone, polecenie dotyczy aktualnie wybranej pozycji.
- Pole Filtr nad listą Jukebox również dopasowuje nazwy grup, tak samo jak w Ulubionych.

### Zmiana kolejności w Jukeboksie

Po zaznaczeniu pozycji na liście Jukebox naciśnij `przecinek`, aby wejść w tryb przenoszenia — usłyszysz sygnał. Przejdź strzałkami do pozycji docelowej, a następnie naciśnij `przecinek` ponownie. Pozycja zostanie umieszczona w wybranym miejscu, a nowa kolejność zapisana natychmiast. Ponowne naciśnięcie przecinka w tej samej pozycji anuluje przenoszenie.

### Eksportowanie i importowanie biblioteki Jukeboksa

Karta Jukebox zawiera dwa przyciski do tworzenia kopii zapasowej i przywracania biblioteki, u dołu karty:

**Eksportuj Jukebox…** — zapisuje całą listę Jukebox do pliku. Okno dialogowe zapisu umożliwia wybór jednego z dwóch formatów:

- **JSON** (`.json`) — pełna kopia zapasowa zachowująca ścieżkę każdej pozycji, własną nazwę, grupę i zapisany profil audio. Zalecany do późniejszego przywrócenia biblioteki lub przeniesienia jej na inny komputer.
- **Lista odtwarzania M3U** (`.m3u`) — lżejszy format zgodny z większością odtwarzaczy multimedialnych, zawierający ścieżkę każdej pozycji wraz z jej własną nazwą (jeśli istnieje) w poprzedzającym wierszu `#EXTINF`. Grupy i profile audio nie są zawarte w M3U, więc przywracanie z M3U powoduje utratę tych szczegółów.

**Importuj Jukebox…** — ładuje pozycje z wcześniej wyeksportowanego pliku JSON lub M3U. Po wybraniu pliku pojawi się pytanie o sposób dodania pozycji:

- **Tak (Scal)** — dodaje importowane pozycje do istniejącej biblioteki bez usuwania bieżących pozycji. Pozycje, których ścieżka odpowiada już istniejącej w bibliotece, nie są dodawane dwukrotnie.
- **Nie (Zastąp)** — całkowicie usuwa bieżącą listę Jukebox i zastępuje ją zawartością importowanego pliku.
- **Anuluj** — powraca do przeglądarki bez wprowadzania żadnych zmian.

### Bezpośrednie skróty klawiszowe do pozycji Jukeboksa

Każda pozycja na liście Jukebox jest zarejestrowana jako osobny skrypt w oknie Zdarzeń wejścia NVDA, w kategorii **freeAudio Jukebox**, dokładnie tak jak w [Bezpośrednich skrótach klawiszowych do ulubionych stacji](#bezpośrednie-skróty-klawiszowe-do-ulubionych-stacji). Możesz przypisać dowolny skrót klawiszowy do dowolnej pozycji i nacisnąć go z dowolnego miejsca — bez konieczności otwierania okna przeglądarki.

Aby przypisać skrót:

1. Otwórz menu NVDA → Preferencje → Zdarzenia wejścia.
2. Rozwiń kategorię **freeAudio Jukebox**.
3. Znajdź pozycję po nazwie, zaznacz ją i naciśnij **Dodaj**.
4. Naciśnij żądaną kombinację klawiszy i potwierdź.

Skrót odtwarza pozycję natychmiast — dla pliku sam plik, dla folderu utwór, w którym folder ostatnio przerwano (pierwszy utwór, jeśli nigdy go nie odtwarzano); następnie kolejne utwory odtwarzają się automatycznie, nawet przy zamkniętej przeglądarce stacji. Jeśli pozycja zostanie później usunięta z Jukeboksa, jej wpis zniknie z kategorii, a przypisany skrót zostanie automatycznie wyczyszczony przez NVDA. Po dodaniu nowej pozycji pojawia się ona w kategorii od razu — okna Zdarzeń wejścia nie trzeba ponownie otwierać.

## Zakładki

Zakładki pozwalają oznaczyć miejsce w **części audiobooka**, **odcinku podcastu** lub **utworze z jukeboksa** i wrócić do niego później. Nie są dostępne dla stacji radiowych na żywo, które nie mają stałych pozycji, do których można wrócić.

### Dodawanie zakładki

- Naciśnij **`Ctrl+Win+F12`** z dowolnego miejsca w systemie Windows albo **`F12`**, gdy aktywna jest Przeglądarka stacji, aby dodać zakładkę w bieżącej pozycji odtwarzania.
- NVDA ogłasza nazwę i pozycję zakładki, na przykład „Dodano zakładkę: Zakładka 2, 12:30”.
- Jeśli nic nie gra albo gra stacja radiowa na żywo, freeAudio mówi o tym i zakładka nie jest dodawana.

Domyślną nazwą zakładki jest jej **numer porządkowy** wśród zakładek danego elementu, od najwcześniejszej: „Zakładka 1”, „Zakładka 2” i tak dalej. Ponieważ numer wynika z pozycji w elemencie, dodanie wcześniejszej zakładki zmienia numerację późniejszych, które mają jeszcze nazwę domyślną. Zakładki, którym zmieniono nazwę, zachowują własną nazwę.

### Lista zakładek

Każda z kart Podcasty, Audiobooki i Jukebox ma listę **Zakładki** tuż obok elementu, do którego należy:

- **Podcasty** — bezpośrednio pod listą Odcinki; pokazuje zakładki zaznaczonego odcinka.
- **Audiobooki** — bezpośrednio pod listą Biblioteka; pokazuje zakładki wszystkich części zaznaczonej książki. Gdy książka ma kilka części, każdy wiersz zaczyna się od tytułu części.
- **Jukebox** — bezpośrednio pod listą Utwory; pokazuje zakładki zaznaczonego utworu.

Każdy wiersz pokazuje nazwę i pozycję zakładki. Gdy zakładka ma notatkę tekstową lub głosową, dodawany jest znacznik **[tekst]** lub **[notatka głosowa]**, a gdy zaznaczysz ją klawiszem `.`, dodawane jest **(zaznaczony)**. Lista podąża za zaznaczeniem powyżej i odświeża się także wtedy, gdy dodasz zakładkę za pomocą `Ctrl+Win+F12` przy otwartym oknie.

Gdy fokus jest na liście zakładek, działają na niej także klawisze odtwarzania karty znajdującej się nad nią: `←` / `→` przewijają, `Shift+←` / `Shift+→` transponują, `Page Up` / `Page Down` zmieniają szybkość odtwarzania, `Ctrl+←` / `Ctrl+→` przełączają na poprzedni lub następny odcinek, książkę albo utwór, a `Alt+←` / `Alt+→` przewijają o 1 sekundę.

| Klawisz | Działanie |
|---|---|
| `.` | Zaznacza lub odznacza zakładkę z fokusem. Zob. [Zaznaczanie i usuwanie wielu elementów](#zaznaczanie-i-usuwanie-wielu-elementów). |
| `Enter` | Odtwarza od zakładki z fokusem. |
| `Space` | Wstrzymuje, jeśli coś gra; w przeciwnym razie odtwarza od zakładki z fokusem. |
| `Delete` | Usuwa wszystkie zaznaczone zakładki albo tę z fokusem, jeśli żadna nie jest zaznaczona. Najpierw pojawia się okno potwierdzenia. |
| klawisz Menu kontekstowe / `Shift+F10` | Otwiera menu kontekstowe zakładki. |

### Menu kontekstowe zakładki

- **Odtwarzaj od zakładki** — jeśli element jest już wczytany, odtwarzanie przeskakuje do zakładki; w przeciwnym razie element zaczyna grać od tej pozycji.
- **Zmień nazwę…** — nadaje zakładce własną nazwę. Pozostaw pole puste, aby wrócić do nazwy domyślnej.
- **Usuń zaznaczone** — usuwa zaznaczone zakładki albo tę z fokusem, jeśli żadna nie jest zaznaczona.
- **Dodaj lub edytuj tekst…** — otwiera wielowierszowe pole na notatkę tekstową. Pozostaw je puste, aby usunąć tekst.
- **Dodaj notatkę głosową…** — otwiera okno, które rozpoczyna nagrywanie z domyślnego mikrofonu, gdy tylko się pojawi. Naciśnij **Zatrzymaj i zapisz**, aby dołączyć nagranie do zakładki, albo **Anuluj**, aby je odrzucić. Dodanie nowej notatki głosowej zastępuje poprzednią.
- **Wyczyść notatki** — usuwa zarówno notatkę tekstową, jak i głosową zakładki z fokusem. Dostępne tylko wtedy, gdy zakładka ma notatkę.
- **Powtarzaj między zaznaczonymi zakładkami** — zob. poniżej. Dostępne, gdy zaznaczone są co najmniej dwie zakładki.
- **Zatrzymaj powtarzanie** — wyłącza tryb powtarzania. Dostępne, gdy powtarzanie jest aktywne.
- **Zapisz fragment między zaznaczonymi zakładkami** — zapisuje fragment między zaznaczonymi zakładkami jako plik audio — zob. [Zapisywanie fragmentu między zakładkami jako pliku audio](#zapisywanie-fragmentu-między-zakładkami-jako-pliku-audio). Dostępne, gdy zaznaczone są co najmniej dwie zakładki.

### Co się dzieje, gdy odtwarzanie dojdzie do zakładki

Podczas zwykłego odtwarzania, gdy pozycja dojdzie do zakładki, freeAudio odtwarza **dwa szybkie sygnały dźwiękowe**. Jeśli zakładka nie ma notatki, odtwarzanie po prostu trwa dalej.

Jeśli zakładka ma notatkę tekstową i/lub głosową, odtwarzanie zostaje **wstrzymane**, tekst jest czytany przez bieżący syntezator NVDA, odtwarzana jest notatka głosowa, a następnie odtwarzanie **wznawia się od miejsca, w którym przerwano**. Jeśli w trakcie notatki zatrzymasz odtwarzanie albo uruchomisz coś innego, odtwarzanie nie jest wznawiane.

Zakładki są wykrywane podczas zwykłego odtwarzania. Przewinięcie lub przeskoczenie przez zakładkę jej nie uruchamia.

### Powtarzanie fragmentu między zakładkami

Zaznacz klawiszem `.` dwie lub więcej zakładek **tego samego elementu**, a następnie wybierz **Powtarzaj między zaznaczonymi zakładkami**. Odtwarzanie przeskakuje do najwcześniejszej zaznaczonej zakładki i zapętla się między najwcześniejszą a najpóźniejszą zaznaczoną zakładką, a NVDA ogłasza obie pozycje. Przydaje się to do powtórzenia trudnego fragmentu, frazy w nauce języka lub utworu, który ćwiczysz. Wybierz **Zatrzymaj powtarzanie**, aby wrócić do zwykłego odtwarzania. Powtarzanie nie jest zapisywane między sesjami, a jeśli zacznie grać inny element, zakres powtarzania jest ignorowany i po około 20 sekundach porzucany.

### Zapisywanie fragmentu między zakładkami jako pliku audio

Zaznacz klawiszem `.` dwie lub więcej zakładek **tego samego elementu**, a następnie wybierz z menu kontekstowego zakładek **Zapisz fragment między zaznaczonymi zakładkami**. Polecenie wycina dokładnie ten fragment, który tryb powtarzania zapętlałby — od najwcześniejszej do najpóźniejszej zaznaczonej zakładki — i zapisuje go jako plik audio. Nie ma dla niego skrótu klawiszowego; jest dostępne tylko z menu kontekstowego. Element nie musi być odtwarzany.

- **Gdzie jest zapisywany:** w folderze nagrań (ustawionym w ustawieniach freeAudio, domyślnie `Documents\freeAudio Recordings`), w nowym podfolderze nazwanym tak jak medium: tytuł odcinka dla podcastu, tytuł książki dla audiobooka, nazwa pliku dla utworu z jukeboksa. Znaki niedozwolone przez Windows w nazwach są zastępowane, a folder jest tworzony, jeśli nie istnieje.
- **Nazwa pliku:** nazwy pierwszej i ostatniej zaznaczonej zakładki, a po nich obie pozycje, na przykład `Zakładka 1 - Zakładka 2 (1.23-4.56).mp3`. Pozycje zapisywane są z kropkami zamiast dwukropków, ponieważ Windows nie zezwala na dwukropki w nazwach plików. W przypadku książki z wieloma częściami na początku dodawany jest tytuł części. Istniejący plik nigdy nie jest nadpisywany; zamiast tego dodawany jest numer, np. `(2)`.
- **Format:** fragment zachowuje oryginalny format elementu (MP3 pozostaje MP3, M4A pozostaje M4A) i jest wycinany bez ponownego kodowania, więc nie ma utraty jakości. Z tego powodu punkty cięcia przypadają na najbliższą ramkę audio, która może odbiegać od dokładnych pozycji zakładek o ułamek sekundy.
- **Skąd pochodzi dźwięk:** utwór z jukeboksa jest wycinany z jego pliku. Odcinek podcastu lub część audiobooka, które zostały już pobrane, są wycinane z pobranego pliku; w przeciwnym razie dźwięk jest odczytywany z adresu internetowego. Części z GETEM wymagają sesji logowania, więc są najpierw pobierane do pliku tymczasowego, który potem jest usuwany. Jeśli odczyt z adresu internetowego się nie powiedzie, freeAudio przechodzi do pobrania całego elementu.
- **Komunikaty:** NVDA mówi „Zapisywanie fragmentu…” na początku i „Zapisano fragment: *nazwa pliku*” po zakończeniu. Zapisywanie odbywa się w tle, więc można dalej słuchać lub pracować; długie elementy odczytywane z internetu mogą chwilę potrwać. Jeśli ten sam fragment jest już zapisywany, polecenie informuje o tym zamiast uruchamiać drugą kopię.
- **Wymagania:** do zapisywania fragmentów używany jest program ffmpeg, dołączony do freeAudio. Jeśli nie można go znaleźć, NVDA o tym informuje; ustawienie **Ścieżka do ffmpeg.exe** może wskazać freeAudio inną kopię. Jeśli zaznaczone zakładki dzieli mniej niż pół sekundy, nic nie jest zapisywane.

### Przechowywanie danych zakładek

Zakładki są przechowywane w pliku `freeAudio_bookmarks.json` w folderze konfiguracji użytkownika NVDA, a notatki głosowe jako pliki `.wav` w folderze `freeAudio_bookmark_audio` obok niego. Obie rzeczy można zarchiwizować lub przenieść na inny komputer. Usunięcie zakładki usuwa także plik jej notatki głosowej. Wszystkie zakładki i notatki głosowe można usunąć naraz pozycją **Zakładki** w oknie czyszczenia — zob. [Czyszczenie: resetowanie ustawień i usuwanie zapisanych danych](#czyszczenie-resetowanie-ustawień-i-usuwanie-zapisanych-danych).

Każda zakładka należy do własnego klucza wznawiania elementu — adresu URL odcinka, stałego adresu katalogowego części audiobooka albo ścieżki pliku utworu z jukeboksa. Plik jukeboksa przeniesiony lub przemianowany poza freeAudio jest więc traktowany jako inny element i nie pokazuje dawnych zakładek.

## Transpozycja (zmiana wysokości dźwięku)

Transpozycja podwyższa lub obniża **wysokość** odtwarzanego dźwięku bez zmiany jego **prędkości** — jest przeciwieństwem „efektu wiewiórki”, który dostałbyś, po prostu przyspieszając utwór. Przydaje się do dopasowania do naturalnego zakresu danego lektora, transponowania muzyki do wygodniejszej tonacji albo po prostu do takiego dostosowania nagrania, aby lepiej brzmiało dla Twoich uszu.

Transpozycja jest dostępna dla **podcastów**, **audiobooków** i **utworów z jukeboksa** — tych samych „lokalnych, przewijalnych mediów z obsługą tempa”, do których stosują się skróty prędkości odtwarzania. Nie jest dostępna dla stacji radiowych na żywo, które nie mają ustalonej wysokości dźwięku do zmiany.

- **`Shift+Win+K`** — podwyższa wysokość o jeden krok.
- **`Shift+Win+J`** — obniża wysokość o jeden krok.

Każdy krok to **jedna ósma całego tonu**, czyli **0,25 półtonu** (cały ton to 2 półtony, więc 8 kroków to cały ton, a 48 kroków to oktawa). Zakres wynosi **od −12,00 do +12,00 półtonów**, czyli jedną pełną oktawę w górę lub w dół. NVDA ogłasza nową wartość po każdym kroku, na przykład „**+1,25 półtonu**”; powrót do 0,0 ogłasza „**Normalna wysokość**”.

Transpozycja jest zapamiętywana między utworami, tak samo jak prędkość odtwarzania: ustawienie jej raz podczas odtwarzania utworu sprawia, że następny utwór obsługujący zmianę tempa zaczyna z tym samym przesunięciem, chyba że jego własny zapisany profil audio to zmienia. Odtworzenie utworu bez zapisanej wartości transpozycji resetuje przesunięcie do 0,0 (Normalna wysokość), tak jak ta sama zasada obowiązuje już dla prędkości.

## Polubione utwory

Gdy włączona jest opcja **Zapisuj polubione utwory do pliku tekstowego**, informacje o utworze skopiowane do schowka trzykrotnym naciśnięciem `Ctrl+Win+I` są także dopisywane w kolejnych wierszach do `Documents\freeAudio Recordings\likedSongs.txt`.

Na stacjach nadających metadane ICY tytuł utworu i wykonawca są zapisywane bezpośrednio. Na stacjach bez metadanych ICY do tego samego pliku zapisywany jest wynik rozpoznawania przez Shazam — oba źródła używają jednej listy. Plik jest tworzony automatycznie, jeśli nie istnieje; każdy wpis jest dopisywany na końcu pliku, a poprzednie wpisy nigdy nie są usuwane.

## Karta Polubione utwory

Karta **Polubione utwory** w przeglądarce stacji wyświetla wszystkie ścieżki zapisane w `likedSongs.txt`. Lista jest automatycznie przeładowywana z pliku za każdym razem, gdy karta jest otwierana. Kliknij prawym przyciskiem myszy utwór albo zaznacz go i naciśnij klawisz Menu kontekstowe / `Shift+F10`, aby otworzyć menu kontekstowe z tymi samymi akcjami, które opisano poniżej.

Pole **Filtr** nad listą pozwala zawężać wyświetlane utwory w czasie rzeczywistym. Wpisz dowolną część tytułu piosenki lub nazwy wykonawcy, a lista zaktualizuje się natychmiast po każdym naciśnięciu klawisza. NVDA ogłasza liczbę pasujących wyników po każdej zmianie. Naciśnij strzałkę `w dół` w polu filtru, aby przenieść fokus bezpośrednio do listy.

Zaznaczenie utworu na liście włącza następujące akcje:

- **Odtwórz na Spotify:** próbuje bezpośrednio otworzyć aplikację komputerową Spotify. Jeśli aplikacja nie jest zainstalowana, otwiera witrynę Spotify i automatycznie odtwarza pierwszy wynik.
- **Odtwórz na YouTube (`Alt+O`):** wyszukuje wybrany utwór na YouTube i otwiera wyniki w domyślnej przeglądarce.
- **Pokaż tekst:** pobiera i wyświetla tekst wybranego utworu. Teksty są pobierane z [lrclib.net](https://lrclib.net) (bezpłatnie, bez konta). Krótki komunikat „Pobieranie tekstu…” jest ogłaszany, gdy wyszukiwanie odbywa się w tle. Jeśli tekst zostanie znaleziony, otworzy się w oknie dialogowym tylko do odczytu, gdzie możesz go przeczytać za pomocą NVDA i skopiować do schowka. Jeśli tekst nie zostanie znaleziony, NVDA to ogłosi. Przycisk jest tymczasowo wyłączony podczas trwającego pobierania, aby zapobiec powielaniu żądań.
- **Usuń (`Alt+M`):** usuwa wybrany utwór z `likedSongs.txt` i aktualizuje listę. Klawisz `Delete` również aktywuje ten przycisk, gdy lista ma fokus. Możesz też zaznaczyć kilka utworów naraz i usunąć je razem — zobacz [Zaznaczanie i usuwanie wielu elementów](#zaznaczanie-i-usuwanie-wielu-elementów) w sekcji Ulubione.
- **Odśwież (`Alt+E`):** przeładowuje listę z pliku.

Przyciski Spotify, YouTube, Pokaż tekst i Usuń są aktywne tylko wtedy, gdy na liście wybrany jest prawdziwy utwór.

### Serwis tekstów piosenek

freeAudio używa [lrclib.net](https://lrclib.net) do pobierania tekstów piosenek — bezpłatnej, otwartej bazy danych niewymagającej klucza API ani konta. Proces wyszukiwania analizuje ciąg ścieżki zapisany w `likedSongs.txt` i próbuje coraz luźniejszych zapytań, aż do znalezienia tekstu:

1. Dokładne dopasowanie przy użyciu pełnej nazwy wykonawcy i oczyszczonego tytułu (szumowe przyrostki takie jak „Remastered”, „Live” lub tagi roku są usuwane przed wyszukiwaniem).
2. Dokładne dopasowanie przy użyciu pełnej nazwy wykonawcy i oryginalnego tytułu (jeśli czyszczenie go zmieniło).
3. Dokładne dopasowanie przy użyciu tylko pierwszej nazwy wykonawcy i oczyszczonego tytułu (dla ciągów z wieloma wykonawcami, np. „Wykonawca A & Wykonawca B”).
4. Wyszukiwanie rozmyte przy użyciu pierwszej nazwy wykonawcy i oczyszczonego tytułu.
5. Wyszukiwanie rozmyte przy użyciu surowego ciągu ścieżki jako ostatnia deska ratunku.

Gdy dostępne są zwykłe teksty, są wyświetlane tak jak są. Gdy dostępne są tylko zsynchronizowane czasowo teksty LRC, znaczniki czasu są usuwane i wyświetlany jest zwykły tekst. Utwory instrumentalne są zgłaszane jako nieznalezione.

## Ustawienia

Poniższe opcje można skonfigurować w menu NVDA → Preferencje → Ustawienia → freeAudio:

| Opcja | Opis |
|---|---|
| Głos ogłaszania zmian utworów | Wybierz, czy automatycznie ogłaszane zmiany utworów są odczytywane przez syntezator NVDA, czy przez wybrany głos SAPI5. |
| Głos SAPI5 | Gdy **Głos ogłaszania zmian utworów** jest ustawiony na SAPI5, wybiera, który zainstalowany głos SAPI5 jest używany do ogłaszania zmian utworów. Lista jest wypełniana w tle na podstawie głosów zainstalowanych w systemie. |
| Urządzenie wyjściowe audio | Ustawia urządzenie wyjściowe audio dla odtwarzania radia. Lista zawiera wszystkie urządzenia zgodne z BASS w systemie oraz opcję „Domyślne systemowe”. Zmiany są stosowane natychmiast po zapisaniu; jeśli wybrane urządzenie zostanie odłączone, dodatek automatycznie wróci do domyślnego urządzenia systemowego i ogłosi zmianę. |
| Tryb odświeżania urządzeń audio | Kontroluje sposób odświeżania numerów urządzeń wyjściowych BASS. Tryb **Niezawodny** (domyślny) sprawdza urządzenia na żywo i dokładniej śledzi zmiany Bluetooth/USB, ale może lekko spowolnić zmianę urządzenia. Tryb **Szybki** używa bieżącej listy urządzeń BASS i działa szybciej, ale numery urządzeń mogą pozostać nieaktualne do restartu BASS albo NVDA. |
| Głośność | Ustawia początkową głośność dodatku (0–100). Podczas odtwarzania `Ctrl+Win+↑` może zwiększyć głośność do 200, ale zapisana tu głośność początkowa jest ograniczona do 100. |
| Efekty audio | Ustawia, które efekty (Chorus, Kompresor, Przesterowanie, Echo, Flanger, Gargle, Pogłos, Dziwny i trzy wzmocnienia EQ) są aktywne przy starcie NVDA albo rozpoczęciu odtwarzania stacji. Można zaznaczyć wiele efektów naraz, tak jak na liście Efekty w Przeglądarce stacji. |
| Wzmocnienie EQ (bas / soprany / wokal) | Ustawia poziom wzmocnienia w dB dla każdego pasma EQ (−15 do +15). Wartości obowiązują, gdy odpowiedni efekt EQ jest aktywny, i są zapisywane globalnie. Nadpisania dla pojedynczej stacji można zapisać przyciskiem **Zapisz profil audio** na karcie Ulubione. |
| Sposób przełączania stacji | Kontroluje zachowanie podczas przełączania między **stacjami radiowymi na żywo**. **Natychmiastowe przełączenie** (domyślne) od razu zatrzymuje poprzednią stację przed uruchomieniem nowej. **Krótkie płynne przejście (1 sekunda)** i **Normalne płynne przejście (2 sekundy)** uruchamiają nową stację bez przerwy, a potem stopniowo wyciszają poprzednią w tle, gdy nowy strumień zostanie potwierdzony jako aktywny. **Dźwiękowy efekt strojenia stacji** natychmiast zatrzymuje poprzednią stację i odtwarza dźwięk strojenia radia przed uruchomieniem nowej. Przy ustawieniu Natychmiastowe przełączenie nie ma wpływu na wydajność. Nie dotyczy podcastów, audiobooków ani utworów z jukeboksa — ich wznawianie zawsze odtwarza własny krótki dźwięk kasety, niezależnie od tego ustawienia; zobacz [Szczegóły odtwarzania podcastów](#szczegóły-odtwarzania-podcastów). |
| Wznów ostatnią stację przy starcie NVDA | Gdy włączone, ostatnio odtwarzana stacja jest automatycznie uruchamiana przy każdym starcie NVDA. |
| Automatycznie ogłaszaj zmiany utworów (metadane ICY) | Gdy włączone, NVDA automatycznie odczytuje nową nazwę utworu za każdym razem, gdy zmieni się na stacji nadającej metadane ICY. Pierwszy utwór jest ogłaszany również natychmiast po przełączeniu na nową stację. Domyślnie wyłączone. |
| Wycisz powiadomienia | Gdy włączone, NVDA nie ogłasza zmian stacji, zmian stanu odtwarzania (odtwórz, pauza, stop) ani zdarzeń nagrywania (rozpoczęte, zatrzymane, zakończone). Komunikaty błędów, informacje o ulubionych, wyniki rozpoznawania muzyki i powiadomienia aktualizacji nie są wyciszane. Można też przełączać w locie przez nieprzypisane zdarzenie wejścia. Domyślnie wyłączone. |
| Pokazuj komunikaty freeAudio na monitorze brajlowskim | Gdy włączone, freeAudio wysyła swoje powiadomienia także bezpośrednio na linijkę brajlowską. Przydaje się to przy tytułach utworów, zmianach stacji, stanie odtwarzania i zmianach głośności. Domyślnie wyłączone. |
| Włącz bufor time-shift (cofanie radia na żywo) | Włącza lub wyłącza sterowanie cofaniem (`Ctrl+Win+J`/`Ctrl+Win+K`) i powiększa przechwytywanie w tle z ok. 45 sekund do wartości **Czas trwania bufora time-shift**. Niewielkie przechwytywanie w tle aktualnie odtwarzanej stacji działa zawsze, nawet gdy ta opcja jest wyłączona — zob. uwagę w sekcji **Time-shift (cofanie radia na żywo)** powyżej. Można też przełączać ją natychmiast za pomocą `Ctrl+Win+T`. Domyślnie wyłączone — pełne szczegóły w sekcji **Time-shift (cofanie radia na żywo)** powyżej. Nie ma wpływu na podcasty ani audiobooki. |
| Czas trwania bufora time-shift | Ustawia maksymalną długość bufora cofania. Dostępne opcje sięgają od 10 minut do 5 godzin. Dłuższe bufory zajmują więcej tymczasowego miejsca na dysku. |
| Zapisuj bufor time-shift w folderze nagrań przy zmianie stacji lub zatrzymaniu | Gdy bufor time-shift jest włączony, zapisuje bufor opuszczanej stacji w folderze nagrań zamiast go usuwać; plik jest nazywany jak nagranie natychmiastowe i obowiązuje **Format zapisu nagrań**. Działa przy zmianie stacji i zatrzymaniu skrótem `Ctrl+Win+S` oraz jest dostępne tylko przy włączonym buforze time-shift. Bufory krótsze niż 10 sekund nie są zapisywane. Domyślnie wyłączone — zob. [Zapisywanie bufora przy zmianie stacji lub zatrzymaniu](#zapisywanie-bufora-przy-zmianie-stacji-lub-zatrzymaniu). |
| Zapisuj polubione utwory do pliku tekstowego | Gdy włączone, informacje o utworze skopiowane do schowka trzykrotnym naciśnięciem `Ctrl+Win+I` są też dopisywane do `Documents\freeAudio Recordings\likedSongs.txt`. Jeśli metadane ICY nie są dostępne, do tego samego pliku zapisany zostaje wynik rozpoznawania przez Shazam. Domyślnie wyłączone. |
| Gdy Ctrl+Win+P zostanie naciśnięty bez aktywnego odtwarzania | Określa, co stanie się po naciśnięciu skrótu, gdy nic nie gra: uruchomienie ostatniej stacji albo otwarcie listy ulubionych. |
| Gdy Ctrl+Win+P zostanie naciśnięty dwa razy | Wybiera akcję po dwukrotnym szybkim naciśnięciu skrótu: nic nie rób, otwórz listę ulubionych, otwórz kartę nagrywania albo otwórz kartę timera. Gdy wybrane jest „nic nie rób”, pierwsze naciśnięcie reaguje natychmiast, bez opóźnienia. |
| Gdy Ctrl+Win+P zostanie naciśnięty trzy razy | Wybiera akcję po trzykrotnym szybkim naciśnięciu skrótu: nic nie rób, otwórz listę ulubionych, otwórz wyszukiwanie stacji, otwórz kartę nagrywania albo otwórz kartę timera. |
| Automatycznie sprawdzaj aktualizacje przy uruchomieniu | Gdy włączone, przy każdym starcie NVDA działa w tle sprawdzanie aktualizacji; jeśli zostanie znaleziona nowa wersja, pojawi się powiadomienie. Gdy wyłączone, automatyczne sprawdzanie jest zatrzymane, ale ręczne nadal działa. |
| Sprawdź aktualizacje teraz | Przycisk, który natychmiast sprawdza, czy jest nowa wersja, nawet gdy automatyczne sprawdzanie jest wyłączone. Podczas sprawdzania przycisk ma etykietę „Sprawdzanie...”. |
| Ścieżka do ffmpeg.exe | Ścieżka do `ffmpeg.exe` używanego do rozpoznawania muzyki oraz do zapisywania fragmentów audio między zakładkami. Jeśli pozostanie pusta, automatycznie użyty zostanie `ffmpeg.exe` z folderu dodatku. |
| Folder nagrań | Ustawia folder, w którym zapisywane są nagrania. Jeśli pozostanie pusty, używana jest domyślna lokalizacja `Documents\freeAudio Recordings\`. Przycisk Przeglądaj pozwala wybrać folder interaktywnie. Zmiany działają natychmiast po zapisaniu. |
| Moduły | Lista z polami wyboru opcjonalnych części freeAudio: **Podcasty**, **Audiobooki** i **Jukebox**. Wszystkie trzy są domyślnie włączone. Odznaczenie jednej usuwa jej kartę z Przeglądarki stacji, a jej polecenia z okna Gesty wejściowe NVDA, bez usuwania czegokolwiek, co tam zapisano (subskrypcje, biblioteka, lista Jukeboksa); ponowne zaznaczenie przywraca wszystko. Zmiany zaczynają obowiązywać przy następnym otwarciu Przeglądarki stacji. |
| Uwzględniaj dyski sieciowe podczas wyszukiwania w jukeboksie | Gdy włączone, funkcja **Szukaj na urządzeniach** Jukeboksa przeszukuje także dyski sieciowe. Domyślnie wyłączone, ponieważ przeszukiwanie udziału sieciowego może trwać minuty lub się zawiesić, jeśli udział jest nieosiągalny. |
| Źródła audiobooków | Lista wyboru określająca, które źródła audiobooków (**GETEM**, **LibriVox**, **Project Gutenberg**, **Internet Archive**) są przeszukiwane i pokazywane na karcie Audiobooki. Wszystkie cztery są domyślnie włączone. Odznaczenie źródła ukrywa jego książki na połączonej liście wyników i w bibliotece, bez usuwania czegokolwiek, co już z niego dodałeś — zobacz [Audiobooki (GETEM, LibriVox, Project Gutenberg i Internet Archive)](#audiobooki-getem-librivox-project-gutenberg-i-internet-archive). |
| Nazwa użytkownika GETEM / Hasło GETEM | Dane logowania członkowskiego do audiobooków [GETEM](https://getem.boun.edu.tr/), potrzebne do strumieniowania lub pobierania dźwięku książki — zobacz [Logowanie](#logowanie). Przechowywane na dysku w postaci zaszyfrowanej przez Windows Data Protection API, powiązanej z Twoim kontem użytkownika systemu Windows; nigdy nie są zapisywane jako zwykły tekst. Pozostawienie obu pól pustych i zapisanie usuwa wszystkie zapisane dane logowania. LibriVox i Project Gutenberg nie wymagają konta i nie mają odpowiedniego pola. |
| Format zapisu nagrań | Zachowuje oryginalny strumień, wyodrębnia sam dźwięk bez zmiany kodeka albo konwertuje zakończone nagrania do MP3. Domyślnie zachowywany jest oryginalny format strumienia. |
| Przepływność nagrań MP3 | Ustawia przepływność używaną, gdy wybrany jest format MP3. Domyślna wartość to 128 kb/s. |
| Wyłącz sprawdzanie połączenia internetowego przed odtwarzaniem | Zalecane dla użytkowników, u których występuje opóźnienie przed rozpoczęciem odtwarzania stacji. Przydatne również, gdy DNS jest blokowany. |
| Czyszczenie: zresetuj ustawienia i usuń zapisane dane... | Przycisk otwierający okno do resetowania ustawień freeAudio i usuwania zapisanych przez nie danych — zob. [Czyszczenie: resetowanie ustawień i usuwanie zapisanych danych](#czyszczenie-resetowanie-ustawień-i-usuwanie-zapisanych-danych). |

### Czyszczenie: resetowanie ustawień i usuwanie zapisanych danych

Przycisk **Czyszczenie: zresetuj ustawienia i usuń zapisane dane...** na dole strony ustawień freeAudio otwiera okno **Resetowanie ustawień / usuwanie zapisanych danych**. Wyświetla ono jako pola wyboru wszystko, co freeAudio przechowuje w folderze konfiguracji NVDA. **Domyślnie nic nie jest zaznaczone.** Każda pozycja pokazuje, ile miejsca zajmuje, albo „nic nie zapisano”:

- **Ustawienia** — przywracane do wartości domyślnych. Folder nagrań i opcja **Zapisuj polubione utwory do pliku tekstowego** są zachowywane.
- **Ulubione stacje**
- **Pamięć podręczna listy stacji** — pobierana ponownie w razie potrzeby.
- **Subskrypcje podcastów**
- **Biblioteki audiobooków** — GETEM, LibriVox, Project Gutenberg i Internet Archive.
- **Zapisane logowanie do GETEM** — zapisana nazwa użytkownika i hasło.
- **Lista Jukeboksa** — twoje pliki muzyczne nie są usuwane.
- **Zapisane pozycje wznowienia** — podcasty, audiobooki i foldery Jukeboksa.
- **Zakładki** — każda zakładka, wraz z notatką tekstową i głosową.
- **Minutniki usypiające i alarmy**
- **Zaplanowane nagrania** — same nagrania nie są usuwane.

**Zaznacz wszystko** zaznacza każdą pozycję. **Resetuj / usuń zaznaczone** wykonuje twój wybór; jeśli nic nie jest zaznaczone, freeAudio mówi „Nic nie wybrano.” **Anuluj** (lub `Escape`) zamyka okno bez żadnych zmian.

Zanim cokolwiek zostanie zmienione, freeAudio wypisuje zaznaczone pozycje, ostrzega, że nie można tego cofnąć, i prosi o potwierdzenie; domyślną odpowiedzią jest **Nie**. Potem komunikat mówi „Gotowe.” albo wymienia pozycje, których nie udało się usunąć — zwykle dlatego, że plik jest używany. Jeśli Przeglądarka stacji jest otwarta w chwili usuwania zapisanych danych, zostaje zamknięta i przy następnym otwarciu jest odbudowywana z pozostałych danych.

Nagrania, folder nagrań i plik tekstowy z polubionymi utworami **nigdy** nie są ruszane, a reset ustawień nie powoduje ponownego importu danych z wcześniejszego dodatku FreeRadio.

Po resecie ustawień wartości nadal widoczne na stronie ustawień nie są zapisywane po naciśnięciu OK, więc nie mogą cofnąć resetu. Zaleca się ponowne uruchomienie NVDA, aby wszystkie ustawienia zaczęły obowiązywać.

## Wyciszanie powiadomień

Gdy w ustawieniach włączone jest **Wycisz powiadomienia**, NVDA wycisza następujące automatyczne komunikaty:

- nazwa stacji po rozpoczęciu odtwarzania nowej stacji;
- zmiany stanu odtwarzania: odtwórz, pauza, stop;
- tryb Obligato: uruchomiony / zatrzymany;
- Zdarzenia nagrywania: rozpoczęcie, zatrzymanie, zakończenie (nagrania natychmiastowe, utworów, każdego utworu i zaplanowane)
- komunikaty o zmianie utworu ICY, nawet gdy włączone jest też **Automatycznie ogłaszaj zmiany utworów**.
- Komunikat, że stacja jest odtwarzana w specjalnym trybie zgodności (zob. [Odtwarzanie](#odtwarzanie))

Celowo **nie** są wyciszane: komunikaty błędów, informacje o ulubionych (dodano / już na liście), wyniki rozpoznawania muzyki i powiadomienia aktualizacji.

Ustawienie można przełączyć w menu NVDA → Preferencje → Ustawienia → freeAudio albo natychmiast w dowolnym momencie przez nieprzypisane zdarzenie wejścia (przypisz je w menu NVDA → Preferencje → Zdarzenia wejścia → freeAudio). Po przełączeniu NVDA odczyta raz „Powiadomienia wyciszone” albo „Powiadomienia włączone”, aby potwierdzić zmianę.

## Automatyczne ogłaszanie zmian utworów

Gdy w ustawieniach włączona jest opcja **Automatycznie ogłaszaj zmiany utworów**, freeAudio sprawdza w tle strumień metadanych ICY aktywnej stacji mniej więcej co 5 sekund. Po zmianie utworu nowy tytuł jest automatycznie odczytywany przez NVDA — bez naciskania klawiszy.

Po przełączeniu na nową stację pierwsza informacja o utworze jest ogłaszana zaraz po nawiązaniu połączenia. Jeśli przełączysz na stację, która nie nadaje metadanych ICY, system pozostanie cichy, a informacje z poprzedniej stacji nie będą powtarzane.

Funkcja jest domyślnie wyłączona i można ją przełączyć w menu NVDA → Preferencje → Ustawienia → freeAudio.

## Odtwarzanie

freeAudio używa **BASS** jako jedynego backendu odtwarzania dla wszystkiego — radia internetowego, podcastów, audiobooków i utworów z jukeboksa. Nie jest wymagana osobna instalacja; BASS jest dołączony do dodatku. freeAudio nie używa VLC, PotPlayera ani Windows Media Playera.

BASS wysyła dźwięk bezpośrednio do stosu audio Windows i pojawia się w mikserze głośności Windows jako niezależne źródło audio o nazwie „pythonw.exe”, oddzielone od NVDA. Oznacza to, że dźwięk freeAudio płynie całkowicie osobnym kanałem niż mowa NVDA: radio nie zanika, nie miesza się i nie jest zależne od ustawień audio NVDA, gdy NVDA mówi. Użytkownik może regulować głośność radia niezależnie od NVDA w mikserze głośności Windows. Obsługuje HTTP, HTTPS i większość osadzonych formatów strumieni.

Odcinki podcastów, rozdziały audiobooków i utwory z jukeboksa są odtwarzane przez BASS, ponieważ może on otworzyć strumień jako przewijalny plik (nawet podczas pobierania), co umożliwia precyzyjne śledzenie pozycji, stopniowane cofanie/przewijanie do przodu, prędkość odtwarzania, transpozycję wysokości dźwięku i wznawianie. Kopia dźwięku, time-shift oraz przewijanie i wznawianie podcastów/audiobooków/jukeboksa zależą od BASS i są zawsze dostępne.

**Stacje HLS wymagające trybu zgodności:** kilka stacji HLS (`.m3u8`) pakuje dźwięk w sposób, którego BASS nie potrafi płynnie odczytać — stale ponownie otwiera strumień, co brzmi jak ciągłe zacinanie. Dla takich stacji (obecnie strumienie radiowe ABC Australia) freeAudio automatycznie pakuje ten sam dźwięk, bez ponownego kodowania, w konwencjonalny układ, używając małego serwera działającego wyłącznie na twoim komputerze, i odtwarza go zamiast oryginału. Nic nie trzeba konfigurować. Gdy po uruchomieniu NVDA po raz pierwszy odtwarzasz taką stację, NVDA ogłasza: „Ta stacja używa specjalnego trybu odtwarzania, aby zapobiec zacinaniu.” To ogłoszenie podlega ustawieniu **Wycisz powiadomienia**.

## Sprawdzanie aktualizacji

freeAudio automatycznie sprawdza nowe wersje przez GitHuba.

**Sprawdzanie automatyczne:** działa cicho w tle 15 sekund po starcie NVDA. Jeśli zostanie znaleziona nowa wersja, pojawi się powiadomienie; jeśli nie, nie pojawia się żaden komunikat.

**Sprawdzanie ręczne:** można uruchomić na żądanie z menu NVDA → Narzędzia → freeAudio → **Sprawdź aktualizacje…**. Przy ręcznym uruchomieniu wynik jest ogłaszany nawet wtedy, gdy wersja jest aktualna.

**Gdy znajdzie się aktualizacja:** otwiera się okno z numerem nowej wersji i wersją zainstalowaną.

- Jeśli w wydaniu GitHuba jest dostępny bezpośrednio pobieralny plik `.nvda-addon`, pojawia się przycisk **Pobierz i zainstaluj**. Po potwierdzeniu plik jest pobierany w tle, NVDA ogłasza rozpoczęcie pobierania, a następnie automatycznie otwiera własny ekran instalacji NVDA.
- Jeśli nie ma bezpośredniego linku pobierania, pojawia się przycisk **Otwórz stronę**, który otwiera stronę wydania GitHuba w domyślnej przeglądarce.

**Aby wyłączyć automatyczne sprawdzanie:** wyłącz opcję **Automatycznie sprawdzaj aktualizacje przy uruchomieniu** w menu NVDA → Preferencje → Ustawienia → freeAudio.

## Podziękowania i autorzy

* **Pierwotna podstawa i koncepcje:** szczere podziękowania dla **Gary Mp** ([GaryMp/freeradio](https://github.com/GaryMp/freeradio)) za pierwotne koncepcje dodatku radiowego i podstawowe struktury zarządzania ulubionymi, które posłużyły jako fundament tego projektu.
* **Narzędzia AI i LLM:** wdzięczne uznanie dla nowoczesnych narzędzi opartych na dużych modelach językowych (LLM) (w tym Claude, ChatGPT i Gemini) za pomoc na etapach tworzenia, refaktoryzacji kodu i implementacji funkcji.
* **Usługa katalogowa:** katalog stacji dostarczany przez [Radio Browser API](https://www.radio-browser.info/).
* **Społeczność:** szczere podziękowania dla wszystkich członków społeczności NVDA i tłumaczy za ich nieustanne wsparcie, uwagi i wkład w lokalizację.

## Licencja

GPL v2