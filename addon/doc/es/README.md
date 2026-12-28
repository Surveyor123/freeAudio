# freeAudio — NVDA Add-on

freeAudio es un complemento completo para el lector de pantalla NVDA que incluye radio por internet, podcasts y audiolibros. Lo que comenzó como una forma sencilla de escuchar emisoras de radio por internet se ha convertido en un centro de escucha completo y totalmente accesible: cada pantalla, diálogo y control está diseñado desde cero para su uso con teclado y lector de pantalla, sin necesidad de usar el ratón en ningún momento.

## Lo Que freeAudio Puede Hacer

- **Radio por Internet** — Explore y busque entre más de 50.000 emisoras desde el directorio de [Radio Browser](https://www.radio-browser.info/), con resultados complementados por TuneIn e iHeartRadio. Guarda favoritos, reordénalos y salta directamente a cualquiera de ellos con un atajo de teclado global desde cualquier lugar en Windows — consulta las secciones [El Directorio de Radio Browser](#radio-browser-directory) y [Favoritos](#favourites).
- **Podcasts** — Suscríbete a cualquier fuente RSS/Atom o busca en el directorio de podcasts de Apple y escucha un adelanto de los episodios antes de suscribirte. La posición de reproducción se guarda automáticamente y se reanuda donde la dejaste — consulta la sección [Podcasts](#podcasts).
- **Audiolibros** — Busca y reproduce en streaming o descarga libros desde las cuatro fuentes: [GETEM](https://getem.boun.edu.tr/), la biblioteca digital de la Universidad de Boğaziçi para personas con discapacidad visual; [LibriVox](https://librivox.org/), el proyecto de audiolibros de dominio público leídos por voluntarios; la Colección Abierta de Audiolibros del Project Gutenberg; y audiolibros en el [Internet Archive](https://archive.org/), incluyendo muchos en otros idiomas. Solo GETEM necesita una cuenta. Las obras divididas en varias partes se reanudan automáticamente donde las dejaste — consulta la sección [Audiolibros (GETEM, LibriVox, Project Gutenberg y Internet Archive)](#audio-books-getem-librivox-project-gutenberg-and-internet-archive).
- **Jukebox Local** — Busca archivos de audio almacenados en cualquier unidad conectada por nombre de archivo, o cree una biblioteca personal de archivos y carpetas, y reprodúzcalos con las mismas herramientas de reanudación, búsqueda, velocidad y tono que utilizan los podcasts y audiolibros — consulta la sección [Jukebox Local](#local-jukebox).
- **Marcadores** — Coloca un marcador en la posición actual de cualquier parte de un audiolibro, episodio de un podcast o pista del jukebox, luego, puedes volver a él más tarde. Un marcador puede contener una nota de texto o una nota de voz grabada que se reproduce cuando la reproducción llega a él, y se pueden usar dos marcadores para repetir la sección entre ellos o guardarlo como un fragmento de audio — consulta  la sección [Marcadores](#bookmarks).
- **Grabación** — Graba al instante lo que se está reproduciendo, graba una sola canción desde el principio hasta el final, graba todas las canciones de una emisora ​​en su propio archivo hasta que lo detengas, o programa grabaciones únicas y recurrentes — todo ello sin interrumpir la reproducción — consulta la sección [Grabación](#recording).
- **Desplazamiento temporal (rebobinar radio en directo)** — Pausa y rebobina una emisora en directo como si fuera un grabador de vídeo digital, y luego vuelve a verla en directo cuando quieras y opcionalmente, guardar el búfer como una grabación cuando cambie de emisora o al detener — consulta la sección [Desplazamiento temporal (rebobinar radio en directo)](#time-shift-rewind-live-radio).
- **Reconocimiento de música y canciones favoritas** — Identifica pistas sin metadatos mediante el reconocimiento basado en Shazam, guarda las canciones favoritas en un archivo de texto y busca sus letras — consulta las secciones [Reconocimiento de Música](#music-recognition) y [Canciones favoritas](#liked-songs).
- **Perfiles de audio y efectos** — Guarda por separado los ajustes de volumen, de los efectos, de los ecualizadores y  de la velocidad de reproducción por emisora, por podcast, por audiolibro o por pista del jukebox, y aplica efectos en tiempo real (Coro, Reverberación, EQ boosts, y más) a través del BASS backend — consulta la sección [Perfil de Audio de la Emisora](#station-audio-profile).
- **Transposición (cambio de tono)** — Modifica el tono de podcasts, audiolibros y pistas del jukebox hacia arriba o hacia abajo sin cambiar su velocidad, utilizando el componente `bass_fx` incluido — consulta la sección [Transposición (Cambio de Tono)](#transpose-pitch-shift).
- **Espejo de audio** — Envia la misma transmision a dos dispositivos de salida de audio a la vez, tales como altavoces y auriculares — consulta la sección [Espejo de Audio](#audio-mirror).
- **Modo Obligato (música de fondo)** — Reproduce discretamente tu emisora favorita en segundo plano, con su propio dispositivo de salida y volumen, independientemente de lo que se esté reproduciendo (o no) independientemente del medio principal — consulta la sección [Modo Obligato](#obligato-mode).
- **Temporizadores** — Programa tu emisora favorita para que empiece a reproducirse, o programa que la reproducción se detenga, a una hora específica — consulta la sección [Temporizador](#timer).
- **Capa de comandos** — Un modo de teclado opcional en el que teclas individuales, sin modificadores, controlan freeAudio desde cualquier lugar de Windows, con controles de reproducción al estilo Winamp (`Z` `X` `C` `V` `B`) y todos los atajos de ventana disponibles sin necesidad de abrir la ventana — consulta la sección [Capa de Comandos](#command-layer).
- **Acceso al teclado extendido y braille** — Todas las funciones son accesibles completamente desde el teclado, con accesos directos globales que funcionan desde cualquier lugar de Windows (incluyendo `Ctrl+Win+F3` / `Ctrl+Win+F4` para saltar entre emisoras, episodios, libros y pistas sin abrir la ventana), teclas de acceso directo para emisoras favoritas individuales, entradas del jukebox y audiolibros, y salida de braille opcional para todas las notificaciones habladas de freeAudio.

## El Directorio de Radio Browser

freeAudio utiliza la base de datos abierta de [Radio Browser](https://www.radio-browser.info/) por su catálogo de emisoras. Radio Browser es un directorio gratuito impulsado por la comunidad que alberga más de 50.000 emisoras de radio por Internet de todo el mundo. No se requiere registro ni cuenta y su API está abierta a todos. Cada emisora incluye información sobre dirección, país, género, idioma y bitrate; las emisoras se clasifican según los votos de los usuarios. freeAudio se conecta a esta API a través de servidores espejo ubicados en Alemania, Países Bajos y Austria; Si un servidor es inaccesible, pasa automáticamente al siguiente.

Para mantener el navegador receptivo y evitar acceder a la API en cada búsqueda o cambio de país, freeAudio mantiene un caché local del catálogo de emisoras en el disco. Este caché se actualiza automáticamente en segundo plano según una programación periódica, por lo que la lista que ve normalmente ya está actualizada sin que usted tenga que realizar ninguna acción. También puedes forzar una resincronización inmediata en cualquier momento con el botón **Actualizar lista de emisoras** — consulta la sección [Navegador de Emisoras](#station-browser) más abajo.

## Añadir una emisora a Radio Browser

Si una emisora que está buscando no aparece en el directorio de Radio Browser, puedes enviarlo tú mismo a [https://www.radio-browser.info/add](https://www.radio-browser.info/add). No es necesario tener cuenta ni registrarse.

Llene el formulario en esta página:

- **Stream URL** *(requerido)* — la URL directa del flujo de audio, terminando en `.mp3`, `.aac`, `.ogg` o similar. Esta no es la dirección del sitio web de la emisora; esta es la dirección del flujo  bruto de transmisión que pegarías en un reproductor multimedia. La mayoría de las emisoras publican la URL de su flujo de transmisión en su sitio web o en su sección "Escuchar en directo".
- **Station name** *(requerido)* — el nombre de la emisora como debería aparecer en el directorio.
- **Homepage** — la dirección del sitio web de la emisora.
- **Country and language** — seleccione el país y el idioma de transmisión en las listas desplegables.
- **Tags** — palabras clave separadas por comas, por genre o topic, por ejemplo `news`, `jazz`, `classical`. Estos se utilizan para buscar y filtrar.
- **Logo URL** — un enlace directo a la imagen del logotipo de la emisora, si está disponible.

Después del envío, la emisora se revisa y se añade al directorio público. Una vez aceptado, aparecerá automáticamente en los listados de países y de búsqueda de freeAudio, ya que el directorio se actualiza desde la API en directo.

## Requisitos

- NVDA 2025.1 o posterior
- Windows 10 o posterior
- Conexión a Internet

## Instalación

Descarga el archivo `.nvda-addon`, pulsa Intro y reinicia NVDA cuando se te solicite.

## Atajos de teclado

Todos los atajos se pueden reasignar desde el Menú NVDA → Preferencias → Gestos de Entrada → freeAudio. Estos atajos funcionan desde cualquier lugar, independientemente de qué ventana tenga el foco.

Algunos de estos atajos coinciden con los que usa Windows. Si prefieres conservar el atajo de Windows sin reasignar el de freeAudio, pulsa `NVDA+F2` (Dejar pasar la siguiente tecla) justo antes de la combinación de teclas — NVDA enviará esa combinación directamente a Windows en lugar de interceptarla para freeAudio.

| Atajo | Función | Descripción |
|---|---|---|
| `Ctrl+Win+R` | Abrir el navegador de emisoras | Abre la ventana del navegador si está cerrada o la trae al segundo plano si ya está abierta. |
| `Ctrl+Win+F` | Abrir la pestaña Favoritos | Abre o restaura el navegador de emisoras, selecciona Favoritos y enfoca la lista de emisoras. |
| `Ctrl+Win+O` | Abrir la pestaña Podcasts | Abre el navegador de emisoras (si está cerrado) o lo trae al primer plano y cambia directamente a la pestaña **Podcasts**. |
| `Ctrl+Win+L` | Abrir la pestaña Audiolibros | Abre el navegador de emisoras (si está cerrado) o lo trae al primer plano y cambia directamente a la pestaña **Audiolibros**. |
| `Ctrl+Win+U` | Abrir la pestaña Jukebox | Abre el navegador de emisoras (si está cerrado) o lo trae al primer plano y cambia directamente a la pestaña **Jukebox**, enfocado en el cuadro de búsqueda de dispositivos. |
| `Ctrl+Win+P` | Pausar / reanudar | Pausa la emisora actual si se está reproduciendo; se reanuda cuando está en pausa. Si no se reproduce nada, inicia la última emisora o abre la lista de favoritos según su configuración. Al pulsar dos veces en sucesión rápida, irás directamente a la pestaña que elijas. Pulsar tres veces puede activar una acción separada dependiendo de su configuración. Un archivo o carpeta del jukebox que hayas eliminado del jukebox ya no se ofrecerá para la reanudación. |
| `Ctrl+Win+S` | Detener | Detiene completamente la emisora actual y reinicia el reproductor. Si la opción [guardar el búfer de desplazamiento temporal](#saving-the-buffer-when-you-switch-station-or-stop) está activada en Ajustes, el búfer de la emisora se guarda primero en la carpeta de grabaciones. |
| `Ctrl+Win+→` | Siguiente favorito | Salta  a la siguiente emisora en la lista de favoritos. Vuelve al principio y al final de la lista. |
| `Ctrl+Win+←` | Favorito anterior | Salta a la emisora anterior en la lista de favoritos. Salta al final cuando está al principio. |
| `Ctrl+Win+F3` | Elemento anterior | La tecla del Navegador de emisoras `F3`, disponible con la ventana cerrada. Lo que hace depende de lo que se esté reproduciendo: **radio** — emisora anterior; **podcast** — episodio anterior; **audiolibro** — libro anterior; **jukebox** — pista anterior en la carpeta. Anuncia "Ya en el primer …" al inicio de una lista. Si no se está reproduciendo nada, la tecla se pasa sin cambios. Consulta la sección [Saltar Elementos Con El Navegador De Emisoras Cerrado](#skipping-items-with-the-station-browser-closed). |
| `Ctrl+Win+F4` | Elemento siguiente | La tecla del Navegador de emisoras `F4`, disponible con la ventana cerrada: emisora siguiente, episodio de podcast, audiolibro o pista  del jukebox, dependiendo de lo que se esté reproduciendo. |
| `Ctrl+Win+Shift+F3` | Feed anterior / parte / entrada | La tecla del Navegador de emisoras `Shift+F3`, disponible con la ventana cerrada: **radio** — emisora anterior (igual que `Ctrl+Win+F3`); **podcast** — podcast anterior suscrito; **audiolibro** — parte anterior del libro; **jukebox** — entrada anterior del jukebox (archivo o carpeta). |
| `Ctrl+Win+Shift+F4` | Feed siguiente / parte / entrada | La tecla del Navegador de emisoras `Shift+F4`, disponible con la ventana cerrada: emisora siguiente, podcast suscrito, parte del audiolibro o entrada del jukebox, dependiendo de lo que se esté reproduciendo. |
| `Ctrl+Win+↑` | Aumentar el volumen | Aumenta el volumen en 5; máximo 200. |
| `Ctrl+Win+↓` | Disminuir el volumen | Disminuye el volumen en 5; mínimo 0. |
| `Ctrl+Win+V` | Añadir a favoritos / Descargar el Medio | Añade la emisora que se está reproduciendo actualmente a la lista de favoritos o descarga el episodio del podcast  o el audiolibro que se está reproduciendo. Anuncia si la emisora ya está en la lista o si el medio ya se había descargado. No aplicable cuando se está reproduciendo una pista del jukebox: freeAudio indica que el acceso directo solo sirve para emisoras, podcasts o audiolibros. |
| `Ctrl+Win+Shift+K` | Aumentar la velocidad de reproducción | Aumenta la velocidad de reproducción de un episodio de podcast, de un audiolibro o de una pista del jukebox de 0.1x (preservación de la altura). Rango: 0.5x a 2.0x. |
| `Ctrl+Win+Shift+J` | Disminuir la velocidad de reproducción | Disminuye la velocidad de reproducción de un episodio de podcast, de un audiolibro o de una pista del jukebox de 0.1x. |
| `Shift+Win+K` | Transposición hacia arriba | Sube el tono de un episodio de podcast, audiolibro o pista del jukebox en pasos de 1/8 de tono completo (0.25 semitonos), sin cambiar su velocidad. Rango: -12.00 a +12.00 semitonos. Consulta la sección [Transposición (Cambio de Tono)](#transpose-pitch-shift). |
| `Shift+Win+J` | Transposición hacia abajo | Baja el tono en pasos de 1/8 de tono completo, sin cambiar la velocidad. |
| `Ctrl+Win+F12` | Añadir marcador | Añada un marcador en la posición de reproducción actual de una parte de un audiolibro, un episodio de un podcast o una pista del jukebox. No disponible para emisoras de radio en directo. Consulta la sección [Marcadores](#bookmarks). |
| `Ctrl+Win+I` | Información de la Emisora | Anuncia el nombre de la emisora que se está reproduciendo actualmente, episodio de podcast, audiolibro o pista del jukebox. Pulsa dos veces para mostrar los detalles como el país, el género y el bitrate en un diálogo. Pulsa tres veces para copiar la información de la pista actual (metadatos ICY) al portapapeles si está disponible; Si no hay metadatos presentes, inicia el reconocimiento de música de Shazam en su lugar. Pulsa cuatro veces para forzar el reconocimiento de música en caso de metadatos ICY incorrectos. Mientras se está grabando una canción, también se anuncia su nombre; durante una grabación de todas las canciones, esta es la canción que se está grabando en ese momento. |
| `Ctrl+Win+M` | Espejo de audio | Poner en espejo el flujo actual o medio hacia un dispositivo de salida de audio adicional simultáneamente. Pulsa nuevamente para detener la puesta en espejo. |
| `Ctrl+Win+Shift+M` | Modo Obligato (música de fondo) | Reproduce en bucle una emisora favorita de forma silenciosa en segundo plano, con su propio dispositivo de salida y volumen, independientemente de lo que esté sonando como medio principal. Al pulsar por primera vez, se abrirá un cuadro de diálogo para seleccionar la emisora, el dispositivo de salida y el volumen. Vuelva a pulsar para detenerlo. |
| `Ctrl+Win+E` | Grabación (instantánea / canción / todas las canciones) | Pulsa una vez para comenzar a grabar la emisora actual; pulsa nuevamente para detener. Pulsa **dos veces** para comenzar una **grabación de la canción**: El archivo lleva el nombre de la pista actual y la grabación se detiene automáticamente cuando cambia la pista. Pulsa **tres veces** para grabar **todas las canciones** hasta que la detenga: cada canción se guarda en su propio archivo. Pulsa dos veces mientras la grabación de una canción o todas las canciones está activa para detenerla. La reproducción continúa sin interrupción en todos los modos de grabación. La grabación de canciones y de todas las canciones solo funciona en emisoras que envían títulos de pistas (metadatos ICY) dentro de la transmisión, y la grabación de todas las canciones no funciona en emisoras HLS (`.m3u8`). Consulta la sección [Grabación](#recording). |
| `Ctrl+Win+W` | Abrir la carpeta de grabaciones | Abre la carpeta que contiene los archivos guardados en el Explorador de archivos. |
| `Ctrl+Win+J` | Retroceso del desplazamiento temporal / podcast, audiolibro & jukebox buscar hacia atrás | Para la radio en directo: retrocede 15 segundos. La primera pulsación entra en el modo de desplazamiento temporal; cada pulsación adicional retrocede 15 segundos más, hasta el límite del búfer configurado en los ajustes de freeAudio. Requiere que el búfer de desplazamiento temporal esté habilitado en Ajustes. Para un podcast, un audiolibro o una pista del jukebox, esta tecla busca dentro del archivo y se ajusta según cómo la pulses: **manteniéndola pulsada** retrocede 5 segundos por repetición, igual que antes; **una sola pulsación deliberada** retrocede 12 segundos; **dos pulsaciones rápidas** retroceden 1 minuto; **tres o más pulsaciones** retroceden 5 minutos. Solo se realiza una búsqueda por secuencia de pulsaciones, cuyo tamaño corresponde a la cantidad de pulsaciones realizadas — las pulsaciones no se suman. Funciona independientemente de la configuración del desplazamiento temporal. |
| `Ctrl+Win+K` | Avance rápido del desplazamiento temporal / podcast, audiolibro & jukebox buscar hacia adelante | Para la radio en directo: avanza 15 segundos mientras se está en modo de desplazamiento temporal. Una vez alcanzado el borde del directo, la reproducción vuelve automáticamente al directo y este comando no tiene efecto hasta que se retroceda de nuevo. Para un podcast, un audiolibro o una pista del jukebox, esta tecla avanza en el archivo usando la misma escala de pulsación prolongada que `Ctrl+Win+J` (mantener pulsado = 5 segundos por repetición; 1 pulsación = 12 segundos; 2 pulsaciones = 1 minuto; 3 o más pulsaciones = 5 minutos). Funciona independientemente de la configuración de desplazamiento temporal. |
| `Ctrl+Win+Alt+J` | Retroceso paso a paso (1 segundo) | Retrocede exactamente 1 segundo para pequeñas correcciones. En un podcast, audiolibro o pista del jukebox realiza una búsqueda hacia atrás de 1 segundo en el archivo; en la radio en directo se desplaza 1 segundo hacia atrás en el búfer de desplazamiento temporal (el búfer de desplazamiento temporal debe estar habilitado y la primera pulsación entra en el modo de desplazamiento temporal como `Ctrl+Win+J`). Consulta la sección [Búsqueda Precisa (1 Segundo)](#fine-seeking-1-second). |
| `Ctrl+Win+Alt+K` | Avance paso a paso (1 segundo) | Avanza exactamente 1 segundo. En un podcast, audiolibro o pista de jukebox realiza una búsqueda hacia adelante de 1 segundo en el archivo; en la radio en directo avanza 1 segundo mientra está en desplazamiento temporal. Consulta la sección [Búsqueda Precisa (1 Segundo)](#fine-seeking-1-second). |
| `Ctrl+Windows+G` | Ir al tiempo | En un episodio de podcast, una parte de un audiolibro o una pista del jukebox, abre un pequeño cuadro de diálogo donde se escribe el tiempo al que saltar: horas:minutos:segundos (`1:02:03`), minutos:segundos (`23:45`) o solo segundos (`90`). El campo comienza con la posición actual ya seleccionada, por lo que al escribir se reemplaza, y se muestra la duración del archivo cuando se conoce. Un botón **Ir al inicio** salta directamente al principio del archivo. Pulse `Intro` para saltar; NVDA anuncia el nuevo tiempo transcurrido y el tiempo restante. Si un tiempo no se puede interpretar, o está en el final del archivo o más allá, se explica en el cuadro de diálogo y se puede corregir sin volver a escribirlo. No disponible para la radio en directo. Consulta la sección [Ir al tiempo](#go-to-time). |
| `Ctrl+Win+T` | Alternar búfer de despl	azamiento temporal | Habilita o deshabilita el búfer de desplazamiento temporal al instante, reflejando la casilla de Ajustes. Al deshabilitarlo, vuelve inmediatamente al directo si estaba en modo de desplazamiento temporal y detiene la captura en segundo plano. No afecta a la reproducción de podcasts, audiolibros ni jukebox.  |
| *(no asignado)* | Seleccionar dispositivo de salida | Abre una lista bajo demanda de los principales dispositivos de salida disponibles. La lista se muestra solo cuando el BASS detecta más de un dispositivo de salida físico. Asignar una combinación de teclas a través del Menú NVDA → Preferencias → Gestos de Entrada → freeAudio. |
| *(no asignado)* | Alternar la capa de comandos | Activa o desactiva la [capa de comandos](#command-layer). En esta capa, teclas individuales como `Z`, `X`, `C`, `V` y `B` controlan la reproducción. Asignar una combinación de teclas a través del Menú NVDA → Preferencias → Gestos de Entrada → freeAudio. |
| *((no asignado)* | Alternar notificaciones silenciosas | Alternar la configuración de Silenciar notificaciones sobre la marcha. Asignar una combinación de teclas a través del Menú NVDA → Preferencias → Gestos de Entrada → freeAudio. |
| *(no asignado)* | Reproducir emisora favorita directamente | Cada emisora de la lista de favoritos aparece como una entrada individual en el Menú NVDA → Preferencias → Gestos de Entrada → **Emisoras freeAudio**. Asigna un atajo de teclado a cualquier emisora para iniciarla al instante desde cualquier lugar, sin abrir el navegador. |
| *(no asignado)* | Reproducir entrada del jukebox directamente | Cada archivo o carpeta en su lista del Jukebox aparece como una entrada individual en el Menú NVDA → Preferencias → Gestos de Entrada → **Jukebox freeAudio**. Consulta la sección [Atajos de Teclado Directos para Entradas del Jukebox](#direct-keyboard-shortcuts-for-jukebox-entries). |
| *(no asignado)* | Reproducir audiolibro directamente | Cada libro de su biblioteca de Audiolibros — de GETEM, LibriVox, Project Gutenberg o el Internet Archive — aparece como una entrada individual en el Menú NVDA → Preferencias → Gestos de Entrada → **Audiolibros freeAudio**. Asigna cualquier atajo de teclado a un libro para reanudarlo instantáneamente desde cualquier lugar, sin abrir el navegador. Consulta la sección [Atajos de Teclado Directos para Audiolibros](#direct-keyboard-shortcuts-for-audio-books). |

`Ctrl+Win+→` / `Ctrl+Win+←` sólo recorren la lista de favoritos; no funcionan con la lista de todas las emisoras — utilice `Ctrl+Win+F4` / `Ctrl+Win+F3` (vea abajo) para recorrer la lista desde la que se inició la emisora actual. Cuando una lista tiene el foco en la ventana del navegador, las teclas de flecha izquierda y derecha tienen el mismo propósito — ver la sección de Atajos en el cuadro de diálogo.

### Saltar Elementos Con El Navegador De Emisoras Cerrado

Dentro del Navegador de emisoras, `F3`, `F4`, `Shift+F3` y `Shift+F4` tienen diferentes funciones según la pestaña que esté activa. Las versiones globales — `Ctrl+Win+F3`, `Ctrl+Win+F4`, `Ctrl+Win+Shift+F3` y `Ctrl+Win+Shift+F4` — funciona en cualquier lugar de Windows, independientemente de si la ventana está abierta o no. Sin ninguna pestaña que consultar, freeAudio decide según **lo que se está reproduciendo en este momento**:

| En reproducción | `Ctrl+Win+F3` / `Ctrl+Win+F4` | `Ctrl+Win+Shift+F3` / `Ctrl+Win+Shift+F4` |
|---|---|---|
| Emisora de radio | Emisora anterior / siguiente en la lista desde la que se inició por última vez (resultados de Todas las emisoras  o Favoritos), volviendo al principio/fin de forma cíclica. Si la emisora no está en esa lista, se utiliza la lista de favoritos. Lo mismo que sin `Shift`. |
| Episodio de podcast | Episodio anterior / siguiente del mismo feed. | Podcast suscrito anterior / siguiente. Como no hay una lista para resaltar un feed, se reproduce su primer episodio listado. |
| Audiolibro | Libro anterior / siguiente en tu biblioteca, reanudándose en la parte que escuchaste por última vez. | Parte anterior / siguiente del libro actual. |
| Pista del Jukebox | Pista anterior / siguiente de la carpeta que se está reproduciendo. | Entrada anterior / siguiente en la lista del Jukebox; una carpeta se reanuda desde donde se dejó por última vez. |

A tener en cuenta:

- Si no se está reproduciendo nada, la combinación de teclas se pasa a Windows sin modificar, al igual que `Ctrl+Win+→` / `Ctrl+Win+←`.
- En cualquiera de los extremos de una lista (excepto la radio, que es cíclica), NVDA anuncia "Ya en el primer …" o "Ya en el último …" y nada cambia. Una pista del jukebox que no se inició como parte de una carpeta no tiene vecinos, Entonces informa lo mismo.
- **El avance automático no se interrumpe.** Después de saltar dentro de una carpeta del jukebox o un audiolibro, la siguiente pista o parte sigue iniciándose por sí sola cuando termina la actual, con el Navegador de emisoras abierto o cerrado. Al pulsar siguiente en la última pista de una carpeta, no restablece la posición guardada de la carpeta.
- **Presionar una tecla de salto varias veces seguidas funciona paso a paso.** Cada pulsación avanza un elemento desde el punto en el que quedó la pulsación anterior, incluso si ese elemento aún no ha comenzado a reproducirse, y solo se reproduce el último. Esto también se aplica a un comando de voz o a una macro que repite una instrucción, como "siguiente emisora" cuatro veces.
- La lista de episodios de un podcast solo se mantiene en memoria durante la sesión actual de NVDA. Si aún no se ha cargado — por ejemplo, justo después de iniciar NVDA — NVDA te pedirá que abras el  Navegador de emisoras y selecciones ese podcast una vez; después de eso, las teclas funcionarán con la ventana cerrada.
- Si el Navegador de emisoras está abierto, un audiolibro saltado desde el teclado también actualiza el libro y la parte "ahora está sonando" de la ventana, de modo que su propio avance automático continúa desde el lugar correcto.

Como ocurre con cada comando de freeAudio, estos se pueden reasignar desde el Menú NVDA → Preferencias → Gestos de entrada → freeAudio.

## Capa de Comandos

La capa de comandos es un modo de teclado en el que teclas simples, sin el prefijo `Ctrl+Win`, controlan freeAudio desde cualquier lugar de Windows. Está pensada para sentarse a escuchar: actívala una vez y usa teclas individuales hasta que termines.

La capa no tiene ninguna combinación de teclas predeterminada. Asigna una a **Activar o desactivar la capa de comandos de freeAudio** en Menú NVDA → Preferencias → Gestos de Entrada → freeAudio. NVDA reproduce un pitido ascendente cuando se inicia la capa y uno descendente cuando finaliza. Los anuncios de "Capa de comandos activada/desactivada" siguen la configuración de  **Silenciar notificaciones**.

### Cómo se Comporta la Capa

- **La capa permanece activada** mientras utilizas comandos de reproducción como `Z`, `X`, `C`, `V`, las teclas de flecha o las teclas de volumen, por lo que puedes pulsarlas tantas veces como quieras.
- **La capa se desactiva automáticamente** cuando un comando abre una nueva ventana, un selector o una carpeta, para que la nueva ventana reciba el teclado con normalidad. Estas teclas son `R`, `F`, `L`, `O`, `U`, `W`, `G`, `Enter`, `F1`, `F9`, `F11`, `Ctrl+P`, `Ctrl+M` y `Shift+M`. `Esc` también la desactiva.
- **Cualquier tecla que la capa no utilice** desactiva la capa y luego realiza su función habitual: una letra escribe, `Alt+Tab` cambia de ventana, se ejecuta un comando NVDA, etc. La capa nunca bloquea una tecla.
- **Tres cosas mantienen la capa activada:** las teclas modificadoras pulsadas por sí solas (para que funcionen combinaciones como `Shift+V`), las teclas multimedia y de volumen del sistema (subir volumen, bajar volumen, silenciar, reproducir/pausar, detener, siguiente y anterior), que funcionan como de costumbre, y `NVDA+F12`, para que puedas oír la hora y la fecha (púlsalo dos veces para la fecha) sin salir de la capa.
- **La tecla que asignaste a la capa** siempre funciona, incluso si es una tecla simple, para que puedas usarla para desactivar la capa.
- Mientras la Ayuda de entrada de NVDA esté activada, la capa se omite para que puedas explorar las teclas con normalidad.
- Todos los atajos del `Teclado numérico` de la capa de comandos funcionan igual tanto si el Bloq Num está activado como desactivado. Las teclas del teclado numérico conservan sus propios comandos incluso cuando tener el Bloq Num desactivado hace que envíen teclas de navegación como `Inicio`, `Fin`, `Insert` o `RePág`. La única excepción es la introducción numérica que se inicia con `Bloq Num`, descrita en [Reproducir un Elemento por Número](#reproducir-un-elemento-por-número).

### Teclas de Transporte (Estilo Winamp)

| Tecla | Función |
|---|---|
| `Z` o `Numpad4` | Elemento anterior (igual que `Ctrl+Win+F3`) |
| `X` | Reproducir desde el principio: un episodio de podcast, parte de audiolibro o pista del jukebox empieza de nuevo, esté en reproducción, en pausa o detenido. La radio, que no tiene principio, se reanuda si está en pausa, inicia la última emisora si está detenida y, en caso contrario, dice "Ya se está reproduciendo". |
| `C`, `Espacio` o `Numpad0` | Pausar / reanudar (igual que `Ctrl+Win+P`) |
| `V` | Detener solo el elemento en reproducción: las grabaciones continúan, no se pregunta ni se anuncia nada y se conserva la lista desde la que reproducías. Consulta [Después de detener con V](#después-de-detener-con-v). |
| `Shift+V` | Fundido y detener, como `V`: el volumen se silencia en aproximadamente dos segundos, la reproducción se detiene y el volumen se restablece |
| `B` o `Numpad6` | Elemento siguiente (igual que `Ctrl+Win+F4`) |
| `Numpad1` / `Numpad3` | Saltar 10 elementos hacia atrás / adelante, dentro de la lista que se está reproduciendo: emisoras, episodios de podcast, audiolibros o pistas del jukebox. El salto se detiene en el primer o último elemento y lo anuncia. |
| `←` / `→` | Buscar hacia atrás/adelante (igual que `Ctrl+Win+J` / `Ctrl+Win+K`) |
| `Alt+←` / `Alt+→` o `Numpad/` / `Numpad*` | Retroceso / avance preciso, 1 segundo |
| `Ctrl+←` / `Ctrl+→` | Elemento anterior / siguiente (igual que `F3` / `F4`) |
| `Shift+←` / `Shift+→` | Transponer hacia abajo / arriba (igual que `Shift+Win+J` / `K`) |
| `RePág` / `AvPág` | Aumentar / disminuir la velocidad de reproducción (igual que `Ctrl+Win+Shift+K` / `J`) |
| `↑` / `↓` o `Numpad8` / `Numpad2` | Aumentar / disminuir el volumen |

### Después de detener con V

`V` y `Shift+V` detienen solo lo que se está reproduciendo. A diferencia de `F8` (y `Ctrl+Win+S`), que detienen freeAudio por completo, preguntan qué hacer con las grabaciones activas y olvidan la lista de reproducción, dejan todo lo demás como está. El elemento detenido sigue siendo el actual, así que la siguiente pulsación de `X` lo reproduce desde el principio, y `Z`, `B`, `S`, `D`, `Numpad4` / `Numpad6`, `Numpad7` / `Numpad9`, `F3` / `F4`, `Shift+F3` / `Shift+F4`, los números escritos, `Inicio` / `Fin` y `Alt+1` a `Alt+5` funcionan a partir de él: se inicia el episodio, libro, parte, pista, feed o emisora anterior o siguiente. Esto dura hasta que se reproduzca otra cosa.

No se puede avanzar ni retroceder en un elemento detenido. La pausa y la reanudación siguen en `C`, `Espacio` y `Numpad0`, que continúan desde donde estaba el elemento.

### Reproducir un Elemento por Número

Escribe un número con las teclas numéricas del `1` al `0` (la fila superior a las letras, no el teclado numérico). NVDA verbaliza cada dígito a medida que lo escribes; tras una breve pausa, se reproduce el elemento con ese número, contando desde 1. La lista en la que se cuenta depende de lo que se esté reproduciendo, al igual que con `Numpad1` / `Numpad3`: **radio** — la lista de emisoras desde la que se inició; **podcast** — el episodio con ese número, tal como está numerado en el feed (en un feed cuyos episodios no estén numerados, la posición en la lista); **audiolibro** — los libros de tu biblioteca); **jukebox** — las pistas de la carpeta. Por ejemplo, mientras se reproduce un podcast, escribir `1` `2` reproduce el episodio 12. Si el número no existe, se anuncia ("No hay elemento 12", o "No hay episodio 12" para un podcast) y no cambia nada. Mantén `Shift` mientras escribes un dígito de la fila numérica, o pulsa brevemente `Shift` como se describe abajo, para elegir en su lugar un elemento de nivel de grupo: con un **podcast** reproduciéndose, el número de un podcast suscrito, cuyo primer episodio de la lista se reproducirá; con el  **jukebox**, el número de una entrada en la lista principal del  jukebox (una carpeta se reanuda donde la dejaste por última vez); con un **audiolibro**, el número de una parte del libro que se está reproduciendo. La radio no tiene grupos, por lo que `Shift` no supone ninguna diferencia en ella. Se pueden escribir hasta cinco dígitos, y desactivar la capa antes de que termine la pausa cancela el número.

**Escribir con el teclado numérico:** pulsa `Bloq Num` y NVDA dice "Introducción numérica". Los dígitos `Numpad0` a `Numpad9` (`Insert` cuenta como 0 con Bloq Num desactivado) escriben entonces un número como la fila numérica, hasta que el número se reproduce. Pulsar `Bloq Num` otra vez, `Esc` o desactivar la capa lo termina sin reproducir, y también termina solo tras unos cuatro segundos sin dígitos, para que las teclas no se queden como dígitos. La tecla `Bloq Num` no llega a Windows en la capa, por lo que el estado real de Bloq Num no cambia, y el anuncio de NVDA sobre su activación o desactivación se suprime.

**Números de grupo con una pulsación de Shift:** mientras se escribe un número, en el teclado numérico o en la fila numérica, pulsar y soltar `Shift` solo alterna entre número de elemento y número de grupo, con un pitido corto (agudo para grupo, grave para elemento) y las palabras "Número de grupo" o "Número de elemento". `Shift` usado con otra tecla, como `Shift+4`, es solo un modificador y no cambia nada.

### Cambiar el Tipo de Elemento Con Inicio y Fin o Menos y Más del Teclado Numérico

`Fin` / `Numpad+` e `Inicio` / `Numpad-` avanzan y retroceden por los tipos de elementos que reproduce freeAudio: **Todas las emisoras**, **Favoritos**, **Podcasts**, **Audiolibros** y **Jukebox**, dando la vuelta al llegar a los extremos. Cada paso se anuncia con el número de elementos de esa lista, por ejemplo "Podcasts, 8 elementos" ("Podcasts, 1 elemento" si solo hay uno). Pasar de un tipo a otro no reproduce nada al instante: aproximadamente un segundo después de la última pulsación, comienza a reproducirse el tipo en el que te hayas detenido. `Alt+1` a `Alt+5` van directamente a uno de estos tipos, en el mismo orden: `Alt+1` Todas las emisoras, `Alt+2` Favoritos, `Alt+3` Podcasts, `Alt+4` Audiolibros y `Alt+5` Jukebox. Pulsar la tecla del tipo que ya se está reproduciendo solo anuncia su número de elementos. Esto te permite cambiar de la radio a un podcast o audiolibro sin abrir el Navegador de emisoras, y todas las demás teclas de la capa (`Z`, `B`, `S`, `D`, los números, `Numpad1` / `Numpad3`) pasan a actuar sobre el nuevo tipo.

- **Qué empieza:** el último elemento de ese tipo que reprodujiste en esta sesión de NVDA. Si no hay ninguno, el primer elemento de su lista: la primera emisora de la lista de emisoras del Navegador de emisoras (realiza primero una búsqueda en la ventana si está vacía), el primer favorito de la categoría actual, el primer episodio listado del primer podcast suscrito, el primer audiolibro de tu biblioteca o la primera entrada del jukebox. Los episodios de podcast, los audiolibros y las carpetas del jukebox se reanudan donde los dejaste, igual que en cualquier otro lugar. Un podcast suscrito solo dispone de sus episodios tras haberse descargado en esta sesión (la ventana lo hace al abrir la pestaña Podcasts), por lo que si aún no tiene ninguno, freeAudio lo actualiza primero en segundo plano ("Actualizando feed: …"), y luego lo reproduce. Lo mismo se aplica a los números escritos con `Shift` para los podcasts.
- **El recorrido comienza desde el elemento en reproducción:** si se está reproduciendo un favorito, `Fin` va a Podcasts. Si no se está reproduciendo nada, `Fin` va a Todas las emisoras e `Inicio` al Jukebox.
- Desactivar la capa antes de que transcurra el segundo cancela el cambio.

### Teclas Desde la Ventana del Navegador de Emisoras

Estos son los equivalentes en la capa de comandos de los atajos del  Navegador de emisoras. Sin una lista activa, actúan sobre lo que se está reproduciendo; para los podcasts, `Shift+F3` / `Shift+F4` y `Numpad7` / `Numpad9` cambian de feeds e inician el primer episodio, actualizando un feed no cargado si es necesario. Si la ventana no se ha abierto nunca en esta sesión, freeAudio la prepara en segundo plano sin mostrarla.

| Tecla | Función |
|---|---|
| `F1` | Abrir la ayuda |
| `F2` | Anunciar qué se está reproduciendo |
| `F3` / `F4` | Elemento anterior / siguiente |
| `Shift+F3` / `Shift+F4` | Feed, parte o entrada anterior / siguiente. Para los podcasts, inicia el primer episodio del nuevo feed y lo actualiza primero si su lista de episodios no se ha cargado. |
| `F5` / `F6` | Disminuir / aumentar el volumen |
| `F7` | Pausar / reanudar |
| `F8` | Detener freeAudio por completo, como `Ctrl+Win+S` (usa `V` para detener solo el elemento en reproducción) |
| `Enter` o `Numpad Enter` | Abrir el Navegador de emisoras en la pestaña de la lista activa: el tipo elegido con `Inicio` / `Fin` o `Alt+1` a `Alt+5`, si no el que se está reproduciendo y, si no, Todas las emisoras. Si el elemento en reproducción está en esa lista, el foco del teclado queda en él. |
| `F9` | Abrir la pestaña Favoritos (el cambio de nombre de un favorito se realiza en la ventana) |
| `F11` | Elegir el dispositivo de salida |
| `F12` | Añadir un marcador |
| `Ctrl+E` | Activar o desactivar el ecualizador |
| `Ctrl+P` | Elegir un preajuste del ecualizador |
| `Ctrl+1` a `Ctrl+0` | Activar o desactivar los diez efectos de audio, como en [Atajos del Efecto](#effect-shortcuts) |

### Teclas Desde los Atajos de Teclado Ctrl+Win

| Tecla | Igual que | Función |
|---|---|---|
| `R` | `Ctrl+Win+R` | Abrir el Navegador de emisoras |
| `F` | `Ctrl+Win+F` | Abrir la pestaña Favoritos |
| `O` | `Ctrl+Win+O` | Abrir la pestaña Podcasts |
| `L` | `Ctrl+Win+L` | Abrir la pestaña Audiolibros |
| `U` | `Ctrl+Win+U` | Abrir la pestaña Jukebox |
| `W` | `Ctrl+Win+W` | Abrir la carpeta de grabaciones |
| `E` | `Ctrl+Win+E` | Grabación |
| `T` | `Ctrl+Win+T` | Activar o desactivar el búfer de desplazamiento temporal |
| `I` o `Numpad5` | `Ctrl+Win+I` | Información de la emisora; las pulsaciones repetidas ofrecen los mismos detalles y las acciones de copia y reconocimiento |
| `P` | `Ctrl+Win+P` | Pausar / reanudar |
| `G` | `Ctrl+Win+G` | Ir al tiempo |
| `J` / `K` | `Ctrl+Win+J` / `K` | Retroceder / avanzar rápido |
| `Alt+J` / `Alt+K` | `Ctrl+Win+Alt+J` / `K` | Retroceso / avance preciso (1 segundo) |
| `Shift+J` / `Shift+K` | `Ctrl+Win+Shift+J` / `K` | Disminuir / aumentar la velocidad de reproducción |
| `Ctrl+J` / `Ctrl+K` | `Shift+Win+J` / `K` | Transponer hacia abajo / arriba |
| `S` / `D` o `Numpad7` / `Numpad9` | `Ctrl+Win+Shift+F3` / `F4` | Feed, parte o entrada anterior / siguiente, como `Shift+F3` / `Shift+F4` en la ventana |
| `Ctrl+RePág` / `Ctrl+AvPág` | `Ctrl+Win+RePág` / `AvPág` | Categoría de favoritos anterior / siguiente |

Al pulsar dos veces `F2`, `I` / `Numpad5` o `P` en sucesión rápida hace lo mismo que la doble pulsación con el atajo normal, y la capa se desactiva automáticamente en la segunda pulsación. Una tercera pulsación al cabo de un instante sigue contando como parte de la misma pulsación múltiple (por ejemplo `Ctrl+Win+P` pulsado tres veces).

### Teclas Adicionales

| Tecla | Función |
|---|---|
| `M` | Silenciar / activar sonido. No se modifica el ajuste de volumen guardado. |
| `N` | Silenciar / activar las notificaciones de freeAudio (consulta la sección [Silenciar Notificaciones](#mute-notifications)) |
| `A` | Añadir a favoritos, o descargar el episodio de podcast o audiolibro que se está reproduciendo (igual que `Ctrl+Win+V`) |
| `Q` | Iniciar el reconocimiento de música de Shazam de inmediato, aunque la emisora envíe información de la pista (igual que pulsar `Ctrl+Win+I` cuatro veces); consulta la sección [Reconocimiento de Música](#music-recognition) |
| `Ctrl+M` | Espejo de audio (igual que `Ctrl+Win+M`) |
| `Shift+M` | Modo Obligato (igual que  `Ctrl+Win+Shift+M`) |

## Navegador de Emisoras

freeAudio también añade un subMenú **freeAudio** en el Menú Herramientas de NVDA. Desde allí puede abrir directamente el Navegador de Emisoras y los Ajustes de freeAudio.

La ventana abierta con `Ctrl+Win+R` contiene nueve pestañas: Todas las emisoras, Favoritos, Grabación, Temporizador, Canciones favoritas, Podcasts, Audiolibros, Jukebox y Ecualizador. Puedes navegar entre las pestañas con `Ctrl+Tab` o usando `Alt+1` hasta `Alt+9`; los atajos funcionan en todas las pestañas, incluido el Ecualizador. Las pestañas Podcasts, Audiolibros y Jukebox se pueden desactivar con el ajuste **Módulos** (consulta la sección [Opciones](#settings)); las pestañas que están desactivadas no se muestran, y las pestañas que aparecen después de ellas suben un número.

Cuando se abre la pestaña Todas las emisoras, las 1000 emisoras más votadas se cargan automáticamente desde Radio Browser. Al seleccionar un país de la lista desplegable, se actualiza la lista para mostrar emisoras de ese país. Al escribir en el cuadro de búsqueda se realiza instantáneamente una búsqueda completa en toda la base de datos de Radio Browser simultáneamente por nombre, país y género.

Al buscar, los resultados de Radio Browser se complementan con emisoras de TuneIn e iHeartRadio (cuando estén disponibles). Estas fuentes externas se buscan en segundo plano y sus resultados se combinan en la lista automáticamente, lo que le brinda acceso a aún más emisoras sin ninguna acción adicional.

La lista **Ordenar** junto a los filtros ofrece tres órdenes: alfabético, por calificación (votos) y **Mejor coincidencia**. Mejor coincidencia muestra primero las emisoras cuyo nombre es igual al texto buscado, luego los nombres que empiezan por él, después los nombres con una palabra que empieza por él y el resto alfabéticamente. freeAudio recuerda el orden que elijas para la próxima vez que abras la ventana. Tras una búsqueda, la primera emisora ya está seleccionada, por lo que puedes pulsar `Tab` desde el campo de búsqueda y luego `Intro` para reproducirla. La línea de estado anuncia cuántas emisoras se han encontrado.

La lista desplegable **Dispositivo de salida** en la parte inferior de la ventana del navegador — fuera de las pestañas — enumera todos los dispositivos de salida de audio reconocidos por BASS. Al seleccionar un dispositivo, se redirige inmediatamente la salida de audio a él y se guarda la elección de forma permanente; el mismo dispositivo se utiliza automáticamente en la siguiente sesión. Si el dispositivo seleccionado no está conectado, el complemento vuelve automáticamente al valor predeterminado del sistema. Pulse `F11` para abrir un selector de dispositivos bajo demanda más simple desde cualquier lugar del Navegador de emisoras. El selector no se muestra automáticamente y se abre solo cuando el BASS detecta más de un dispositivo de salida físico. Cuando solo hay uno disponible, no es necesario realizar ninguna selección y freeAudio utiliza la salida predeterminada del sistema.

Los controles de **Volumen** (0–200) y **Efectos** en la misma área se puede ajustar en cualquier momento cuando la ventana está abierta. Desde la lista de Efectos, Coro, Compresión, Distorsión, Eco, Flanger, Gargle, Reverberación, Raro, EQ: Bass Boost, EQ: Treble Boost y EQ: Vocal Boost se puede activar simultáneamente; Los cambios se aplican instantáneamente al flujo activo. Los diez efectos originales también se pueden alternar instantáneamente con `Ctrl+1` hasta `Ctrl+0` sin salir del teclado — consulta la sección [Atajos del Efecto](#effect-shortcuts).

Cuando uno o más efectos de EQ están habilitados, aparece un **control de ganancia** para cada banda activa. La ganancia se puede configurar entre −15 dB y +15 dB; los valores predeterminados son Bass +9 dB, Treble +9 dB, y Vocal +6 dB. Los controles de ganancia se muestran solo para las bandas de EQ que están marcadas actualmente y se ocultan automáticamente cuando un efecto de EQ no está marcado. Los valores de ganancia se guardan globalmente y se restauran en la siguiente sesión.

El botón **Reproducir/Pausar** También se encuentra en la parte inferior de la ventana. Si no se reproduce ninguna emisora, se inicia la emisora seleccionada; si ya se está reproduciendo una emisora, la reproducción se interrumpe.

El botón **Actualizar lista de emisoras** vuelve a sincronizar el catálogo de emisoras locales desde la API Radio Browser inmediatamente, en lugar de esperar la actualización periódica en segundo plano. Mientras se ejecuta la actualización, el botón está desactivado y NVDA anuncia que hay una actualización en curso; Si lo pulsas nuevamente antes de que finalice la actualización actual, NVDA te informará que ya hay una en marcha. Una vez que se completa la actualización, NVDA anuncia que la lista de emisoras se ha actualizado y los resultados de búsqueda o la lista de países mostrados actualmente se actualizan automáticamente para reflejar los nuevos datos.

Al pulsar `Alt+Intro` sobre una emisora de la lista (o elegir **Detalles de la emisora** en su menú contextual) se muestra información como el país, el idioma, el género, el formato, el bitrate, el sitio web y el flujo URL en un cuadro de diálogo separado. Cada campo aparece en su propio cuadro de texto de solo lectura; puedes moverte entre los campos con Tab y copia toda la información al portapapeles de una vez con el botón **Copiar todo al portapapeles**. Esto funciona en las pestañas Todas las emisoras y Favoritos. El diálogo también incluye el campo **Reproduciendo ahora** con la canción que la emisora está emitiendo; si la emisora no es la que suena, freeAudio comprueba brevemente su flujo en segundo plano y rellena el campo cuando tiene la respuesta.

### Menú Contextual de la Emisora

Haga clic derecho en una emisora en la lista Todas las emisoras o Favoritos, o selecciónela y pulse la tecla Aplicaciones o `Shift+F10`, para abrir un menú contextual con acciones rápidas:

- **Detalles de la emisora** — igual que `Alt+Enter` en la lista de emisoras, descrito anteriormente.
- **Añadir a favoritos** *(pestaña Todas las emisoras)* / **Eliminar emisora** *(pestaña Favoritos)*.
- **Renombrar la emisora** *(pestaña Favoritos)* — igual que `F9`.
- **Guardar perfil de audio para esta emisora** / **Borrar perfil de audio** *(pestaña Favoritos)* — consulta la sección [Perfil de Audio de la Emisora](#station-audio-profile).
- **Probar URL** — comprueba si se puede acceder actualmente al flujo de la emisora seleccionada sin iniciar la reproducción y anuncia el resultado (accesible o el motivo del error, como un error HTTP o tiempo de espera de red).

Solo se muestran los elementos que se aplican a la pestaña y a la selección actuales; las entradas que no corresponden (por ejemplo, Eliminar emisora en una emisora que no es favorita) se omiten del menú.

### Atajos en el cuadro de diálogo

Las siguientes teclas solo funcionan cuando la ventana del Navegador de Emisoras está activa.

#### Teclas F

| Atajo | Función | Descripción |
|---|---|---|
| `F1` | Guía de ayuda | Abre el archivo de ayuda del complemento en el navegador predeterminado. Primero se busca la guía del idiomas NVDA activo; si no se encuentra, se abre la guía predeterminada. |
| `F2` | Que esta reproduciendo | Anuncia la emisora que se está reproduciendo actualmente y el nombre de la pista. Pulsa dos veces para mostrar los detalles como el país, el género y el bitrate en un diálogo. Pulsa tres veces para copiar la información de la pista actual (metadatos ICY) al portapapeles si está disponible; si no hay metadatos presentes, inicia el reconocimiento de música de Shazam en su lugar. Pulsa cuatro veces para forzar el reconocimiento de música en caso de metadatos ICY incorrectos. Mientras se está grabando, también se anuncia su nombre. |
| `F3` | Elemento anterior | En la pestaña Todas las emisoras o Favoritos: salta a la emisora anterior  y comienza a reproducir inmediatamente. En la pestaña Podcasts: salta al episodio anterior en la lista de episodios y lo reproduce. En la pestaña Audiolibros: salta al libro anterior y comienza a reproducirlo. En la pestaña Jukebox: salta a la pista anterior del elemento seleccionado en el jukebox y lo reproduce; en una carpeta, las siguientes pistas se inician automáticamente. El equivalente global es `Ctrl+Win+F3` — consulta la sección [Saltar Elementos Con El Navegador De Emisoras Cerrado](#skipping-items-with-the-station-browser-closed). |
| `F4` | Elemento siguiente | En la pestaña Todas las emisoras o Favoritos: salta a la siguiente emisora  y comienza a reproducir inmediatamente. En la pestaña Podcasts: salta al siguiente episodio y lo reproduce. En la pestaña Audiolibros: salta al siguiente libro y comienza a reproducirlo. En la pestaña Jukebox: salta a la siguiente pista del elemento seleccionado en el jukebox y lo reproduce; en una carpeta, las siguientes pistas se inician automáticamente. El equivalente global es `Ctrl+Win+F4`. |
| `Shift+F3` | Feed anterior / parte / elemento | En la pestaña Podcasts: mueve hacia arriba un feed en la lista de suscripciones. En la pestaña Audiolibros: salta a la parte anterior del libro que se está reproduciendo. En la pestaña Jukebox: mueve hacia arriba una entrada en la lista principal del jukebox (archivo o carpeta). El equivalente global es `Ctrl+Win+Shift+F3`, que también reproduce la entrada. |
| `Shift+F4` | Feed siguiente / parte / elemento | En la pestaña Podcasts: mueve hacia abajo un feed en la lista de suscripciones. En la pestaña Audiolibros: salta a la siguiente parte del libro que se está reproduciendo. En la pestaña Jukebox: mueve hacia abajo una entrada en la lista principal del jukebox. El equivalente global es `Ctrl+Win+Shift+F4`, que también reproduce la entrada. |
| `F5` | Disminuir el volumen | Disminuye el volumen de 5 (mínimo 0). |
| `F6` | Aumentar el volumen | Aumenta el volumen de 5 (máximo 200). |
| `F7` | Pausar/reanudar | Pausa la emisora actual si se está reproduciendo; se reanuda cuando está en pausa y el medio está cargado. |
| `F8` | Detener | Detiene completamente la emisora actual y reinicia el reproductor. |
| `F9` | Renombrar | Abre el cuadro de diálogo para renombrar la emisora enfocada en la pestaña Favoritos. |
| `F11` | Seleccionar dispositivo de salida | Abre el selector principal de dispositivos de salida cuando el BASS detecta más de un dispositivo de salida físico. El dispositivo actual está preseleccionado; Intro aplica y guarda la elección. |
| `F12` | Añadir marcador | Añada un marcador en la posición de reproducción actual de una parte de un audiolibro, un episodio de un podcast o una pista del jukebox — el equivalente en la ventana de `Ctrl+Win+F12`. Consulta la sección [Marcadores](#bookmarks). |

#### Lista y Atajos de Navegación

| Atajo | Función | Descripción |
|---|---|---|
| `→` | Elemento siguiente / Buscar hacia adelante | En una lista de emisoras (Todas las emisoras/Favoritos), salta a la siguiente emisora y la reproduce inmediatamente, volviendo al principio al final de la lista. En las listas de elementos de Podcasts, Audiolibros o Jukebox (y la lista de marcadores debajo de cada uno), mientras se está cargando y reproduciendo algo, busca hacia adelante en su lugar — igual que el comando global `Ctrl+Win+K`  (consulta la sección [Detalles de Reproducción del Podcast](#podcast-playback-details) para cómo pulsar y mantener pulsado cambia el paso). En la lista de episodios de Podcasts específicamente, si aún no se ha cargado nada, vuelve al siguiente episodio y lo reproduce. |
| `←` | Elemento anterior / Buscar hacia atrás | En una lista de emisoras , salta a la emisora anterior y la reproduce, saltando al final cuando está al principio. En las listas de elementos de Podcasts, Audiolibros o Jukebox (y la lista de marcadores debajo de cada uno), mientras se está cargando y reproduciendo algo, busca hacia atrás en su lugar — igual que el comando global `Ctrl+Win+J`. En la lista de episodios de podcasts, si aún no se ha cargado nada, en ese caso, vuelve al episodio anterior y lo reproduce. |
| `Shift+→` | Transposición hacia arriba | En las listas de elementos de Podcasts, Audiolibros o Jukebox y sus listas de marcadores: sube el tono de la reproducción actual en un paso (0.25 semitono), igual que el comando `Shift+Win+K`. |
| `Shift+←` | Transposición hacia abajo | En las listas de elementos de Podcasts, Audiolibros o Jukebox y sus listas de marcadores: baja el tono de la reproducción actual en un paso (0.25 semitono), igual que el comando global `Shift+Win+J`. |
| `Re Pág` | Aumentar velocidad de reproducción | En las listas de Podcasts, Audiolibros o Jukebox y sus listas de marcadores: aumenta la velocidad de reproducción, igual que el comando global `Ctrl+Win+Shift+K`. |
| `Av Pág` | Disminuir velocidad de reproducción | En las listas de Podcasts, Audiolibros o Jukebox y sus listas de marcadores: disminuye la velocidad de reproducción, igual que el comando global `Ctrl+Win+Shift+J`. |
| `Alt+→` | Avance rápido preciso (1 segundo) | En cualquier pestaña del Navegador de emisoras, mientras se carga algo: avanzar exactamente 1 segundo, igual que el comando global `Ctrl+Win+Alt+K`. Consulta la sección [Búsqueda Precisa (1 Segundo)](#fine-seeking-1-second). |
| `Alt+←` | Retroceso rápido preciso (1 segundo) | En cualquier pestaña del Navegador de emisoras, mientras se carga algo: retroceder exactamente 1 segundo, igual que el comando global `Ctrl+Win+Alt+J`. |
| `Ctrl+→` | Episodio siguiente / libro / pista | En la pestaña Podcasts: salta al siguiente episodio y lo reproduce. En la pestaña Audiolibros (con la lista de la biblioteca enfocada): salta al siguiente libro. En la pestaña Jukebox (con la lista de entradas o la lista de pistas enfocadas): salta a la siguiente pista del elemento seleccionado en el jukebox y lo reproduce. |
| `Ctrl+←` | Episodio anterior / libro / pista | En la pestaña Podcasts: salta al episodio anterior y lo reproduce. En la pestaña Audiolibros: salta al libro anterior. En la pestaña Jukebox: salta a la pista anterior del elemento seleccionado en el jukebox y lo reproduce. |
| `Intro` | Reproducir / Añadir | En la lista de emisoras o episodios: reproduce inmediatamente el elemento seleccionado. En los resultados de búsqueda de la pestaña Jukebox: añade el archivo seleccionado al jukebox. En la lista de entradas o pistas de la pestaña Jukebox: reproduce directamente el elemento enfocado. En las listas Todas las emisoras y Favoritos, `Shift+Enter` anuncia la canción que la emisora seleccionada está emitiendo, sin iniciar la reproducción. |
| `Espacio` | Reproducir/Pausar/Vista previa | Se pausa si algo se está reproduciendo; de lo contrario, comienza a reproducir el elemento seleccionado. En los resultados de búsqueda de la pestaña Jukebox: activa o desactiva la vista previa (reproducir/detener) del archivo seleccionado. En la lista de entradas o pistas de la pestaña Jukebox: pausa la reproducción si está en curso; de lo contrario, reproduce el elemento enfocado. |
| `Ctrl+Tab` | Pestaña siguiente | Pasa a la siguiente pestaña (Todas las emisoras → Favoritos → Grabación → Temporizador → Canciones favoritas → Podcasts → Audiolibros → Jukebox → Ecualizador). |
| `Ctrl+Shift+Tab` | Pestaña anterior | Pasa a la pestaña anterior. |
| `Escape` | Ocultar | Oculta la ventana; el complemento continúa reproduciéndose en segundo plano. |

#### Atajos de Volumen

| Atajo | Función | Descripción |
|---|---|---|
| `Ctrl+↑` | Aumentar el volumen | Aumenta el volumen de 5. Funciona sólo cuando la ventana del navegador está abierta. |
| `Ctrl+↓` | Disminuir el volumen | Disminuye el volumen de 5. Funciona sólo cuando la ventana del navegador está abierta. |

#### Atajos del Efecto

| Atajo | Función | Descripción |
|---|---|---|
| `Ctrl+1` | Alternar Coro | Activa o desactiva el efecto Coro y lo aplica al flujo activo al instante. |
| `Ctrl+2` | Alternar Compresión | Activa o desactiva el efecto Compresión y lo aplica al flujo activo al instante. |
| `Ctrl+3` | Alternar Distorsión | Activa o desactiva el efecto Distorsión y lo aplica al flujo activo al instante. |
| `Ctrl+4` | Alternar Eco | Activa o desactiva el efecto Eco y lo aplica al flujo activo al instante. |
| `Ctrl+5` | Alternar Flanger | Activa o desactiva el efecto Flanger y lo aplica al flujo activo al instante. |
| `Ctrl+6` | Alternar Gargle | Activa o desactiva el efecto Gargle y lo aplica al flujo activo al instante. |
| `Ctrl+7` | Alternar Reverberación | Activa o desactiva el efecto Reverberación y lo aplica al flujo activo al instante. |
| `Ctrl+8` | Alternar EQ: Bass Boost | Activa o desactiva la banda EQ Bass Boost y lo aplica al flujo activo al instante. |
| `Ctrl+9` | Alternar EQ: Treble Boost | Activa o desactiva la banda EQ Treble Boost y lo aplica al flujo activo al instante. |
| `Ctrl+0` | Alternar EQ: Vocal Boost | Activa o desactiva la banda EQ Vocal Boost y lo aplica al flujo activo al instante. |

Cada atajo refleja marcado o desmarcado en la entrada correspondiente en la lista **Efectos**: NVDA anuncia si el efecto fue habilitado o deshabilitado, el cambio se guarda automáticamente y el control de ganancia del EQ para esa banda (si corresponde) aparece o desaparece en consecuencia.

#### Atajos del Ecualizador

| Atajo | Función | Descripción |
|---|---|---|
| `Ctrl+E` | Activar/desactivar ecualizador | En todas las pestañas: activa o desactiva el ecualizador de once bandas sin salir de la pestaña actual. NVDA anuncia si se ha activado o desactivado. |
| `Ctrl+P` | Elegir preajuste | En todas las pestañas: abre un cuadro de diálogo con los preajustes del ecualizador. Al elegir uno se aplica, activa el ecualizador si estaba desactivado y anuncia su nombre. Consulta la sección [Ecualizador de Once Bandas](#eleven-band-equalizer). |
| `Ctrl+S` | Guardar preajuste | En la pestaña Ecualizador: guarda los deslizadores en el preajuste seleccionado (abre Guardar preajuste como cuando **Personalizado** está seleccionado). |
| `Ctrl+Shift+S` | Guardar preajuste como | En la pestaña Ecualizador: pide un nombre y guarda los deslizadores como un nuevo preajuste. |

#### Atajos de la Tecla Alt

| Atajo | Función | Descripción |
|---|---|---|
| `Alt+R` | Ir al cuadro de búsqueda | Mueve el foco al cuadro de texto de búsqueda. Busca en Radio Browser con el texto en el campo de búsqueda; el nombre, el país y el género se buscan simultáneamente. |
| `Alt+V` | Añadir/Eliminar un favorito | Añade la emisora seleccionada a los favoritos; lo elimina si ya está en la lista. |
| `Alt+1` | Todas las emisoras | Cambia a la pestaña Todas las emisoras. |
| `Alt+2` | Favoritos | Cambia a la pestaña Favoritos. |
| `Alt+3` | Grabación | Cambia a la pestaña Grabación. |
| `Alt+4` | Temporizador | Cambia a la pestaña Temporizador. |
| `Alt+5` | Canciones favoritas | Cambia a la pestaña Canciones favoritas. |
| `Alt+6` | Podcasts | Cambia a la pestaña Podcasts. |
| `Alt+7` | Audiolibros | Cambia a la pestaña Audiolibros. |
| `Alt+8` | Jukebox | Cambia a la pestaña Jukebox, enfocado en el cuadro de búsqueda de dispositivos. |
| `Alt+9` | Ecualizador | Cambia a la pestaña Ecualizador. |
| `Alt+K` | Cerrar | Cierra la ventana; el complemento continúa reproduciéndose en segundo plano. |

## Favoritos

La lista de favoritos es una colección de emisoras personales almacenada permanentemente. Para añadir una emisora, selecciónela de la lista y pulse el botón Añadir a favoritos o usa el atajo `Alt+V`. El mismo atajo elimina una emisora que ya está en la lista cuando se selecciona.

Los favoritos se pueden jugar con `Ctrl+Win+→` y `Ctrl+Win+←`; estos atajos funcionan incluso cuando la ventana del navegador no está abierta.

Para eliminar una emisora de la lista de favoritos, selecciónela y pulse el botón **Eliminar emisora** o la tecla `Suprimir`. Después de la eliminación, el foco y la selección pasan automáticamente a la siguiente emisora de la lista. Si la emisora eliminada fue la última, el foco se mueve a la emisora anterior. Si la lista queda vacía, el foco se mueve al botón Reproducir.

### Categorías Favoritas

**Todo** es la lista maestra permanente de Favoritos. Los nuevos favoritos se añaden solo
a Todo. Utilice la lista **Categoría** y su menú contextual (Tecla Menú/Aplicaciones,
**Shift+F10**, o clic derecho) para Nueva, Renombrar, Eliminar, Mover la categoría hacia arriba y
Mover la categoría hacia abajo. Estas acciones no tienen botones independientes. Eliminar una categoría nunca
elimina sus emisoras. Una emisora puede pertenecer a varias categorías; cada categoría
conserva su propio orden. Las etiquetas de grupo existentes permanecen separadas y no se convierten.

Con el foco en la lista de Categorías, pulse la **coma** para seleccionar una categoría personalizada,
utilice las teclas de flecha para elegir su nueva posición y pulse la **coma** nuevamente para
soltar en esa posición. La categoría y su cursor de emisora
memorizado permanecen activos mientras selecciona el destino. Escape, sale de la lista , o soltar
en la misma posición cancela el movimiento. Todo se fija primero y no se puede seleccionar
ni utilizar como un destino de colocación. El orden se guarda inmediatamente; la pertenencia a categorías
y el cursor de emisora de cada categoría permanecen sin cambios.

En la lista de emisoras, marque las emisoras con el **`.`**, luego pulse **Ctrl+C**. Seleccione una categoría
personalizada, vuelva a su lista de emisoras y pulse **Ctrl+V**. Estas operaciones copian
referencias, no registros de la emisora; se omiten los duplicados. Sin marcar Ctrl+C
copia la emisora enfocada. El menú contextual de la lista de emisoras favoritas proporciona
las mismas acciones de Copiar/Pegar, incluyendo Pegar en una categoría personalizada vacía.
Estas acciones no tienen botones independientes.
El búfer de copia interno se conserva al ocultar la ventana, pero no tras un reinicio de NVDA.
La Reproducción Izquierda/Derecha existente, Espacio, Intro, el marcado de rango y la reordenación mediante coma seleccionar/soltar
permanecen disponibles. En la lista de emisoras, la coma reordena solo la categoría actual.
Suprimir en una categoría personalizada elimina la pertenencia a ella tras la confirmación; Suprimir en
Todo elimina el favorito y sus pertenencias a categorías tras la confirmación.

**Ctrl+Win+RePág/AvPág** permite alternar entre las categorías, incluyendo Todo. Dentro de la página de
Favoritos activa, esto actualiza la lista y restaura el cursor sin reproducir.
Fuera de ella, la primera emisora comienza a reproducirse; una categoría vacía mantiene la reproducción
sin cambios. Estos atajos solo anuncian el nombre de la categoría. La navegación directa por
la lista de categorías muestra su nombre y el número de emisoras. **Ctrl+Win+Izquierda/Derecha**
permite navegar dentro de la categoría seleccionada. La navegación de reproducción sincroniza la
selección de Favoritos sin mover el foco del teclado; se borra el filtro que ocultaba
esa emisora. El cuadro de diálogo para guardar el perfil identifica la emisora de destino seleccionada.

Tras eliminar de una categoría personalizada, el foco permanece en la lista de  emisoras y se
selecciona la siguiente emisora disponible, o la anterior si no hay ninguna
siguiente emisora. La eliminación masiva y los filtros conservan un ancla del cursor existente. Si la
categoría queda vacía, el foco pasa a Reproducir, coincidiendo con Todo.

Al entrar por primera vez de forma normal en la lista de cada categoría por ventana reutilizada, la notificación nativa de
lista/emisora de NVDA se ejecuta antes de la ayuda breve del teclado. La navegación habitual,
las actualizaciones y los regresos repetidos no vuelven a reproducir la ayuda. Pulse **Flecha arriba** sin
modificadores en la primera emisora para solicitarla de nuevo sin mover la selección.
En cualquier otro lugar Flecha arriba conserva su comportamiento nativo. La ayuda de Todo omite Pegar, ya que no está disponible
allí. La ayuda utiliza mensajes de NVDA de prioridad normal tras el procesamiento nativo del foco del elemento,
sin retardos de tiempo fijos ni reemplazando el anuncio de la emisora.

La última categoría, cada cursor y tanto el orden de las categorías como el de sus miembros se guardan en
`favoriteCategories.json` junto a `freeAudio_favorites.json`. Restaurarlos no
inicia la reproducción. El archivo original de favoritos sigue siendo compatible con versiones anteriores.
Las categorías hacen referencia a UUID, con una información indeseable de URL para las emisoras antiguas sin UUID;
cambiar una URL antigua puede requerir volver a añadir sus miembros. Los UUID deben
identificar emisoras de forma única, tal como en la arquitectura de favoritos existente.
Las referencias faltantes o eliminadas se depuran. Los metadatos de categoría no válidos recurren a
Todo y se respaldan antes de la primera escritura de reemplazo. Haz una copia de seguridad de **ambos** archivos:
las exportaciones JSON/M3U existentes aún exporta Todo sin metadatos de categoría. Las versiones anteriores
del complemento ignoran las categorías. Los nombres de las categorías de usuario no se traducen.

### Marcado y Eliminación de Varios Elementos

En las lista de Favoritos, de Canciones favoritas, de la biblioteca de Audiolibros y de la del Jukebox permiten seleccionar varios elementos y eliminarlos juntos en un solo paso:

- Pulsa el **`.`** (punto) sobre un elemento resaltado para marcarlo o desmarcarlo. Las emisoras favoritas utilizan el mensaje traducido existente "Marcado: …" o "Sin marcar: …" una vez, sin un recuento de selección adicional ni una segunda lectura sintética de la fila. La fila del elemento marcado se etiqueta como "(marcado)" para que su estado permanezca visible mientras sigues desplazándote por la lista.
- Pulsa **`Shift+Inicio`** para marcar o desmarcar cada elemento desde el elemento actual hasta el primero de la lista, o **`Shift+Fin`** para hacer lo mismo hasta el último elemento. Que el rango esté marcado o no lo está depende del estado del elemento actual, por lo que todo el rango siempre se mueve de la misma manera en una sola acción. A continuación, el foco se desplaza al extremo opuesto del rango y NVDA anuncia cuántos elementos han cambiado.
- Pulsa **`Suprimir`** para eliminar todos los elementos marcados a la vez. Si no hay nada marcado, `Suprimir` seguirá eliminando solo el elemento seleccionado, como antes; en la biblioteca de audiolibros, freeAudio solicita confirmación previamente.
- El menú contextual accesible haciendo clic derecho (Tecla Aplicaciones / `Shift+F10`) de cada lista incluye un comando **Eliminar seleccionado**, habilitado solo cuando al menos un elemento está marcado, que hace lo mismo.
- Antes de eliminar cualquier elemento, un único cuadro de diálogo de confirmación resume cuántos elementos se van a eliminar.

Las marcas se aplican a cada lista y se borran una vez que se eliminan los elementos (o se desmarcan individualmente); no se guardan entre sesiones.

Las listas de marcadores en las pestañas Podcasts, Audiolibros y Jukebox usan la misma marcación `.`, y los marcadores marcados son sobre los que actúan los comandos **Eliminar seleccionado** y **Repetir entre marcadores marcados** y **Guardar fragmento entre marcadores marcados** — consulta la sección [Marcadores](#bookmarks).

### Exportar e Importar Favoritos

La pestaña Favoritos incluye dos botones para hacer copias de seguridad y restaurar tu lista de emisoras:

**Exportar favoritos…** — guarda toda tu lista de favoritos en un archivo. Un cuadro de diálogo te permite elegir entre dos formatos:

- **JSON** (`.json`) — una copia de seguridad completa que conserva los nombres de las emisoras, las URLs del Stream de transmisión y todos los metadatos. Recomendado para restaurar tu lista más adelante o moverla a otro equipo.
- **Lista de reproducción M3U** (`.m3u`) — un formato de lista de reproducción estándar compatible con la mayoría de reproductores multimedia y aplicaciones de radio. Ten en cuenta que M3U no almacena todos los metadatos de la emisora, por lo que restaurar desde M3U puede resultar en menos detalles que una copia de seguridad JSON.

**Importar favoritos…** — carga emisoras desde un archivo JSON o M3U exportado previamente. Después de seleccionar el archivo, se te pregunta cómo añadir las emisoras:

- **Sí (Fusionar)** — añade las emisoras importadas a tu lista existente sin eliminar ningún favorito actual. Las emisoras duplicadas no se añaden dos veces.
- **No (Reemplazar)** — borra completamente tu lista de favoritos actual y la reemplaza con el contenido del archivo importado.
- **Cancelar** — regresa al navegador sin realizar ningún cambio.

Tras una importación exitosa, la lista de favoritos, la lista de emisoras de grabación programada y la lista de emisoras del temporizador se actualizan automáticamente.

### Reordenar Favoritos en Grupos

Los favoritos pueden pertenecer a una carpeta o grupo, que se muestra con el sufijo "— Grupo" después del nombre de la emisora en la lista  (por ejemplo, "NPR Newscast — NPR").

- **Importar desde M3U** — si el archivo utiliza la etiqueta  `group-title` (la convención utilizada por DVBViewer y la mayoría de los editores y reproductores de M3U) para organizar las emisoras en carpetas, freeAudio la lee y conserva el grupo de cada emisora al importarla. Al exportar tus favoritos de nuevo a M3U, se escribe la misma etiqueta, por lo que la estructura de carpetas se mantiene tras el procesamiento en freeAudio.
- **Asignar o eliminar un grupo manualmente** — marque uno o más favoritos con el `.` (consulta la sección [Marcado y Eliminación de Varios Elementos](#marking-and-removing-multiple-items) arriba), luego  seleccione  **Asignar al grupo…** en el menú contextual (Tecla Aplicaciones / `Shift+F10`) e ingrese el nombre del grupo. Deje el campo vacío para eliminar los favoritos marcados de su grupo. Si no hay nada marcado, el comando se aplicará al favorito seleccionado actualmente.
- **Filtrado por grupo** — el campo Filtrar que aparece encima de la lista de favoritos también compara con los nombres de los grupos y acepta varias palabras, cada una de las cuales puede coincidir con un campo diferente. Por ejemplo, al escribir `Houston Classical` se encuentra  "Houston Public Media Classical" aunque esa frase exacta no aparece en ningún sitio — "Houston" coincide con el grupo y  "Classical" coincide con el nombre de la emisora.

### Reordenar Favoritos

Con una emisora seleccionada en la pestaña Favoritos, pulse la `coma` para entrar en modo de desplazamiento; escuchará un pitido. Navegue hasta la posición de destino con las teclas de flecha, luego pulse la `coma` nuevamente. La emisora se coloca en la posición elegida y la nueva organización queda inmediatamente registrada. Al pulsar la `coma` nuevamente en la misma posición se cancela el desplazamiento.

### Atajos de Teclado Directos para Emisoras Favoritas

Cada emisora de la lista de favoritos está registrada como un script independiente en el cuadro de diálogo Gestos de Entrada de NVDA, dentro de la categoría **Emisoras freeAudio**. Puedes asignar cualquier atajo de teclado a cualquier emisora y pulsarlo desde cualquier lugar — sin necesidad de abrir la ventana del navegador.

Para asignar un atajo:

1. Abre el Menú NVDA → Preferencias → Gestos de Entrada.
2. Expande la categoría **Emisoras freeAudio**.
3. Busca la emisora por nombre, selecciónala y pulsa **Añadir**.
4. Pulsa la combinación de teclas deseada y confirma.

El atajo inicia la emisora de inmediato. Si la emisora se elimina de favoritos, su entrada desaparece de la categoría y NVDA borra automáticamente cualquier  atajo asignado. Cuando se añade una nueva emisora a favoritos, aparece en la categoría al instante — no es necesario volver a abrir el cuadro de diálogo Gestos de Entrada.

### Añadir una Emisora Personalizada

Para añadir una emisora que no está en Radio Browser, use el botón Añadir una emisora personalizada. En el cuadro de diálogo que aparece, ingresa el nombre de la emisora y la URL del flujo  de transmisión para añadirla directamente a tus favoritos. Las emisoras personalizadas se pueden escuchar y reorganizar como cualquier otro favorito.

Dos botones adicionales están disponibles en este cuadro de diálogo:

- **Probar URL** — comprueba la URL del flujo que ingresó antes de añadir la emisora y anuncia si es accesible. Útil para detectar un error tipográfico o un enlace muerto antes de que termine en su lista de favoritos.
- **Añadir al directorio de Radio Browser…** — abre la [página de envío de Radio Browser](https://www.radio-browser.info/add) en su navegador predeterminado, para que pueda compartir la emisora con la comunidad más amplia de Radio Browser una vez que haya confirmado que funciona. Consulta la sección [Añadir una emisora a Radio Browser](#adding-a-station-to-radio-browser) más arriba para saber qué espera el formulario de envío.

### Perfil de Audio de la Emisora

**Guardar perfil de audio para esta emisora** identifica la emisora de destino seleccionada
y ofrece seis opciones fusionadas de forma independiente:

| Opción | Ajustes actualizados |
| --- | --- |
| Solo volumen | Volumen de reproducción |
| Solo efectos | Efectos activos y sus parámetros de realce |
| Volumen y efectos | Ambos elementos anteriores |
| Solo ecualizador | Activación/desactivación del ecualizador gráfico y todas las ganancias de las once bandas |
| Volumen y ecualizador | Volumen y ecualizador gráfico |
| Volumen, ecualizador y efectos | Los tres grupos |

Los grupos no seleccionados y los campos  antiguos desconocidos se conservan. Al cambiar de de emisora,
los grupos que falten utilizan la configuración global en lugar de las anulaciones de la emisora
anterior. Al aplicar un perfil se actualizan el reproductor y los valores mostrados sin
escribir dichos valores en la configuración global. Una emisora tiene un único perfil compartido
por Todo y cada categoría personalizada. Otros medios conservan sus opciones de velocidad/transposición.

Los parámetros antiguos `volume`, `fx` y `eq_gains` siguen cargándose sin migración destructiva.
Los antiguos  `eq_gains` son parámetros de efectos de realce de graves/agudos/voz, **no** las once
bandas gráficas; permanecen en Efectos. El nuevo parámetro `graphic_eq` almacena `enabled` y once
valores de `gains` ordenados. Un perfil antiguo que no lo incluya utiliza el ecualizador gráfico global. Las versiones anteriores
del complemento sin ecualizador gráfico por emisora ignoran este campo, pero conservan los campos originales del perfil. Los lectores de perfiles de diez bandas no interpretan los perfiles de once ganancias y recurren al ecualizador global. Haga una copia de seguridad de los perfiles de emisoras antes de sobrescribirlos si es posible que vuelva a una versión anterior. Los perfiles existentes de nueve y diez ganancias se cargan con las nuevas bandas planas, sin reescribir los datos guardados.

Los controles manuales del ecualizador actualizan los valores predeterminados globales correspondientes como antes,
manteniendo las demás bandas de la emisora que se muestran actualmente. El botón
Guardar de la página del ecualizador almacena toda la curva mostrada como configuración global, no como un
perfil de emisora. Guardar perfil de audio captura los ajustes actuales del reproductor.
**Borrar perfil de audio** elimina todo el perfil de la emisora; la siguiente reproducción
utilizará los valores predeterminados globales. No se introduce ningún comando independiente para borrar un solo grupo.
Ambos botones de perfil requieren tener seleccionada una emisora favorita.

Si no se puede cargar el archivo principal de favoritos, se conservan las referencias de las categorías y el archivo queda protegido contra escritura durante esa sesión. Revise el registro de NVDA, restaure o repare el archivo y reinicie NVDA antes de volver a guardar favoritos. Se aceptan archivos de favoritos en UTF-8 con BOM.

## Ecualizador de Once Bandas

La pestaña **Ecualizador ** es la última pestaña en el Navegador de emisoras. (`Alt+9` cuando todos los módulos están activados). Usa **Ecualizador activado/desactivado** para activarlo o desactivarlo. Desactivarlo conserva la configuración de tus bandas. `Ctrl+E` hace lo mismo desde cualquier pestaña.

Los once controles deslizantes controlan **32, 64, 125, 250, 500, 1000, 2000, 4000, 8000, 12000 y 16000 Hz**, desde **−20 hasta +20 dB** en pasos de 1 dB. Usa Tab y Shift+Tab para llegar a un control deslizante y luego ajústalo como los propios deslizadores de voz de NVDA: `↑` y `RePág` suben el valor, `↓` y `AvPág` lo bajan, `RePág` y `AvPág` mueven 3 dB a la vez, e `Inicio` y `Fin` saltan a los valores máximo y mínimo. NVDA anuncia la frecuencia cuando una banda recibe el foco, incluida la navegación con Tab. Los ajustes con las flechas anuncian únicamente el valor con signo en dB a través del deslizador accesible nativo, sin un segundo mensaje en cola. Los cambios surten efecto durante la reproducción.

La lista **Preajuste** se encuentra entre la casilla de verificación y los deslizadores. Al elegir un preajuste se ajustan los once deslizadores a su curva y, si el ecualizador está desactivado, se activa. Los preajustes integrados son Plano, Clásica, Club, Dance, Bass Boost, Treble Boost, Auriculares, En vivo, Fiesta, Pop, Reggae, Rock, Ska, Suave, Techno y Voz (menos retumbo y voces más claras, práctico para pódcasts y audiolibros), seguidos de cualquier preajuste que añadas tú mismo. Son puntos de partida: las curvas integradas son moderadas y ninguna banda supera los +9 dB. **Personalizado** significa que los deslizadores no pertenecen a ningún preajuste; volver a elegirlo recupera tu última curva creada manualmente. Mover un deslizador mientras hay un preajuste seleccionado mantiene ese preajuste seleccionado y lo marca como "(modificado)" hasta que lo guardes o elijas otro. Elige **Plano** para devolver las once bandas a 0 dB.

Los preajustes se pueden editar, eliminar y añadir:

- **`Ctrl+S`** guarda los deslizadores en el preajuste seleccionado, incluidos los integrados. Con **Personalizado** seleccionado funciona como Guardar preajuste como.
- **`Ctrl+Shift+S`** pide un nombre y guarda los deslizadores como un nuevo preajuste. Si el nombre ya está en uso, se te preguntará antes de reemplazarlo.
- El menú contextual de la lista de preajustes (tecla Aplicaciones, `Shift+F10` o clic derecho) ofrece **Guardar preajuste**, **Guardar preajuste como**, **Eliminar preajuste** y **Restaurar preajustes predeterminados**. Eliminar borra el preajuste seleccionado tras confirmar, también los integrados. Restaurar preajustes predeterminados recupera los preajustes integrados eliminados y descarta tus cambios en ellos; los preajustes creados por ti se conservan.
- Tus cambios se guardan en `freeAudio_eq_presets.json` dentro de la carpeta de configuración de NVDA. Por ello, los preajustes integrados que nunca hayas modificado podrán seguir mejorándose con las actualizaciones del complemento.
- Un preajuste solo rellena los deslizadores. Para conservar una curva para una emisora concreta, guárdala en el perfil de audio de la emisora (consulta la sección [Perfil de Audio de la Emisora](#station-audio-profile)).

`Ctrl+E` (activar/desactivar ecualizador) y `Ctrl+P` (elegir un preajuste en un cuadro de diálogo) funcionan en todas las pestañas del Navegador de emisoras, por lo que puedes cambiar de preajuste sin cambiar de pestaña.

Los valores de los deslizadores se aplican y se escriben en la configuración de NVDA a medida que los cambias, y se restauran al iniciar NVDA. El ecualizador proporciona valores predeterminados globales para las emisoras y otros medios; un elemento con un perfil de ecualizador gráfico guardado anula esos valores predeterminados. Editar o activar/desactivar una curva de emisora cargada conserva sus demás bandas. Los ajustes de ganancia existentes mantienen sus posiciones de banda, incluida la de 16000 Hz. La antigua ganancia de 62 Hz controla ahora 64 Hz. La nueva banda de 32 Hz comienza en 0 dB; los antiguos ajustes de nueve bandas también reciben una banda plana en 12000 Hz.

Con todas las bandas a 0 dB, el ecualizador conserva el volumen original. Cada deslizador ajusta su filtro de pico sin cambiar automáticamente el volumen general. Los flujos de reproducción y las llamadas de retorno DSP utilizan coma flotante de 32 bits, conservando los valores de ecualización por encima de la escala completa hasta la mezcla final del volumen del canal. Por lo tanto, reducir el volumen de reproducción evita el recorte interno PCM16 evitable; no obstante, realces suficientemente grandes aún pueden sobrecargar la salida final. No hay preamplificador fijo, normalización automática ni limitador nuevo. El efecto Raro (Weird) conserva su transferencia original en el dominio PCM16 mediante una conversión explícita de búfer de coma flotante.

Para activar/desactivar el ecualizador mientras el navegador está cerrado, asigna un gesto a **Activar/desactivar Ecualizador** en Menú NVDA → Preferencias → Gestos de Entrada → **freeAudio**. Esta orden no tiene un gesto predeterminado. Los efectos existentes Bass, Treble y Vocal Boost siguen disponibles junto con el ecualizador de once bandas.

## Efecto Raro

**Raro** aparece inmediatamente después de **Reverberación** en la lista de efectos del Navegador de emisoras y en las Opciones de freeAudio. Márcalo o desmárcalo para activar o desactivar su sonido rectificado y no lineal. Se puede combinar con el ecualizador y otros efectos.

Para guardar su estado para una emisora favorita, usa **Guardar perfil de audio** y elige **Solo efectos** o **Volumen y efectos**. El estado activado/desactivado guardado se restaura junto con los demás efectos de la emisora. Las emisoras sin perfil usan la configuración global de efectos. **Activar/desactivar Raro** también está disponible en el cuadro de diálogo Gestos de Entrada de NVDA bajo **freeAudio**, sin gesto predeterminado.

## Reconocimiento de Música

Pulse tres veces `Ctrl+Win+I` activa el reconocimiento de música basado en Shazam para el flujo que se está reproduciendo actualmente. El reconocimiento sólo comienza cuando no hay metadatos ICY (información de la pista transmitida por la emisora) disponibles; si hay metadatos presentes, se copian al portapapeles en su lugar. Al pulsar `Ctrl+Win+I` cuatro veces se fuerza el reconocimiento incluso cuando la emisora envía metadatos, lo que resulta útil cuando esos metadatos son incorrectos.

El reconocimiento funciona de la siguiente manera: se captura una breve muestra de audio a partir del flujo usando ffmpeg (que se identifica como lo hace un reproductor multimedia, por lo que las emisoras que rechazan programas desconocidos aún responden), se aplica el algoritmo de huellas digital de Shazam y el resultado se envía a los servidores de Shazam. Si el reconocimiento tiene éxito, el título de la canción, el artista, el álbum y el año de lanzamiento serán anunciados por NVDA y copiado automáticamente al portapapeles. Si la opción **Guardar las canciones favoritas en un archivo de texto** esta activado, el resultado del reconocimiento también se añade a `likedSongs.txt`.

El reconocimiento toma la muestra del audio que realmente estás escuchando. Si has retrocedido una emisora en directo con el desfase temporal, la muestra se toma del punto que estás escuchando y no del directo; en episodios de podcast, audiolibros y pistas del jukebox se toma de la posición de reproducción actual.

Si ffmpeg no puede leer la transmisión directamente —por ejemplo, porque la emisora ​​rechaza la conexión o porque la dirección de la transmisión termina en `.nsv` (algo típico de los servidores SHOUTcast), lo que provoca que ffmpeg detecte erróneamente el formato de audio— freeAudio graba una muestra corta de la propia transmisión y hace que ffmpeg decodifique ese archivo. Esto sucede automáticamente; no hay ninguna configuración para ello.

**Retorno de audio:** Suenan dos pitidos ascendentes cuando comienza el reconocimiento y dos pitidos descendentes cuando finaliza. Suena un pitido corto cada 2 segundos mientras el proceso está en progreso.

**Requisito:** ffmpeg.exe requerido. Un ffmpeg.exe colocado en la carpeta del complementos se utiliza automáticamente; si está en una ubicación diferente, la ruta se puede establecer en las Opciones. Descargar ffmpeg desde [ffmpeg.org](https://ffmpeg.org/download.html).

**Una nota sobre las emisoras que insertan anuncios publicitarios:** algunas emisoras muestran un anuncio publicitario breve en cada nueva conexión realizada a su flujo, aparte de la transmisión que ya estás escuchando. El reconocimiento evita muestrear ese anuncio publicitario al reutilizar la conexión del flujo en segundo plano existente de freeAudio (la misma que se usa para el [Desplazamiento temporal (rebobinar radio en directo)](#time-shift-rewind-live-radio)) en lugar de abrir una nueva, por lo que identifica lo que realmente se está reproduciendo en lugar de un anuncio publicitario. Esto funciona automáticamente y no necesita configuración.

## Espejo de Audio

El atajo `Ctrl+Win+M` pone los espejos del flujo que se está reproduciendo actualmente en un segundo dispositivo de salida de audio simultáneamente. Esto es útil para escuchar en dos dispositivos diferentes al mismo tiempo, como altavoces y auriculares.

Al pulsar por primera vez, aparece un cuadro de diálogo de selección que enumera los dispositivos de salida disponibles. Una vez elegido el dispositivo, comienza la puesta en espejo y la reproducción principal continúa sin interrupción. Al pulsar el atajo nuevamente se detiene la la puesta en espejo.

**Casos de uso:**

- **Altavoces + auriculares** — Dejar que un invitado siga el mismo programa con los auriculares mientras tu escuchas a través de los altavoces de la computadora.
- **Configuración de grabación** — Dirija la salida principal a los altavoces  y la segunda salida a una grabadora externa o interfaz de audio para captura externa.
- **Multihabitación** — Reproduzca simultáneamente a través de un altavoz Bluetooth y el altavoz incorporado; no se necesita software adicional para transportar el audio a otra habitación.
- **Monitoreo remoto** — En una sesión de pantalla compartida o de escritorio remoto, tanto el lado local como el remoto pueden escuchar el mismo flujo simultáneamente.

## Modo Obligato

El atajo `Ctrl+Win+Shift+M` reproduce tu emisora favorita en segundo plano, con un motor de audio completamente independiente del reproductor principal, como una suave música de fondo que suena de fondo mientras haces lo que haces.

Al pulsar por primera vez, se abre un cuadro de diálogo con tres controles:

- **Emisora de fondo** — una lista de tus emisoras favoritas para elegir cuál se reproduce en segundo plano. Requiere al menos una emisora favorita; si tu lista de favoritas está vacía, freeAudio te indicará que primero añadas una emisora (`Ctrl+Win+V` mientras se reproduce una emisora).
- **Salida de audio** — dispositivo a través del cual se reproduce la emisora de fondo: **Igual que la salida principal** (predeterminado), **Predeterminado del sistema** o cualquier dispositivo específico que freeAudio pueda detectar.
- **Volumen de fondo** — el volumen de la emisora de fondo se expresa como un porcentaje del volumen actual de la emisora principal (25 %, 50 %, 75 %, 100 %, 125 % o 150 %). Sus preferencias se guardarán para la próxima vez.

Una vez iniciada, la emisora de fondo sigue funcionando independientemente del reproductor principal — cambiar de emisora, escuchar podcasts o audiolibros en el reproductor principal, o apagarlo por completo, no interrumpe el modo Obligato. Dos elementos permanecen vinculados automáticamente al reproductor principal:

- **Volumen** — el volumen de fondo se mantiene continuamente en el porcentaje elegido del volumen actual del reproductor principal, por lo que subir o bajar el volumen principal (`Ctrl+Win+↑`/`↓`) ajusta la música de fondo de la misma manera.
- **Pausar** — al pausar el reproductor principal (`Ctrl+Win+P`) también se pausa la emisora de fondo, y al reanudar el reproductor principal, esta se reanuda. Si se detiene completamente el reproductor principal, no se considera una pausa, por lo que la emisora de fondo continúa reproduciéndose.

Vuelva a pulsar `Ctrl+Win+Shift+M` en cualquier momento para detener el modo Obligato.

## Grabación

Las grabaciones se guardan de forma predeterminada en `Documentos\freeAudio Recordings\`. El nombre del archivo incluye el nombre de la emisora (o el título de la canción, en modo de grabación de canciones) y la hora de inicio de la grabación. La carpeta de grabaciones se puede cambiar en cualquier momento desde el Menú NVDA → Preferencias → Opciones → freeAudio → **Carpeta de grabaciones**.

El ajuste **Formato de salida de grabación** controla cómo se guardan las grabaciones completadas:

- **Formato de flujo original** escribe el flujo exactamente como se recibió. Por lo tanto, una transmision HLS puede generar un archivo `.ts` .
- **Solo audio, codec original** elimina la capa de vídeo/contenedor sin volver a codificar el audio. Por ejemplo, el audio AAC de una grabación HLS `.ts` normalmente se guarda como `.m4a`, preservando la calidad de la transmisión.
- **MP3** convierte el audio después de grabar usando la velocidad de bits seleccionada. La conversión utiliza el `ffmpeg.exe` incluido con freeAudio y se ejecuta en segundo plano para que NVDA siga respondiendo. Si la conversión falla, se conserva la grabación original.

**Grabación instantánea:** Mientras se reproduce una emisora, pulse una vez `Ctrl+Win+E`. Pulse nuevamente para detener. La reproducción continúa sin interrupción.

**Grabación de la canción (canción actual):** Pulse `Ctrl+Win+E` **dos veces** en sucesión rápida mientras se reproduce una emisora que transmite metadatos ICY. La grabación comienza inmediatamente después de la segunda pulsación — freeAudio espera brevemente por si pulsas una tercera vez — y lleva el nombre del título de la pista actual. Cuando la emisora anuncia la siguiente pista, la grabación se detiene en ese momento y NVDA anuncia el nombre del archivo grabado. Para interrumpirlo antes, pulse `Ctrl+Win+E` dos veces nuevamente. Si la emisora actual no transmite metadatos ICY, la grabación de la canción no está disponible y NVDA te lo notificará.

**Grabación de todas las canciones:** Pulse `Ctrl+Win+E` **tres veces** en sucesión rápida para grabar todas las canciones que reproduzca la emisora hasta que la detengas. freeAudio mantiene una conexión abierta y crea un archivo nuevo con cada cambio de pista, por lo que no se pierde información entre canciones. Cada canción se guarda como un archivo independiente, con el nombre de la pista y la hora de inicio. Al comenzar la grabación, NVDA anuncia que se están grabando todas las canciones y proporciona el título actual. Para detenerla, pulsa `Ctrl+Win+E` dos veces; NVDA indica cuántas canciones se han guardado.

Algunos detalles sobre la grabación de cada canción:

- La primera canción (grabada desde el momento en que pulsaste las teclas) y la última canción (que se corta cuando te detienes) están incompletas, por lo que sus nombres de archivo contienen **(parcial)** — por ejemplo `Artista - Título (parcial) - 2026-10-09 10-15.mp3`.
- Los fragmentos de menos de 15 segundos —como jingles, cortinillas publicitarias o títulos que parpadean entre dos valores— se descartan en lugar de guardarse.
- Requiere que la emisora envíe los títulos de las pistas dentro del propio flujo de audio (metadatos ICY). Las emisoras HLS (`.m3u8`) y los servidores que no envían los títulos de esa manera no se pueden dividir en canciones; NVDA lo indica y no se registra nada.
- Mientras se ejecuta, `Ctrl+Win+I` anuncia la canción que se está grabando en ese momento, no la que tenía al principio.

**Grabación programada:** Abra la pestaña Grabación en el navegador. Seleccione una emisora de sus favoritos, ingrese la hora de inicio en formato HH:MM y la duración en minutos, seleccione uno o más días activos y, luego elige el modo de recurrencia y el modo de grabación:

Un campo **Filtrar** encima de la lista de emisoras le permite limitar la lista de favoritos en tiempo real, para que pueda encontrar rápidamente la emisora que desea programar.

**Días activos:** Marque uno o más días de la semana. En el modo de Solo grabación, se crea una entrada separada para cada día seleccionado, colocada en la próxima ocurrencia de ese día. En el modo de Recurrencia, la grabación se repite únicamente en los días marcados. Si no se selecciona ningún día, la grabación no se restringe a días concretos.

**Modo de recurrencia:**

- **Grabar una vez** — crea una grabación única para cada día seleccionado. Cada entrada se coloca en la próxima ocurrencia de ese día; si la hora de hoy ya pasó, la entrada se traslada automáticamente a la semana siguiente.
- **Repetir semanalmente** — se repite cada semana en los días activos seleccionados hasta que se elimine de la lista de programación.

**Guarde la grabación en:** Para cada grabación programada, puede optar por guardarla en la carpeta de grabaciones predeterminada o en una carpeta personalizada. Utilice el botón **Examinar...** para seleccionar una carpeta de forma interactiva. Si la carpeta elegida deja de estar disponible, la grabación vuelve a la carpeta predeterminada y se le notifica.

**Modo de grabación:**

- **Grabar mientras escuchas** — reproduce y graba simultáneamente a través del BASS backend.
- **Solo grabación** — Graba silenciosamente en segundo plano sin ninguna salida de audio; El motor de grabación se conecta directamente al flujo de  transmisión.

Una vez que se añade una programación, aparece en la lista de abajo. Utilice el botón **Eliminar seleccionado** para eliminar una programación o **Editar seleccionado** para modificar su hora, duración, recurrencia, días activos, modo de grabación o carpeta de salida.

NVDA anuncia cuándo comienza y cuándo termina una grabación. Si NVDA se reinicia mientras hay una grabación programada activa, la grabación se reanuda automáticamente al iniciar.

**Cómo se conectan las grabaciones:** Las grabaciones instantáneas, de canciones y de todas las canciones establecen su propia conexión con la emisora en lugar de copiar lo que estás escuchando. Por lo tanto, una grabación instantánea o de todas las canciones continúa cuando pausas la reproducción o cambias de emisora; sigue reproduciéndose con la emisora en la que comenzó. Si detienes la reproducción con `Ctrl+Win+S` mientras se está grabando, te pedirá confirmación, ya que también finaliza la grabación. La desventaja de una conexión independiente es que una emisora que emite un breve anuncio publicitario para cada nueva conexión puede colocar ese anuncio publicitario al principio del archivo.

**Conservar el búfer de desplazamiento temporal:** además de los modos de grabación anteriores, freeAudio puede guardar el búfer de desplazamiento temporal de una emisora como una grabación normal cuando cambias a otra emisora o detienes la reproducción. Esta opción está desactivada de forma predeterminada — consulta la sección [Guardar el Búfer Al Cambiar de Emisora o Detener](#saving-the-buffer-when-you-switch-station-or-stop).

## Desplazamiento temporal (rebobinar radio en directo)

El desplazamiento temporal permite rebobinar la emisora que estás escuchando, como un DVR o una cinta de casete: pausa el momento, retrocede unos minutos y vuelve al directo cuando quieras. La reproducción no tiene que detenerse: rebobinar y avanzar ocurren al instante en el mismo flujo de audio.

Esta función está **deshabilitada por defecto**. Actívala desde el Menú NVDA → Preferencias → Opciones → freeAudio → **Activar búfer de desplazamiento temporal (rebobinar radio en directo)**, o actívala al instante en cualquier momento con `Ctrl+Win+T`.

> **Nota:** freeAudio ahora conserva en todo momento una pequeña captura en segundo plano de la emisora que se está reproduciendo — no solo cuando esta configuración está habilitada — porque el [Reconocimiento de Música](#music-recognition) depende de este comportamiento de evasión del anuncio publicitario descrito en esta sección. Cuando esta configuración está **deshabilitada**, esta captura en segundo plano se conserva durante aproximadamente 45 segundos y `Ctrl+Win+J`/`Ctrl+Win+K` permanecen no disponibles — solo cambia el tamaño del búfer, no si se ejecuta. Al habilitar la configuración aumenta la misma captura hasta el búfer de rebobinado completo que se describe a continuación.

### Cómo funciona

Una vez habilitado, freeAudio captura continuamente la emisora en reproducción a un búfer local rotativo en segundo plano, independientemente de la reproducción normal. El búfer almacena el audio más reciente, hasta la duración establecida en el ajuste **Duración del búfer de desplazamiento temporal**; el audio más antiguo se descarta automáticamente a medida que llega audio nuevo, de modo que el búfer siempre representa el "pasado reciente" relativo al borde del directo.

- **`Ctrl+Win+J`** — Retroceder 15 segundos. La primera pulsación te lleva de la reproducción en directo a la reproducción con desplazamiento temporal, comenzando 15 segundos detrás del borde del directo. Cada pulsación adicional retrocede 15 segundos más.
- **`Ctrl+Win+K`** — Avanzar 15 segundos en modo desplazamiento temporal. Al alcanzar el borde del directo, la reproducción vuelve automáticamente al stream en directo y NVDA anuncia «Volver al directo»; no necesitas hacer nada más para reanudar la escucha normal.
- **`Ctrl+Win+Alt+J`** / **`Ctrl+Win+Alt+K`** — Las mismas funciones de rebobinado y avance rápido, pero en pasos de 1 segundo en lugar de 15, para realizar ajustes precisos. Consulta la sección [Búsqueda Precisa (1 Segundo)](#fine-seeking-1-second).
- **`Ctrl+Win+T`** — Activa o desactiva toda la función. Desactivarla mientras se está en modo de desplazamiento temporal vuelve inmediatamente al directo y detiene la captura en segundo plano de la emisora actual.

La captura en segundo plano sigue funcionando todo el tiempo que se está en modo de desplazamiento temporal, de modo que el borde del directo sigue avanzando incluso mientras escuchas algo de hace unos minutos, exactamente como un DVR real.

### Habilitación y calentamiento del búfer

El búfer empieza a llenarse tan pronto como una emisora comienza a reproducirse (una vez habilitada la función), o en el momento en que habilitas la función mientras ya escuchas una emisora. Por ello, el retroceso solo es posible una vez que se hayan capturado realmente unos segundos de audio. Si pulsas `Ctrl+Win+J` inmediatamente después de cambiar de emisora, NVDA te avisará de que todavía no hay suficiente audio en el búfer. Espera unos segundos e inténtalo de nuevo.

Cambiar a una emisora diferente siempre reinicia el búfer para la nueva emisora; el audio almacenado de la emisora anterior se descarta, a menos que lo hayas activado [guardar el búfer de desplazamiento temporal](#saving-the-buffer-when-you-switch-station-or-stop).

### Flujos compatibles

El desplazamiento temporal funciona con la misma gama de flujos que freeAudio ya admite:

- Flujos HTTP/HTTPS simples (MP3, AAC, OGG, etc.), incluidos servidores de tipo Shoutcast/Icecast.
- **Flujos HLS (`.m3u8`)** — freeAudio resuelve la lista de reproducción maestra de la emisora, sigue la lista de reproducción de medios y descarga segmentos en segundo plano para mantener el búfer lleno.

En el raro caso de que la lista de reproducción de una emisora no pueda leerse en absoluto (por ejemplo, un manifiesto `.m3u8` roto o inalcanzable), NVDA te indicará que el retroceso no está disponible para esa emisora concreta.

### Guardar el Búfer Al Cambiar de Emisora o Detener

De forma predeterminada, el búfer se elimina cuando abandonas una emisora. Si prefieres conservar su contenido, activa **Guardar el búfer de desplazamiento temporal en la carpeta de grabaciones al cambiar de emisora o detener** en Menú NVDA → Preferencias → Opciones → freeAudio. La opción está **desactivada de forma predeterminada** y solo se puede usar mientras el propio búfer de desplazamiento temporal esté habilitado (de lo contrario, la casilla de verificación aparece atenuada).

Cuando está activada:

- Cada vez que cambias a otra emisora o detienes la reproducción con `Ctrl+Win+S`, freeAudio guarda el búfer de la emisora que abandonas en lugar de eliminarlo. Cambiar de una emisora en directo a un episodio de podcast, un audiolibro o una pista del jukebox también cuenta como un cambio. Una vez que el archivo está listo, NVDA anuncia "Búfer de desplazamiento temporal guardado:" seguido de su nombre.
- El archivo se guarda en tu carpeta de grabaciones (`Documentos\freeAudio Recordings\` de forma predeterminada, o la carpeta establecida en Opciones) y se nombra como una grabación instantánea: el nombre de la emisora y la fecha y hora en que se guardó. Si ya existe un archivo con ese nombre, se añade un número, por ejemplo `(2)`.
- La opción **Formato de salida de grabación** se aplica exactamente igual que en las grabaciones instantáneas: transmisión original, audio extraído o MP3. La conversión se realiza en segundo plano, por lo que el cambio de emisora nunca se retrasa.
- Solo se guarda el audio que aún permanece en el búfer — como máximo la duración establecida en **Duración del búfer de desplazamiento temporal**, ya que el audio más antiguo ya se ha descartado.
- Un búfer que contenga menos de 10 segundos de audio no se guarda, para que cambiar rápidamente entre emisoras no llene tu carpeta de grabaciones con archivos diminutos.

El búfer **no** se guarda cuando la reproducción finaliza sin que lo hayas solicitado — por ejemplo, cuando se pierde definitivamente la conexión con la emisora — o cuando se cierra o reinicia NVDA. Pausar y reanudar, o volver a conectarse a la misma emisora, tampoco lo guarda, ya que en esos casos el búfer continúa.

### Requisitos y limitaciones

- **Requiere el BASS backend**, que freeAudio siempre utiliza para la reproducción (consulta la sección [Reproducción](#playback)).
- La longitud del búfer se establece  en el ajuste **Duración del búfer de desplazamiento temporal** — consulta la sección [Opciones](#settings).
- El búfer es por emisora: cambiar de emisora, detener la reproducción o reiniciar NVDA lo borra y empieza de nuevo, a menos que esté activada la opción [guardar el búfer](#saving-the-buffer-when-you-switch-station-or-stop) (en cuyo caso se conserva al cambiar de emisora o detener la reproducción, pero nunca tras reiniciar NVDA).
- La reproducción con desplazamiento temporal utiliza su propio archivo de búfer local temporal. De forma predeterminada no genera una grabación guardada — activa [guardar el búfer](#saving-the-buffer-when-you-switch-station-or-stop) para conservarlo al cambiar de emisora o detener, o utiliza la grabación instantánea (`Ctrl+Win+E`) para grabar mientras escuchas.

## Temporizador

Abra la pestaña Temporizador en el navegador de emisoras (`Alt+4`). Se pueden añadir dos tipos de temporizador:

Al elegir una emisora para un temporizador de alarma, un campo **Filtrar** encima de la lista de emisoras le permite limitar la lista de favoritos en tiempo real.

**Alarma — iniciar la radio:** Comienza a reproducir automáticamente una emisora seleccionada de sus favoritos a la hora especificada. Elija una emisora e ingrese la hora en formato HH:MM.

**Apagado — detener la radio:** Detiene la reproducción a la hora especificada. Cuando suena el temporizador, el volumen se reduce gradualmente durante 60 segundos antes de que se detenga la reproducción. No es necesaria ninguna selección de emisora; simplemente ingrese la hora.

Para ambos tipos, si la hora ingresada ya pasó, la acción se programa para el día siguiente. Si ya existe un temporizador a la misma hora (independientemente del tipo), no se permite añadir uno nuevo; se informa al usuario del conflicto y se le pide que elimine primero la entrada existente. Los temporizadores pendientes se enumeran en la pestaña; seleccione uno y pulse el botón Eliminar el temporizador seleccionado para cancelarlo.

**Temporizadores recurrentes:** Bajo **Recurrencia**, elige **Repetir semanalmente** en lugar de la opción predeterminada de Solo una vez para que el temporizador se ejecute cada semana en lugar de Solo una vez. Una lista de verificación de **Días activos** luego te permite elegir los días de la semana donde se repetirá; si deja todos los días sin marcar, se repetirá todos los días. Un temporizador recurrente se seguirá  ejecutando según lo programado hasta que lo elimine de la lista de temporizadores pendientes — no se trata de una entrada única que desaparece tras su ejecución.

## Podcasts

freeAudio incluye un reproductor de podcasts con todas las funciones. Puede suscribirse a cualquier fuente de podcast RSS o Atom, explorar episodios, reproducirlos, descargarlos y reanudar la reproducción desde donde la dejó — todo totalmente accesible.

### Accediendo a la Pestaña Podcasts

Abra el navegador de emisoras con `Ctrl+Win+R` y cambia a la pestaña **Podcasts** usando `Ctrl+Tab` o `Alt+6`. La pestaña está organizada en tres áreas principales:

1. **Buscar y añadir** — sección superior para descubrir nuevos podcasts, incluida una lista de vista previa que muestra los episodios de cualquier resultado de búsqueda seleccionado actualmente.
2. **Suscripciones** — lista de tus feeds suscritos.
3. **Episodios** — lista de episodios del feed seleccionado, con controles de reproducción. Una lista de **Marcadores** justo debajo muestra los marcadores del episodio seleccionado — consulta la sección [Marcadores](#bookmarks).

### Añadiendo un Feed de Podcast

Puedes añadir un feed de podcast de dos maneras:

**Por URL:**

- En el campo **Buscar**, pegue la URL completa del feed RSS o Atom (por ejemplo `https://example.com/feed.xml`).
- Pulse Intro.
- freeAudio busca el feed, lo valida y lo añade a tus suscripciones. Si el feed es válido, escuchará una confirmación con el título del feed. Si falla, un mensaje de error explica el motivo.

**Por búsqueda:**

- En el campo **Buscar**, escriba una palabra clave (título del podcast, tema o nombre del host) y pulse Intro.
- freeAudio busca en el directorio de podcasts de iTunes y muestra los podcasts coincidentes en la lista **Resultados de la búsqueda**.
- Al seleccionar un resultado, se obtiene ese feed en segundo plano y se enumeran sus episodios en la lista **Episodios en resultado seleccionado** justo debajo, para que pueda obtener una vista previa de lo que realmente contiene el programa antes de decidir suscribirse — consulta la sección [Vista previa de Episodios Antes de Suscribirse](#previewing-episodes-before-subscribing) más abajo.
- Una vez que esté satisfecho con lo que ve, seleccione el resultado y pulse `Intro`, o abra su menú contextual (tecla Aplicaciones / `Shift+F10`, o haga clic con el botón derecho) y elija **Suscríbete**, para añadirlo a sus suscripciones. El feed se añade  inmediatamente y aparece en su lista de suscripciones. No hay un botón separado para  "Añadir seleccionado desde la búsqueda" — `Intro` o el menú contextual es la única forma de suscribirse desde los resultados de la búsqueda, manteniendo la interfaz limpia.

> **Consejo:** También puedes escribir la URL de un feed directamente en el campo de búsqueda — si parece una URL válida, el complemento intentará añadirla como un feed sin buscar.

**Menú contextual para resultados de búsqueda:** Haga clic derecho en un resultado de búsqueda, o selecciónelo y pulse la tecla Aplicaciones / `Shift+F10`, para abrir un menú con una única acción **Suscríbete**, idéntico al de pulsar `Intro` en el resultado.

### Vista previa de Episodios Antes de Suscribirse

Antes de comprometerte con una suscripción, puedes escuchar los episodios de un podcast directamente desde los resultados de la búsqueda. Siempre que seleccione un podcast en la lista **Resultados de la búsqueda**, freeAudio recupera ese feed y muestra sus episodios (título y fecha de publicación) en la lista **Episodios en resultado seleccionado** que se encuentra debajo.

- Seleccione un episodio en esa lista de vista previa y pulse `Intro`, o abra su menú contextual (tecla Aplicaciones / `Shift+F10`, o haga clic derecho) y elija **Vista previa**, para comenzar a reproducirlo a través del reproductor normal. Todos los controles de reproducción habituales (pausar, volumen, desplazamiento temporal, etc.) funcionan exactamente como lo harían en cualquier otra emisora o episodio.
- Mientras se reproduce uno de los episodios de la lista de vista previa, `←` / `→` permiten avanzar o retroceder y `Shift+←` / `Shift+→` permiten transponer también allí, igual que en la lista de episodios suscritos.
- Mientras se obtiene la vista previa de un episodio, el mismo menú contextual muestra **Detener vista previa** en lugar de **Vista previa** — selecciónelo o pulse `Intro` nuevamente en ese episodio para detenerlo.
- La vista previa no te suscribe a nada; es puramente para escuchar antes de decidir. La lista de vista previa en sí es temporal — se reemplaza tan pronto como selecciona un resultado de búsqueda diferente y no persiste en ningún lugar como lo hacen sus suscripciones reales.

### Administrar Suscripciones

Una vez que haya añadido algunos feeds, aparecerán en la lista **Suscripciones**. Cada entrada muestra el título del feed y la cantidad de episodios disponibles.

- **Seleccione un feed** para ver sus episodios en la lista inferior. El cuadro de texto de solo lectura **Detalles del feed** debajo de la lista de suscripciones muestra el título del feed, el autor, la descripción, el número de episodios y la URL.
- **Actualizar un feed** — selecciónelo y pulse el botón **Actualizar Feed** (disponible a través del menú contextual, ver más abajo) para obtener los últimos episodios. Todos los feeds también se actualizan automáticamente en segundo plano cuando abres la pestaña Podcasts, por lo que normalmente ves los episodios más recientes sin intervención manual.
- **Eliminar un feed** — selecciónelo y pulse `Suprimir` o use el menú contextual para eliminarlo de sus suscripciones. Se le pedirá confirmación antes de la eliminación.

**Menú contextual para feeds:** Haga clic con el botón derecho en un feed o selecciónelo y pulse la tecla Aplicaciones / `Shift+F10`, para abrir un menú con:

- **Actualizar Feed** — busca nuevos episodios ahora.
- **Guardar perfil de audio para este podcast** / **Borrar perfil de audio** — consulta la sección [Perfil de Audio del Podcast](#podcast-audio-profile).
- **Eliminar Feed** — elimina la suscripción.
- **Copiar URL del feed** — copia la URL del feed al portapapeles.

### Explorar y Reproducir Episodios

Seleccione un feed en la lista de suscripciones; sus episodios aparecen en la lista **Episodios** debajo. Cada episodio muestra:

- Su número de episodio (1 = el episodio más antiguo del feed, contando hasta el más nuevo).
- Su fecha de publicación (si está disponible).
- Su título.
- Un prefijo **"Escuchado"** si el episodio se ha reproducido por completo.
- Un sufijo de duración, ya sea la duración total (si nunca se jugó) o el progreso transcurrido/total (si se jugó parcialmente).

**Reproducción:**

- Seleccione un episodio y pulse `Intro` o `Espacio` para comenzar a reproducirlo. Si un episodio se reprodujo parcialmente antes, se reanuda desde donde lo dejó.
- La fila *no* se actualiza mientras se reproduce el episodio —esto es intencional, por lo que NVDA no vuelve a anunciar repetidamente la fila mientras estás sentado en ella. Su indicador "Escuchado" y su duración se actualizan inmediatamente en el momento en que pausas el episodio o termina de reproducirse, por lo que la visualización siempre es precisa justo cuando importa; simplemente no avanza segundo a segundo durante la reproducción.
- Utilice `F3` / `F4` en la pestaña Podcasts para saltar al episodio anterior/siguiente y reproducirlo inmediatamente. También puedes usar `←` / `→` mientras la lista de episodios está enfocada, o `Ctrl+←` / `Ctrl+→` en cualquier lugar de la pestaña Podcasts — ambos funcionan de manera idéntica.
- Utilice `Shift+F3` / `Shift+F4` para moverse entre feeds  sin reproducir episodios.
- Pulse `Espacio` mientras se reproduce un episodio para pausar o reanudar la reproducción.

**Reanudación de la reproducción:** freeAudio guarda tu posición en cada episodio del podcast automáticamente — inmediatamente cada vez que haces una pausa o finaliza el episodio, y cada 15 segundos en segundo plano mientras sigues escuchando, por lo que un bloqueo o un reinicio inesperado no perderá mucho progreso. Si detiene o pausa la reproducción y regresa más tarde, el episodio se reanuda desde la posición guardada. Si reproduce el episodio hasta el final (dentro de los últimos 3 segundos), se marca como "Escuchado" y no se reanudará — la próxima vez comienza desde el principio y el prefijo "Escuchado" aparece en la lista.

**Menú contextual para episodios:** Haga clic con el botón derecho en un episodio o selecciónelo y pulse la tecla Aplicaciones / `Shift+F10`, para abrir un menú con:

- **Reproducir episodio** — inicia la reproducción.
- **Descargar episodio** — descarga el archivo del episodio a tu carpeta de grabaciones.
- **Guardar perfil de audio para este podcast** / **Borrar perfil de audio** — las mismas órdenes que el menú contextual del propio feed, incluidos aquí para mayor comodidad, para que no tengas que volver a la lista de suscripciones. Siguen guardando un único perfil para todo el podcast, no uno aparte para este episodio — consulta la sección [Perfil de Audio del Podcast](#podcast-audio-profile).
- **Copiar URL del episodio** — copia la URL del audio directo al portapapeles.

### Descargando Episodios

Seleccione un episodio y haga clic en el botón **Descargar episodio** (o use el menú contextual). El episodio se descarga a su carpeta de grabaciones (`Documentos\freeAudio Recordings\` por defecto). El nombre del archivo se basa en el título del episodio y la extensión del archivo detectado (`.mp3`, `.m4a`, `.ogg`, etc.). NVDA anuncia cuándo comienza y finaliza la descarga. Si el archivo ya existe, se le informa y se omite la descarga.

### Filtrado de Episodios

Encima de la lista de episodios hay un campo  **Filtrar**. A medida que escribe, la lista de episodios se filtra en tiempo real para mostrar episodios cuyo título contiene el texto escrito, o cuyo número de episodio coincide exactamente con él — por lo que al escribir  `47` salta directamente al episodio 47 incluso si "47" no aparece en ninguna parte de su título. NVDA anuncia el número de episodios coincidentes después de cada cambio. Pulse la flecha `Abajo` desde el campo Filtrar para mover el foco directamente a la lista filtrada.

### Detalles de Reproducción del Podcast

Los episodios de podcast se reproducen utilizando el **BASS backend** (el mismo motor que se utiliza para los flujos de radio y, a partir de esta versión, el único sistema de reproducción que usa freeAudio). Debido a que los episodios se descargan progresivamente y se pueden buscar, puedes usar los atajos del desplazamiento temporal: rebobinar/avanzar (`Ctrl+Win+J`/`Ctrl+Win+K`) mientras reproduces un podcast para buscar dentro del episodio. La posición se guarda automáticamente para que puedas retomarla más tarde.

**Búsqueda escalonada:** A diferencia del rebobinado fijo de 15 segundos de la radio en directo, la búsqueda dentro de un podcast o audiolibro se adapta a la forma en que pulses la tecla, de modo que puedes hacer una pequeña corrección o saltar mucho sin pulsaciones repetidas:

- **Mantener pulsada la tecla** (repetición automática) retrocede o avanza en pasos de **5 segundos** por repetición — el mismo pequeño paso que utiliza el atajo en los archivos.
- **Una pulsación deliberada** busca **12 segundos**.
- **Dos pulsaciones** en rápida sucesión busca **1 minuto**.
- **Tres o más pulsaciones** busca **5 minutos**; las pulsaciones adicionales en la misma ráfaga no provocan una escalada mayor.

Se mantiene pulsado un instante antes de realizar la búsqueda, por si acaso se produce otra pulsación; solo se realiza una búsqueda por secuencia de pulsaciones, cuyo tamaño depende del número total de pulsaciones, no de la suma de las pulsaciones individuales. Tras la búsqueda, NVDA anuncia la posición transcurrida/restante del episodio, en lugar de simplemente indicar "X segundos hacia adelante/atrás".

### Búsqueda Precisa (1 Segundo)

Para pequeñas correcciones, como repetir una palabra que te perdiste, freeAudio cuenta con dos comandos que siempre avanzan exactamente **1 segundo**, independientemente de cómo los pulses:

- **`Ctrl+Win+Alt+J`** — retrocede 1 segundo, desde cualquier lugar de Windows.
- **`Ctrl+Win+Alt+K`** — avanza 1 segundo, desde cualquier lugar de Windows.
- **`Alt+←`** / **`Alt+→`** — los mismos dos comandos dentro del Navegador de emisoras, en cualquier pestaña.

En un episodio de podcast, una parte del audiolibro o una pista del jukebox funcionan exactamente igual que los comandos de búsqueda normales, solo que con un paso de 1 segundo: anuncia la posición resultante transcurrida/restante, y en una carpeta del audiolibro o del jukebox los límites de las partes y pistas se comportan como se describe para `Ctrl+Win+J` / `Ctrl+Win+K` (una búsqueda hacia adelante más allá del final pasa a la siguiente parte o pista; un rebobinado más allá del inicio primero se detiene en 0:00 y solo un segundo rebobinado dentro de 10 segundos regresa a la parte o pista anterior).

En una emisora de radio en directo, se mueven 1 segundo en el búfer de desplazamiento temporal. Al igual que con `Ctrl+Win+J`, el búfer debe estar habilitado en las opciones, y el primer rebobinado cambia de reproducción en directo a reproducción con desplazamiento temporal. Un avance rápido que se detiene aproximadamente a 2 segundos del borde en directo regresa al directo y anuncia "Volver al directo".

**Velocidad de reproducción:** Puede ajustar la velocidad de reproducción de los episodios del podcast, audiolibros y pistas del jukebox usando `Ctrl+Win+Shift+K` (más rápido) y `Ctrl+Win+Shift+J` (más lento). La velocidad cambia por incrementos de 0.1x, desde 0.5x hasta 2.0x, con la altura preservada.

**Transposición (cambio de tono):** Independientemente de la velocidad de reproducción, puede cambiar el tono de un episodio de podcast, audiolibro o pista del jukebox hacia arriba o hacia abajo con `Shift+Win+K` / `Shift+Win+J` — consulta la sección [Transposición (Cambio de Tono)](#transpose-pitch-shift).

**Reanudar efecto de sonido:** Siempre que un episodio se reanuda desde una posición guardada, freeAudio reproduce brevemente un suave efecto de sonido de carga de casete en un canal separado mientras regresa a la ubicación guardada, en lugar de dejar que el audio del episodio se reproduzca audiblemente desde 0:00 mientras tanto. Esto es independiente del ajuste de la **Transición de cambio de emisora** — ese ajuste solo afecta al cambio entre emisoras de radio en directo, y no la reanudación de podcasts o audiolibros.

### Ir al Tiempo

Para saltar directamente a una posición conocida en lugar de avanzar o retroceder por pasos con las teclas de búsqueda, pulsa **`Ctrl+Win+G`** mientras esté cargado un episodio de podcast, una parte del audiolibro o una pista del jukebox. Se abrirá un pequeño cuadro de diálogo **Ir al tiempo** con la posición actual rellenada y seleccionada, para que puedas escribir directamente encima.

- Escribe el tiempo como `H:MM:SS`, `M:SS` o simplemente en segundos — por ejemplo `1:02:03`, `23:45` o `90`. El primer número puede ser mayor que 59, por lo que `90:00` significa noventa minutos, lo cual resulta muy útil para audiolibros largos.
- Cuando se conoce la duración del archivo, esta se muestra en el cuadro de diálogo. Si lo que has escrito no se puede interpretar, o coincide con el final del archivo o lo sobrepasa, el cuadro de diálogo explica el motivo y permanece abierto con tu texto aún en el campo para que puedas corregirlo.
- Pulsa `Intro` para saltar, o `Escape` para salir sin moverte. A continuación, NVDA anunciará el tiempo transcurrido y restante resultante, igual que tras cualquier otra búsqueda.
- El botón **Ir al inicio** (`Alt+S`) salta directamente al principio del archivo actual sin necesidad de escribir un tiempo.
- La reproducción sigue en curso mientras el cuadro de diálogo está abierto. El salto va exactamente al tiempo que hayas escrito, sin importar cuánto haya avanzado la reproducción mientras tanto.
- A diferencia de las teclas de búsqueda, `Ctrl+Win+G` nunca pasa a la parte del audiolibro o pista del jukebox anterior o siguiente — siempre permanece dentro del archivo actual. La nueva posición se recuerda para reanudar la reproducción, como en cualquier otra búsqueda.
- En una emisora de radio en directo, o cuando no se está reproduciendo nada, NVDA indica que  Ir al tiempo solo está disponible para podcasts, audiolibros y archivos del jukebox.

### Perfil de Audio del Podcast

Haga clic con el botón derecho en un podcast de la Lista de suscripciones, o haga clic con el botón derecho en cualquiera de sus episodios y elija **Guardar perfil de audio para este podcast** para guardar el volumen actual, efectos, ganancias EQ y/o velocidad de reproducción como un perfil vinculado a ese podcast. Cada vez que se reproduce un episodio de ese podcast, la configuración guardada se aplica automáticamente, anulando los valores predeterminados globales. Dado que el comando está disponible tanto en el menú contextual del feed como en el menú contextual del episodio, puedes acceder a él sin tener que volver a la lista de suscripciones — en cualquier caso, siempre guarda un perfil para todo el podcast, no uno separado para cada episodio.

Un cuadro de diálogo con 15 opciones te permite elegir exactamente qué guardar:

- **Solo volumen**
- **Solo efectos**
- **Volumen y efectos**
- **Volumen y velocidad de reproducción**
- **Efectos y velocidad de reproducción**
- **Solo velocidad de reproducción**
- **Volumen, efectos y velocidad de reproducción**
- **Solo transposición de tono**
- **Volumen y transposición de tono**
- **Efectos y transposición de tono**
- **Velocidad de reproducción y transposición de tono**
- **Volumen, efectos y transposición de tono**
- **Volumen, velocidad de reproducción y transposición de tono**
- **Efectos, velocidad de reproducción y transposición de tono**
- **Volumen, efectos, velocidad de reproducción y transposición de tono**

Solo los elementos que elijas se escribirán en el perfil; lo que se omita conservará lo que ya estaba guardado para ello. Por ejemplo, al elegir **Solo velocidad de reproducción** en un podcast que ya tiene un perfil de volumen/efectos guardado, solo se actualiza la velocidad y el resto permanece sin cambios.

**Borrar perfil de audio** elimina el perfil guardado del podcast, desde cualquiera de los menús contextuales. Solo está habilitado cuando el podcast tiene un perfil guardado.

### Almacenamiento de Datos del Podcast

Tus suscripciones se almacenan en `freeAudio_podcasts.json` en la carpeta de configuración de usuario de NVDA. Las posiciones de los episodios se almacenan por separado en `podcast_positions.json` en la misma ubicación. Ambos archivos son JSON simples y se puede realizar una copia de seguridad o transferirlos a otra computadora.

## Audiolibros (GETEM, LibriVox, Project Gutenberg y Internet Archive)

freeAudio incluye un reproductor de audiolibros que busca, reproduce y descarga libros de cuatro fuentes:

- **[GETEM](https://getem.boun.edu.tr/)** — la biblioteca digital dirigida por el Centro Universitario Boğaziçi para personas con discapacidad visual. Se requiere una membresía gratuita para transmitir o descargar el audio de un libro (la navegación no requiere membresía gratuita) — consulta la sección [Iniciar Sesión](#signing-in) más abajo.
- **[LibriVox](https://librivox.org/)** — el proyecto de audiolibros de dominio público leídos por voluntarios. No se necesita ninguna cuenta ni inicio de sesión; todo su catálogo, incluidos los propios archivos de audio, es de dominio público y de libre acceso.
- **Project Gutenberg Colección Abierta de Audiolibros** — audiolibros de dominio público narrados por humanos y por computadora alojados en [archive.org](https://archive.org/), complemento de la biblioteca de textos del Project Gutenberg. Al igual que LibriVox, no se necesita ninguna cuenta ni inicio de sesión.
- **Internet Archive** — audiolibros subidos a [archive.org](https://archive.org/) y etiquetados como "audiobook" o "podcast" que aún no están cubiertos por LibriVox o Project Gutenberg. Esto incorpora audiolibros en otros idiomas, incluidos en turco. No se necesita cuenta ni inicio de sesión. Son subidas realizadas por personas individuales, por lo que el grado de integridad de las partes y los detalles de un libro puede variar de un elemento a otro.

Los resultados de las cuatro fuentes aparecen juntos en una única lista combinada de **Resultados de la búsqueda** y en una única lista combinada de **Biblioteca** — no hay ninguna pestaña o menú desplegable separado para cambiar entre ellos. La fuente de cada libro (GETEM, LibriVox, Project Gutenberg o Internet Archive) se muestra como una etiqueta junto a su título y en sus detalles, para que siempre sepas cuál estás viendo. Puedes buscar, previsualizar, añadir, reproducir y descargar libros de cualquier fuente exactamente igual; reproducir obras divididas en partes con reanudación automática entre ellas; y descargar libros para escucharlos sin conexión — todo ello con total accesibilidad.

Cualquier fuente se puede desactivar desde el **Menú NVDA → Preferencias → Opciones → freeAudio** con la lista de verificación **Fuentes de audiolibros**, si solo quieres buscar en algunas de ellas. Las cuatro están habilitadas por defecto.

> **Nota:** Para escuchar un audiolibro de GETEM se requiere una membresía gratuita de GETEM. Navegar por el catálogo de GETEM no requiere una cuenta, pero resolver y reproducir el audio de un libro de GETEM sí — consulta la sección [Iniciar Sesión](#signing-in) abajo. Los libros de LibriVox, Project Gutenberg y Internet Archive nunca requieren una cuenta.

### Acceso a la Pestaña Audiolibros

Abra el navegador de emisoras con `Ctrl+Win+R` y cambie a la pestaña  **Audiolibros** usando `Ctrl+Tab` o `Alt+7`. La pestaña tiene tres áreas principales:

1. **Buscar** — un campo de texto para buscar en todos los catálogos habilitados a la vez, con una lista de resultados que aparece una vez que se ejecuta la búsqueda.
2. **Biblioteca** — la lista de libros que ha añadido de cualquier fuente, donde puede reproducirlos, descargarlos y administrarlos. Una lista de **Marcadores** justo debajo muestra los marcadores del libro seleccionado — consulta la sección [Marcadores](#bookmarks).
3. **Detalles** — un cuadro de solo lectura que muestra la fuente, el título, autor, narrador, editorial, formato, número de partes, descripción y URL del catálogo del libro seleccionado, en cualquier lista.

### Iniciar Sesión

GETEM requiere ser miembro registrado para reproducir en streaming o descargar el audio real de un libro, aunque el catálogo en sí se puede buscar libremente. Ingresa tu nombre de usuario y contraseña de GETEM una vez en  **Menú NVDA → Preferencias → Opciones → freeAudio**; se almacenan cifrados en el disco (a través de la API de protección de datos de Windows, vinculados a su cuenta de usuario de Windows) y luego se reutilizan automáticamente. Si intenta reproducir o descargar un libro GETEM antes de ingresar las credenciales, freeAudio le indica que las agregue primero  en las Opciones.

LibriVox, Project Gutenberg y el Internet Archive no requiere ningún paso de inicio de sesión: sus resultados y audios se pueden buscar, previsualizar, reproducir y descargar inmediatamente, sin necesidad de introducir credenciales.

### Búsqueda de Audiolibros

Escriba un término de búsqueda en el campo de búsqueda y pulse `Intro`. freeAudio busca en las fuentes que estén habilitadas en los ajustes y combina los resultados en una sola lista:

- **GETEM** permite realizar búsquedas simultáneas por título, autor, narrador, tema y editorial, ya que su formulario de búsqueda interno solo permite combinar todos estos criterios. Únicamente se muestran las obras disponibles en formato de audio (narración humana o computarizada, audiodescripción, radionovelas, audiolibros DAISY, etc.); los documentos en braille, letra grande y otros formatos que no sean de audio se excluyen automáticamente.
- **LibriVox** permite realizar búsquedas por título o autor/lector en su catálogo de dominio público.
- **Project Gutenberg** permite realizar búsquedas por título o autor en la Colección Abierta de Audiolibros en archive.org.
- **Internet Archive** permite realizar búsquedas por título o autor entre los elementos de audio etiquetados como "audiobook" o "podcast" en archive.org. Los títulos de LibriVox y Project Gutenberg se excluyen de estos resultados para que ningún libro aparezca dos veces.

Las búsquedas en LibriVox, Project Gutenberg y Internet Archive prueban primero tus palabras exactas. Solo si no encuentran nada recurren a una coincidencia más flexible: un título como "Moonstone, The" también se prueba como "The Moonstone", un autor escrito como "Doyle, Arthur Conan" también se prueba como "Arthur Conan Doyle", se ignoran los títulos honoríficos y la puntuación, y finalmente se busca cada palabra por separado tanto en el título como en el autor.

Al pegar la URL de la página de catálogo/detalles de un libro directamente en el campo de búsqueda (una página de catálogo de GETEM o una página de "detalles" de archive.org para un título de LibriVox, Project Gutenberg o Internet Archive) permite encontrar este libro directamente en lugar de realizar una búsqueda por palabras clave.

NVDA anuncia cuántos audiolibros se encontraron en total.

Al seleccionar un resultado, se muestran sus detalles — autor, narrador, editor, formato y recuento de partes — en el cuadro de detalles debajo.

**Vista previa:** Seleccione un resultado y  pulse `Espacio`, o abra su menú contextual (tecla Aplicaciones / `Shift+F10`, o haga clic derecho) y elija **Vista previa**, para comenzar a reproducirlo desde su primera parte sin añadirlo a su biblioteca. Mientras se obtiene la vista previa de un libro, el mismo menú contextual muestra **Detener vista previa** en su lugar — selecciónelo o pulse `Espacio` nuevamente para detenerlo. La vista previa de un libro no guarda su posición de escucha, ya que solo se realiza un seguimiento de los libros que ya están en su biblioteca.

**Añadir a su biblioteca:** Seleccione un resultado y  pulse `Intro`, o use su menú contextual y elija **Añadir a la biblioteca**, para  añadirlo. freeAudio te dice si el libro ya está ahí.

### Tu Biblioteca

Los libros que ha añadido aparecen en la lista **Biblioteca**, mostrando el título, el autor y el formato. Al seleccionar uno se muestran sus detalles debajo.

- Pulse `Intro` o `Espacio` para reproducir el libro seleccionado. Si no se carga nada, `Espacio` lo inicia; si ya se está reproduciendo algo, `Espacio` lo pausa en cambio, coincide con el resto del reproductor.
- Utilice `F3` / `F4` en la pestaña Audiolibros para pasar al **libro** anterior/siguiente de su biblioteca y comenzar a reproducirlo. `Ctrl+←` / `Ctrl+→` hacen lo mismo mientras la lista de bibliotecas está enfocada.
- Utilice `Shift+F3` / `Shift+F4` para moverse entre **partes** del libro que se reproduce actualmente — al revés de la pestaña Podcasts, donde F3/F4 se mueve entre episodios y Shift+F3/F4 se mueve entre feeds. Esto se debe a que un libro es una sola entrada de biblioteca incluso cuando tiene varias partes, por lo que la navegación más detallada por "partes" se encuentra aquí en las teclas modificadas por Shift.
- Con el Navegador de emisoras cerrado, `Ctrl+Win+F3` / `Ctrl+Win+F4` (Libro anterior / siguiente) y `Ctrl+Win+Shift+F3` / `Ctrl+Win+Shift+F4` (parte anterior / siguiente) hacen lo mismo — consulta la sección [Saltar Elementos Con El Navegador De Emisoras Cerrado](#skipping-items-with-the-station-browser-closed).

**Menú contextual para entradas de la biblioteca:** Haga clic con el botón derecho en un libro o selecciónelo y pulse la tecla Aplicaciones / `Shift+F10`, para abrir un menú con:

- **Reproducir medios** — comienza a reproducir, igual que `Intro`.
- **Descargar libro** — descarga cada parte del libro; consulta la sección [Descarga de Audiolibros](#downloading-audio-books) más abajo.
- **Copiar la URL** — copia la URL de la página del catálogo del libro al portapapeles (la página del catálogo GETEM para un libro GETEM, o la página de detalles de archive.org para un libro LibriVox, un libro del Project Gutenberg o un libro Internet Archive).
- **Guardar perfil de audio para este libro** / **Borrar perfil de audio** — consulta la sección [Perfil de audio del Audiolibro](#audio-book-audio-profile) más abajo.
- **Eliminar de la biblioteca** — elimina el libro de tu biblioteca.

También puedes marcar varios libros a la vez y eliminarlos todos juntos — consulta la sección [Marcado y Eliminación de Varios Elementos](#marking-and-removing-multiple-items) bajo la sección Favoritos.

### Reproducción y Reanudación

Un trabajo de varias partes se trata como un elemento único en el reproductor, no como una fila por parte — de la misma manera que un episodio de podcast es un elemento único independientemente de cómo se entregue. freeAudio recuerda qué parte escuchaste por última vez y la reanuda automáticamente la próxima vez que reproduzcas ese libro, incluso después de reiniciar NVDA.

Cuando termina una parte, freeAudio inicia automáticamente la siguiente parte del mismo libro — no es necesario seleccionarla manualmente. Esto sucede incluso si la ventana del Navegador de emisoras está cerrada en ese momento; la parte "Ahora está sonando" aparecerá en la lista de la biblioteca y se resincronizará automáticamente la próxima vez que se abra la ventana.

La reproducción se transmite a través de un pequeño relé local en lugar de descargar primero la parte completa, por lo que la escucha comienza tan pronto como llegan los primeros bytes — el mismo comportamiento de inicio inmediato que utilizan los podcasts. Todos los controles habituales del reproductor (pausa, volumen, desplazamiento temporal , velocidad de reproducción, transposición, dispositivo de salida, etc.) funcionan en un audiolibro exactamente como lo harían en una emisora o episodio de podcast.

Al igual que con los podcasts, al reanudar un libro desde su posición guardada se reproduce un breve efecto de sonido de carga de casete mientras freeAudio busca la posición guardada — consulta la nota **Reanudar efecto de sonido** en la sección [Detalles de Reproducción del Podcast](#podcast-playback-details).

### Perfil de audio del Audiolibro

Haz clic con el botón derecho en un libro de tu lista de la biblioteca y elige **Guardar perfil de audio para este libro** para guardar el volumen actual, efectos, ganancias EQ y/o velocidad de reproducción como un perfil vinculado a ese libro. Cada vez que se reproduce el libro (o cualquiera de sus partes), la configuración guardada se aplica automáticamente, anulando los valores predeterminados globales. Esto funciona exactamente igual que el [Perfil de Audio del Podcast](#podcast-audio-profile) arriba, incluyendo el mismo conjunto de opciones de guardado (volumen, efectos y/o velocidad de reproducción, en cualquier combinación) y el mismo comportamiento de actualización parcial.

**Borrar perfil de audio** eimina el perfil guardado del libro; solo se habilita cuando el libro tiene un perfil guardado.

### Descarga de Audiolibros

Seleccione un libro en su biblioteca y elija **Descargar libro** en su menú contextual para guardar cada parte en su propia carpeta (que lleva el nombre del libro) dentro de su carpeta de grabaciones (`Documentos\freeAudio Recordings\` por defecto). Los archivos están numerados para que las partes siempre vuelvan a ordenarse en orden de escucha, independientemente de cómo las llame  en GETEM. NVDA anuncia cuántas partes se guardaron una vez finalizada la descarga; Si una  parte falla, el último error se informa junto con el recuento.

### Atajos de Teclado Directos para Audiolibros

Cada libro de tu biblioteca de audiolibros —ya sea de GETEM, LibriVox, Project Gutenberg o el Internet Archive — está registrada como un script independiente en el cuadro de diálogo Gestos de Entrada de NVDA, dentro de la categoría **Audiolibros freeAudio**, al igual que en [Atajos de Teclado Directos para Emisoras Favoritas](#direct-keyboard-shortcuts-for-favourite-stations) y [Atajos de Teclado Directos para Entradas del Jukebox](#direct-keyboard-shortcuts-for-jukebox-entries). Puedes asignar cualquier atajo de teclado a cualquier libro y pulsarlo desde cualquier lugar — sin necesidad de abrir primero la ventana del navegador. No se asigna ningún atajo por defecto.

Para asignar un atajo:

1. Abre el Menú NVDA → Preferencias → Gestos de Entrada.
2. Expande la categoría **Audiolibros freeAudio**.
3. Busca el libro por título (cada entrada se llama "*título* atajo de reproducción"), selecciónalo y pulsa **Añadir**.
4. Pulsa la combinación de teclas deseada y confirma.

El atajo inicia el libro de inmediato, reanudando en la última parte que escuchó; la posición dentro de esa parte se restaura de la misma manera que cuando se reproduce el libro desde la lista de la biblioteca. Si aún no se ha obtenido la lista de partes del libro, NVDA dice "Cargando *título*" y la reproducción comienza tan pronto como esté lista (un libro de GETEM necesita sus datos de inicio de sesión guardados — consulta la sección [Iniciar Sesión](#signing-in)). Cuando termina una parte, la siguiente comienza automáticamente, con o sin el Navegador de emisoras abierto.

Al añadir o eliminar un audiolibro de la biblioteca, la categoría **Audiolibros freeAudio** se actualiza inmediatamente — no es necesario volver a abrir el cuadro de diálogo Gestos de entrada para que el cambio se muestre una vez que lo abra de nuevo. Si se elimina un libro, su entrada desaparece y NVDA borra automáticamente cualquier atajo asignado; si un atajo obsoleto sigue activándose, NVDA dice que el audiolibro ya no se encuentra en la biblioteca.

### Almacenamiento de Datos de Audiolibros

Cada fuente conserva su propio archivo de biblioteca, aunque se muestren combinados en la pestaña Audiolibros. Tu biblioteca GETEM (libros añadidos y su progreso de escucha) se almacena en `freeAudio_getem_library.json`, su biblioteca LibriVox se almacena por separado en `freeAudio_librivox_library.json`, su biblioteca del Project Gutenberg se almacena por separado en `freeAudio_gutenberg_library.json` y su biblioteca Internet Archive se almacena por separado en `freeAudio_archive_audiobooks_library.json` — los cuatro en la carpeta de configuración de usuario de NVDA. Sus credenciales GETEM cifradas se almacenan por separado en `freeAudio_getem_credentials.bin` en la misma ubicación, y solo pueden ser descifradas por la misma cuenta de usuario de Windows que las guardó. LibriVox, Project Gutenberg y el Internet Archive no tienen archivo de credenciales, ya que ninguno de ellos requiere una cuenta.

## Jukebox Local

La pestaña **Jukebox** de freeAudio te ofrece dos maneras de reproducir archivos de audio que ya están en tu computadora: buscar archivos por nombre en todas las unidades conectadas o crear una biblioteca personal de archivos y carpetas. Todo lo que reproduzcas desde aquí se gestionará igual que un podcast o un audiolibro — reanudación automática, rebobinado/avance rápido por niveles, velocidad de reproducción, transposición de tono y perfiles de audio por elemento funcionan exactamente igual.

### Accediendo a la Pestaña Jukebox

Abra el navegador de emisoras con `Ctrl+Win+R` y cambia a la pestaña **Jukebox** con `Ctrl+Tab` o `Alt+8`, o ábrela directamente desde cualquier lugar con el atajo global `Ctrl+Win+U`. La pestaña está organizada en tres áreas principales:

1. **Buscar en dispositivos** — un campo de texto que busca archivos de audio en todas las unidades conectadas localmente y listas para usar cuyo nombre contenga el texto escrito. Pulsa `Intro` para iniciar la búsqueda.
2. **Resultados de la búsqueda** — una lista que aparece una vez realizada la búsqueda, mostrando los archivos coincidentes. Permanece oculta hasta entonces, para que la pestaña se mantenga despejada cuando no haya nada que buscar.
3. **Jukebox y Pistas** — la lista permanente de elementos que has añadido, seguida de la lista de pistas de la entrada seleccionada (para una entrada de archivo, solo ese archivo; para una entrada de carpeta, cada archivo de audio encontrado en su interior). Una lista de **Marcadores** sigue a la lista de Pistas y muestra los marcadores de la pista seleccionada — consulta la sección [Marcadores](#bookmarks).

Los botones **Añadir un archivo…**, **Añadir una carpeta…**, **Eliminar**, **Exportar jukebox…** y **Importar jukebox…** se encuentran en la parte inferior de la pestaña.

### Buscando Archivos en Dispositivos

Escribe cualquier parte del nombre de un archivo en el campo **Buscar en dispositivos** y pulsa `Intro`. freeAudio busca en todas las unidades conectadas localmente — discos duros, unidades USB, tarjetas de memoria, unidades de red mapeadas — buscando archivos de audio (`.mp3`, `.wav`, `.ogg`, `.flac`, `.m4a`, `.m4b`, `.aac`, `.wma`, `.opus`, y varios más) cuyo nombre contenga el texto de búsqueda. La búsqueda se ejecuta en segundo plano, por lo que NVDA sigue funcionando sin problemas. Las unidades de red se omiten de forma predeterminada, ya que buscar en un recurso compartido de red puede convertir una búsqueda de un segundo en una que dure minutos o se bloquee si no se puede acceder al recurso compartido. Para incluirlas, active **Incluir unidades de red al buscar en el jukebox** en las opciones.

Una búsqueda en un disco grande puede tardar un rato. Aproximadamente cada 10 segundos, NVDA anuncia que la búsqueda sigue en curso y cuántos archivos se han comprobado hasta el momento. Cada resultado muestra el nombre del archivo seguido de la carpeta en la que se encuentra, por ejemplo `song.mp3 – D:\Music\Album`.

- **Espacio** en un resultado de búsqueda para previsualizarlo — e iniciar la reproducción con el reproductor normal. Vuelve a pulsar **Espacio** en el mismo archivo para detener la previsualización.
- **Intro** en un resultado de búsqueda para añadirlo a tu jukebox.
- El menú contextual (Tecla Aplicaciones / `Shift+F10`, o clic derecho) ofrece las mismas dos acciones: **Vista previa** / **Detener vista previa** y **Añadir al Jukebox**.
- Al iniciar una nueva búsqueda, se cancela cualquier búsqueda en curso, por lo que una búsqueda lenta en un disco grande nunca retrasa una nueva.

### Creando Tu Jukebox

La lista del Jukebox es tu biblioteca personal permanente. Se pueden añadir dos tipos de elementos:

- **Añadir un archivo…** — abre un selector de archivos que te permite añadir uno o más archivos de audio individuales. Todos los archivos seleccionados se añaden a la vez.
- **Añadir una carpeta…** — abre un selector de carpetas que te permite seleccionar varias carpetas a la vez. Cada archivo de audio que se encuentre dentro de la carpeta seleccionada, incluyendo sus subcarpetas, Se trata como una de las **pistas** de esa carpeta. Cada carpeta se añade como una entrada individual en tu lista del Jukebox; los archivos que contiene se muestran en la lista de pistas cuando se selecciona la carpeta. Una vez que se cierra el selector, NVDA anuncia cuántas carpetas se han añadido.
- **Eliminar** — elimina la entrada seleccionada actualmente de tu Jukebox. Eliminar una entrada de carpeta no elimina ningún archivo del disco o dispositivo; simplemente olvida la carpeta. También puedes marcar varias entradas a la vez y eliminarlas todas juntas — consulta la sección [Marcado y Eliminación de Varios Elementos](#marking-and-removing-multiple-items) bajo la sección Favoritos.

Tu lista del Jukebox se guarda automáticamente, por lo que se conserva incluso después de reiniciar NVDA. El contenido de las carpetas se escanea bajo demanda y se almacena en caché, por lo que añadir una carpeta es instantáneo, incluso para colecciones muy grandes — el escaneo completo se realiza la primera vez que seleccionas esa carpeta. Si añades archivos a una carpeta fuera de freeAudio, usa el elemento **Volver a escanear la carpeta** en el menú contextual de la carpeta para que se incluyan.

### Añadiendo Elementos desde el Explorador de Windows

Otros dos comandos, disponibles únicamente cuando un archivo o carpeta está enfocada en la lista de archivos del Explorador de Windows (la lista Detalles/Iconos, no la barra de direcciones, la vista en árbol de carpetas, la cinta de opciones ni el cuadro de búsqueda), permiten omitir por completo los cuadros de diálogo Añadir un archivo…/Añadir una carpeta… mencionados anteriormente:

- **Reproducir el archivo enfocado con freeAudio** — reproduce directamente el archivo de audio resaltado, sin necesidad de que esté ya en tu lista del Jukebox. Solo funciona con archivos; si lo usas en una carpeta, te indica que añadas la carpeta al Jukebox.
- **Añadir el elemento enfocado al jukebox freeAudio** — añade el archivo o carpeta resaltado a tu lista del Jukebox, exactamente como si hubieras usado **Añadir un archivo…** o **Añadir una carpeta…** mencionados anteriormente.

Ninguno de estos comandos tiene una tecla predeterminada asignada. Asigne una desde el menú NVDA → Preferencias → Gestos de Entrada → freeAudio **mientras se encuentra enfocado dentro de una ventana del Explorador de archivos**.

### Reproduciendo desde el Jukebox

- **Intro** en una entrada del Jukebox para reproducirla directamente: si se trata de una entrada de archivo, el archivo en sí; para una entrada de carpeta, la carpeta se reproduce en orden, comenzando por la pista seleccionada en la lista de pistas o, si no hay ninguna seleccionada, por la última pista reproducida (la primera pista si nunca se ha reproducido). Cuando termina una pista, la siguiente comienza automáticamente.
- **Espacio** en una entrada del Jukebox para pausar la reproducción si hay algo reproduciéndose; de lo contrario, reproduce la entrada enfocada.
- **Intro** o **Espacio** en la lista de pistas para reproducir la pista enfocada. **Espacio** pausa primero si ya hay algo reproduciéndose. Una pista iniciada de esta manera se reproduce automáticamente y no continúa con la siguiente pista cuando termina; utilice `F3` / `F4` o reproduzca la entrada de la carpeta directamente para una reproducción continua.
- **F3 / F4** en la pestaña Jukebox para cambiar de pista dentro de la entrada seleccionada actualmente y reproducir inmediatamente. En una entrada de carpeta, la pista se reproduce como parte de la carpeta, por lo que las siguientes pistas se reproducirán automáticamente cuando termine.
- **Shift+F3 / Shift+F4** para cambiar entre las entradas de la lista del Jukebox (archivos y carpetas), de forma similar a como estas teclas se mueven entre los feeds en la pestaña Podcasts.
- **Ctrl+← / Ctrl+→** mientras la lista de entradas o pistas está enfocada realiza la misma función que F3/F4 en la lista de pistas — pista anterior/siguiente, con continuación automática en una carpeta.
- Con el Navegador de emisoras cerrado, `Ctrl+Win+F3` / `Ctrl+Win+F4` (pista anterior / siguiente) y `Ctrl+Win+Shift+F3` / `Ctrl+Win+Shift+F4` (entrada anterior / siguiente) hacen lo mismo — consulta la sección [Saltar Elementos Con El Navegador De Emisoras Cerrado](#skipping-items-with-the-station-browser-closed).

### Detalles de Reproducción del Jukebox

Cada pista reproducida desde el Jukebox recibe el tratamiento completo de los medios locales:

- **Reanudar:** freeAudio recuerda tu posición en cada pista , la guarda al pausarla y periódicamente durante la reproducción, y reanuda la reproducción desde ese punto cuando la reproduces de nuevo — incluso después de reiniciar NVDA.
- **Pista siguiente automática:** cuando una pista de una carpeta termina de reproducirse, la siguiente pista de esa carpeta comienza automáticamente, si el Navegador de emisoras está abierto o no, y continúa haciéndolo después de saltar pistas con `F3` / `F4` o `Ctrl+Win+F3` / `Ctrl+Win+F4`. Cuando termina la última pista, se borra la posición guardada de la carpeta y la reproducción se reanudará desde la primera pista en la siguiente escucha. Si se pulsa manualmente siguiente en la última pista, esta posición no se restablecerá.
- **Búsqueda por niveles:** `Ctrl+Win+J` / `Ctrl+Win+K` permite buscar dentro de la pista con la misma escala  de pulsación/mantener pulsado que los podcasts y audiolibros — mantén pulsado para 5 segundos por repetición, una pulsación para 12 segundos, dos pulsaciones para 1 minuto, tres o más pulsaciones para 5 minutos. `Ctrl+Win+Alt+J` / `Ctrl+Win+Alt+K` busca exactamente 1 segundo — consulta la sección [Búsqueda Precisa (1 Segundo)](#fine-seeking-1-second).
- **Ir al tiempo:** `Ctrl+Win+G` solicita un tiempo (`H:MM:SS`, `M:SS` o segundos) y salta directamente a él dentro de la pista actual — consulta la sección [Ir al Tiempo](#go-to-time).
- **Velocidad de reproducción:** `Ctrl+Win+Shift+J` / `Ctrl+Win+Shift+K` ajusta la velocidad en pasos de 0.1x desde 0.5x hasta 2.0x, conservando el tono.
- **Transposición:** `Shift+Win+J` / `Shift+Win+K` cambia el tono sin modificar la velocidad — consulta la sección [Transposición (Cambio de Tono)](#transpose-pitch-shift).


> **Nota:** El búfer de desplazamiento temporal (utilizado para rebobinar la radio en directo) **no** se inicia para las pistas del Jukebox — estas ya son archivos locales con capacidad de búsqueda, por lo que una captura en segundo plano no tiene sentido y solo consumiría espacio en disco. El rebobinado y el avance rápido siguen funcionando porque actúan directamente sobre el archivo que se está reproduciendo.

### Renombrar las Entradas del Jukebox

Seleccione **Renombrar…** en el menú contextual de una entrada del Jukebox ((Tecla Aplicaciones / `Shift+F10`) para asignarle un nombre personalizado. Este nombre personalizado reemplaza el nombre del archivo o carpeta en la lista  del Jukebox y se escribe en la línea `#EXTINF` al exportar la entrada a M3U (consulta la sección [Exportar e Importar la Biblioteca del Jukebox](#exporting-and-importing-the-jukebox-library) más abajo). Deje el campo vacío para eliminar el nombre personalizado y volver al nombre original del archivo o carpeta.

### Reordenar el Jukebox en Grupos

Las entradas del Jukebox pueden pertenecer a un grupo, que se muestra con el sufijo "— Grupo" después del nombre de la entrada en la lista, igual que en [Reordenar Favoritos en Grupos](#organising-favourites-into-groups):

- Marque una o más entradas con el `.` (consulta la sección [Marcado y Eliminación de Varios Elementos](#marking-and-removing-multiple-items) más arriba), luego seleccione **Asignar al grupo…** en el menú contextual e ingrese el nombre del grupo. Deje el campo vacío para eliminar las entradas marcadas de su grupo en su lugar. Si no hay nada marcado, el comando se aplicará a la entrada seleccionada actualmente.
- El campo Filtrar encima de la lista del Jukebox también compara con los nombres de los grupos, igual que con los Favoritos.

### Reordenar el Jukebox

Con una entrada seleccionada en la lista del Jukebox, pulse la `coma` para entrar en modo de desplazamiento — escuchará un pitido. Navegue hasta la posición de destino con las teclas de flecha, luego pulse la  `coma` nuevamente. La entrada se coloca en la posición elegida y la nueva organización queda inmediatamente registrada. Al pulsar la `coma` nuevamente en la misma posición se cancela el desplazamiento.

### Exportar e Importar la Biblioteca del Jukebox

La pestaña Jukebox incluye dos botones para hacer copias de seguridad y restaurar tu biblioteca, en la parte inferior de la pestaña:

**Exportar jukebox…** — guarda toda tu lista Jukebox en un archivo. Un cuadro de diálogo te permite elegir entre dos formatos:

- **JSON** (`.json`) — una copia de seguridad completa que conserva la ruta, el nombre personalizado, el grupo y el perfil de audio guardado de cada entrada. Recomendado para restaurar tu biblioteca más adelante o moverla a otro equipo.
- **Lista de reproducción M3U** (`.m3u`) — un formato más ligero compatible con la mayoría de los reproductores multimedia, que muestra la ruta de cada entrada con su nombre personalizado (si lo tiene) en la línea `#EXTINF` anterior. Los grupos y los perfiles de audio no se incluyen en el formato M3U, por lo que restaurar desde este formato conlleva la pérdida de ese detalle.

**Importar jukebox…** — carga las entradas desde un archivo JSON o M3U exportado previamente. Después de seleccionar el archivo, se te pregunta cómo añadir las entradas:

- **Sí (Fusionar)** — añade las entradas importadas a tu biblioteca existente sin eliminar  ninguna entrada actual. Las entradas cuya ruta coincida con una que ya esté en tu biblioteca no se añadirán dos veces.
- **No (Reemplazar)** — borra completamente tu lista actual del Jukebox y la reemplaza con el contenido del archivo importado.
- **Cancelar** — regresa al navegador sin realizar ningún cambio.

### Atajos de Teclado Directos para Entradas del Jukebox

Cada entrada de tu lista Jukebox está registrada como un script independiente en el cuadro de diálogo Gestos de Entrada de NVDA, dentro de la categoría **Jukebox freeAudio**, al igual que en [Atajos de Teclado Directos para Emisoras Favoritas](#direct-keyboard-shortcuts-for-favourite-stations). Puedes asignar cualquier atajo de teclado a cualquier entrada y pulsarlo desde cualquier lugar — sin necesidad de abrir primero la ventana del navegador.

Para asignar un atajo:

1. Abre el Menú NVDA → Preferencias → Gestos de Entrada.
2. Expande la categoría **Jukebox freeAudio**.
3. Busca la entrada por nombre, selecciónala y pulsa **Añadir**.
4. Pulsa la combinación de teclas deseada y confirma.

El atajo inicia la entrada de inmediato — para un archivo, el archivo en sí; para una entrada de carpeta, la pista donde se dejó la carpeta por última vez (su primera pista si nunca se ha reproducido), después de lo cual las siguientes pistas se reproducen automáticamente, incluso si el Navegador de emisoras está cerrado. Si posteriormente eliminas la entrada de tu Jukebox, su entrada desaparece de la categoría y NVDA borra automáticamente cualquier  atajo asignado. Cuando se añade una nueva entrada, aparece en la categoría al instante — no es necesario volver a abrir el cuadro de diálogo Gestos de Entrada.

## Marcadores

Los marcadores le permiten marcar un punto en una **parte del audiolibro**, un **episodio de podcast** o una **pista del jukebox** y volver a él más tarde. No están disponibles para las emisoras de radio en directo, ya que estas no tienen una posición fija a la que regresar.

### Añadiendo un Marcador

- Pulse **`Ctrl+Win+F12`** desde cualquier lugar en Windows, o **`F12`** mientras el Navegador de emisoras esté activo, para añadir un marcador en la posición de reproducción actual.
- NVDA anuncia el nombre y la posición del marcador, por ejemplo "Marcador añadido: Marcador 2, 12:30".
- Si no se está reproduciendo nada, o una emisora de radio en directo se está reproduciendo, freeAudio te lo indica y no se añade ningún marcador.

El nombre predeterminado de un marcador es su **posición ordinal** entre los marcadores del elemento, del más antiguo al más reciente: "Marcador 1", "Marcador 2", etc. Como el número sigue a la posición en el elemento, al añadir un marcador anterior se renumeran los posteriores que aún conservan el nombre predeterminado. Los marcadores que hayas renombrado mantienen su nombre original.

### La Lista de Marcadores

Cada una de las pestañas de Podcasts, Audiolibros y Jukebox tiene una lista de **Marcadores** justo al lado del elemento al que pertenece:

- **Podcasts** — directamente debajo de la lista de Episodios, muestra los marcadores del episodio seleccionado.
- **Audiolibros** — directamente debajo de la lista de la Biblioteca, muestra los marcadores de cada parte del libro seleccionado. Cuando un libro tiene varias partes, cada fila comienza con el título de la parte.
- **Jukebox** — directamente debajo de la lista de Pistas, muestra los marcadores de la pista seleccionada.

Cada fila muestra el nombre y la posición del marcador. Se añade un marcador de **[texto]** o **[nota de voz]** cuando el marcador contiene una nota de texto o de voz, y **(marcado)** cuando lo has marcado con el `.`. La lista sigue la selección superior y también se actualiza al añadir un marcador con `Ctrl+Win+F12` mientras la ventana está abierta.

Mientras una lista de marcadores tiene el foco, las teclas de reproducción de la pestaña superior también funciona allí: `←` / `→` para buscar, `Shift+←` / `Shift+→` para transponer, `Re Pág` / `Av Pág` para cambiar la velocidad de reproducción, `Ctrl+←` / `Ctrl+→` para cambiar al episodio, libro o pista anterior o siguiente, y `Alt+←` / `Alt+→` para buscar por 1 segundo.

| Tecla | Acción |
|---|---|
| `.` | Marca o desmarca el marcador enfocado. Consulta la sección [Marcado y Eliminación de Varios Elementos](#marking-and-removing-multiple-items). |
| `Intro` | Reproduce desde el marcador enfocado. |
| `Espacio` | Pausa si se está reproduciendo algo; de lo contrario, reproduce desde el marcador enfocado. |
| `Suprimir` | Elimina todos los marcadores marcados, o el enfocado si no hay ninguno marcado. Primero aparece un cuadro de diálogo de confirmación. |
| Tecla Aplicaciones / `Shift+F10` | Abre el menú contextual del marcador. |

### Menú Contextual del Marcador

- **Reproducir desde el marcador** — si el elemento ya está cargado, la reproducción salta al marcador; de lo contrario, el elemento comienza a reproducirse desde esa posición.
- **Renombrar…** — asigna un nombre personalizado al marcador. Deja el campo vacío para volver al nombre predeterminado.
- **Eliminar seleccionado** — elimina los marcadores marcados, o el enfocado si no hay ninguno marcado.
- **Añadir o editar texto…** — abre un campo de varias líneas para una nota de texto. Déjalo vacío para eliminar el texto.
- **Añadir nota de voz…** — abre un cuadro de diálogo que comienza a grabar con el micrófono predeterminado en cuanto aparece. Pulse **Detener y Guardar** para adjuntar la grabación al marcador o **Cancelar** para descartarla. Al añadir una nueva nota de voz, se reemplaza la anterior.
- **Borrar notas** — elimina tanto la nota de texto como la nota de voz del marcador enfocado. Solo se activa cuando el marcador tiene una nota.
- **Repetir entre marcadores marcados** — consulta más abajo. Se activa cuando hay al menos dos marcadores marcados.
- **Detener la repetición** — desactiva el modo de repetición. Se activa mientras la repetición está activa.
- **Guardar fragmento entre marcadores marcados** — guarda la sección entre los marcadores marcados como un archivo de audio — consulta la sección [Guardar la Sección Entre Marcadores como un Fragmento de Audio](#saving-the-section-between-bookmarks-as-an-audio-excerpt). Se activa cuando se han marcado al menos dos marcadores.

### Qué Sucede Cuando la Reproducción Llega a un Marcador

Durante la reproducción normal, cuando la posición llega a un marcador, freeAudio reproduce **dos pitidos cortos**. Si el marcador no tiene ninguna nota, la reproducción continúa.

Si el marcador contiene una nota de texto o de voz, la reproducción se **pausa**, El texto es leído por el sintetizador actual de NVDA y se reproduce la nota de voz, y luego la reproducción se **reanuda donde se interrumpió**. Si detiene la reproducción o inicia otra cosa mientras se reproduce la nota, la reproducción no se reanuda.

Los marcadores se detectan durante la reproducción normal. Buscar o saltar a otro marcador no lo activa.

### Repetición de la Sección Entre Marcadores

Marque dos o más marcadores del **mismo elemento** con el `.`, y, luego elige **Repetir entre marcadores marcados**. La reproducción salta al primer marcador marcado y se reproduce en bucle entre el primero y el último marcador marcado, y NVDA anuncia las dos posiciones. Esto resulta útil para repasar un pasaje difícil de seguir, una frase para aprender un idioma o una pieza de música que estés practicando. Elige **Detener la repetición** para volver a la reproducción normal. La repetición no se guarda entre sesiones, y si empieza a reproducirse un elemento diferente, el intervalo de repetición se ignora y se descarta después de unos 20 segundos.

### Guardar la Sección Entre Marcadores como un Fragmento de Audio

Marque dos o más marcadores del **mismo elemento** con el `.`, y, luego elige **Guardar fragmento entre marcadores marcados** desde el menú contextual del marcador. Corta exactamente la sección que el modo de repetición se repetiría — desde el más antiguo hasta el más reciente marcador marcado — y lo guarda como un archivo de audio. No existe un atajo de teclado para ello; solo está disponible en el menú contextual. El elemento no necesita estar reproduciéndose.

- **Dónde se guarda:** en su carpeta de grabaciones (la establecida en las opciones de freeAudio, o `Documentos\freeAudio Recordings` de forma predeterminada), dentro de una nueva subcarpeta con el nombre del medio: el título del episodio para un podcast, el título del libro para un audiolibro, o el nombre del archivo para una pista del jukebox. Los caracteres que Windows no permite en los nombres se reemplazan, y la carpeta se crea si no existe.
- **Nombre del archivo:** los nombres del primer y último marcador marcado seguidos de las dos posiciones, por ejemplo `Marcador 1 - Marcador 2 (1.23-4.56).mp3`. Las posiciones usan puntos en lugar de dos puntos porque Windows no permite el uso de dos puntos en los nombres de archivo. Para un libro con varias partes, el título de la parte se coloca al principio. Nunca se sobrescribe un archivo existente; en su lugar, se añade un número como `(2)`.
- **Formato:** el fragmento conserva el formato original del elemento (un MP3 sigue siendo un MP3, un M4A sigue siendo un M4A) y se corta sin recodificar, por lo que no hay pérdida de calidad. Debido a esto, los puntos de corte recaen en la trama de audio más cercana, lo que puede estar a una fracción de segundo de las posiciones exactas de los marcadores.
- **De dónde proviene el audio:** una pista del jukebox se corta desde su archivo. Un episodio de podcast o una parte de un audiolibro que ya haya descargado se corta desde el archivo descargado; de lo contrario, se lee desde su dirección web. Las partes de GETEM requieren su sesión iniciada, por lo que primero se descargan en un archivo temporal que luego se vuelve a eliminar. Si falla la lectura desde la dirección web, freeAudio recurre a descargar primero el elemento completo.
- **Anuncios:** NVDA dice "Guardando fragmento…" cuando comienza y "Fragmento guardado: *nombre del archivo*" cuando termina. El guardado se ejecuta en segundo plano, por lo que puede seguir escuchando o trabajando; los elementos largos leídos desde la web pueden tardar un poco. Si la misma sección ya se está guardando, el comando se lo indica en lugar de iniciar una segunda copia.
- **Requisitos:** para guardar fragmentos se utiliza ffmpeg, que viene incluido con freeAudio. Si no se puede encontrar, NVDA lo indica; la configuración de la **ruta de ffmpeg.exe** puede indicar a freeAudio una copia diferente. Si los marcadores marcados tienen menos de medio segundo de separación, no se guarda nada.

### Almacenamiento de Datos del Marcador

Los marcadores se almacenan en `freeAudio_bookmarks.json` en la carpeta de configuración de usuario de NVDA, y las notas de voz se almacenan como archivos `.wav` en la carpeta `freeAudio_bookmark_audio` contigua. Ambos se pueden respaldar o transferir a otra computadora. Al eliminar un marcador, también se elimina su archivo de nota de voz. Todos los marcadores y notas de voz se pueden eliminar a la vez  con el elemento **Marcadores** del cuadro de diálogo de limpieza — consulta la sección [Limpieza: Restablecer las Opciones y Eliminar los Datos Guardados](#clean-up-reset-settings-and-delete-saved-data).

Cada marcador pertenece a la tecla de reanudación del elemento — la URL del episodio, la URL del catálogo estable de la parte del audiolibro o la ruta del archivo de la pista del jukebox. Por lo tanto, un archivo del jukebox que se mueve o se renombra fuera de freeAudio se trata como un elemento diferente y no muestra sus marcadores anteriores.

## Transposición (Cambio de Tono)

La transposición cambia el **tono** de lo que se está reproduciendo, tanto hacia arriba como hacia abajo, sin modificar su **velocidad** — es lo contrario del "efecto de chirrido" que se obtiene al acelerar una pista. Resulta útil para ajustar el registro natural de un narrador en particular, transponer música a una tonalidad más agradable,o simplemente ajustar una grabación para que suene más cómoda.

La transposición está disponible para **podcasts**, **audiolibros** y **pistas  del jukebox** — los mismos "local, búsqueda, medios con capacidad de tempo" a los que ya se aplican los atajos de velocidad de reproducción. No está disponible para emisoras de radio en directo, ya que no tienen un tono fijo que se pueda modificar.

- **`Shift+Win+K`** — Sube el tono de un paso.
- **`Shift+Win+J`** — Baja el tono de un paso.

Cada paso equivale a **un octavo de tono completo** — es decir, **0.25 semitonos** (un tono completo son  2 semitonos, por lo que  8 pasos forman un tono completo, y 48 pasos forman una octava). El rango es de **−12.00 a +12.00 semitonos**, es decir, una octava completa hacia arriba o hacia abajo. NVDA anuncia el nuevo valor después de cada paso, por ejemplo, "**+1.25 semitonos**"; al volver a 0.0 se anuncia "**Tono normal**".

La transposición se recuerda en todas las pistas, de la misma manera que se recuerda la velocidad de reproducción: configurarla una vez mientras se reproduce una pista significa que la siguiente pista con capacidad de tempo que reproduzcas comenzará con el mismo cambio, a menos que el perfil de audio guardado de esa pista lo anule. Reproducir una pista sin un valor de transposición guardado restablece el cambio hacia atrás a 0.0 (Tono normal), al igual que la misma regla que ya se aplica a la velocidad.

## Canciones favoritas

Cuando la opción **Guardar las canciones favoritas en un archivo de texto** está activado, la información de la pista se copia al portapapeles pulsando tres veces `Ctrl+Win+I` también se añade línea por línea a `Documentos\freeAudio Recordings\likedSongs.txt`.

En las emisoras que transmiten metadatos ICY, el título de la pista y el artista se guardan directamente. En las emisoras sin metadatos ICY, el resultado del reconocimiento de Shazam se guarda en el mismo archivo; ambas fuentes comparten la misma lista. El archivo se crea automáticamente si no existe; cada entrada se añade al final del archivo y las entradas anteriores nunca se eliminan.

## Pestaña de Canciones favoritas

La pestaña **Canciones favoritas** en el navegador de emisoras muestra todas las pistas guardadas en `likedSongs.txt`. La lista se recarga automáticamente desde el archivo cada vez que se abre la pestaña. Haga clic derecho en una canción, o selecciónela y pulse la tecla Aplicaciones / `Shift+F10`, para abrir un menú contextual con las mismas acciones que se describen a continuación.

Un campo **Filtrar** encima de la lista permite limitar las pistas mostradas en tiempo real. Escribe cualquier parte del título de una canción o nombre del artista y la lista se actualiza instantáneamente a cada pulsación. NVDA anuncia el número de resultados coincidentes tras cada cambio. Pulsa la flecha `Abajo` desde el campo Filtrar para mover el foco directamente a la lista.

Seleccionar una pista de la lista permite las siguientes acciones:

- **Reproducir en Spotify:** Intenta abrir la aplicación de escritorio de Spotify directamente. Si la aplicación no está instalada, vuelve al sitio web de Spotify y automáticamente comienza a reproducir el primer resultado.
- **Reproducir en YouTube (`Alt+O`):** Busca en YouTube la pista seleccionada y abre los resultados en el navegador predeterminado.
- **Mostrar letra:** Obtiene y muestra la letra de la pista seleccionada. Las letras se obtienen de [lrclib.net](https://lrclib.net) (gratuito, sin cuenta requerida). Se anuncia un breve mensaje "Obteniendo letra…" mientras la búsqueda se ejecuta en segundo plano. Si se encuentran letras, se abren en un cuadro de diálogo de solo lectura donde puedes leerlas con NVDA y copiarlas al portapapeles. Si no se encuentran letras, NVDA lo anuncia. El botón se desactiva temporalmente mientras se realiza una búsqueda para evitar solicitudes duplicadas.
- **Eliminar (`Alt+M`):** Elimina la pista seleccionada de `likedSongs.txt` y  actualiza la lista. La tecla `Suprimir` también activa este botón cuando la lista está enfocada. También puedes marcar varias canciones a la vez y eliminarlas todas juntas — consulta la sección [Marcado y Eliminación de Varios Elementos](#marking-and-removing-multiple-items) bajo la sección Favoritos.
- **Refrescar (`Alt+E`):** Vuelve a cargar la lista desde el archivo.

Los botones Spotify, YouTube, Mostrar letra y Eliminar sólo se activan cuando se selecciona una pista real en la lista.

### Servicio de letras

freeAudio usa [lrclib.net](https://lrclib.net) para obtener letras — una base de datos gratuita y abierta que no requiere clave de API ni cuenta. El proceso de búsqueda analiza la cadena de pista almacenada en `likedSongs.txt` y prueba consultas progresivamente más amplias hasta encontrar letras:

1. Coincidencia exacta con el nombre completo del artista y el título limpio (los sufijos de ruido como "Remastered", "Live" o etiquetas de año se eliminan antes de buscar).
2. Coincidencia exacta con el nombre completo del artista y el título original (si la limpieza lo cambió).
3. Coincidencia exacta con solo el primer nombre de artista y el título limpio (para cadenas de múltiples artistas como "Artista A & Artista B").
4. Búsqueda difusa con el primer nombre de artista y el título limpio.
5. Búsqueda difusa con la cadena de pista sin procesar como último recurso.

Cuando hay letras en texto plano disponibles, se muestran tal cual. Cuando solo hay letras LRC sincronizadas por tiempo, se eliminan las marcas de tiempo y se muestra el texto plano. Las pistas instrumentales se reportan como no encontradas.

## Opciones

Las siguientes opciones se pueden configurar desde el Menú NVDA → Preferencias → Opciones → freeAudio:

| Opción | Descripción |
|---|---|
| Voz de cambio de pista | Elige si los cambios de pista anunciados automáticamente se verbalizan usando el sintetizador NVDA o una voz SAPI5 seleccionada. |
| Voz SAPI5 | Cuando **Voz de cambio de pista** está configurada en SAPI5, selecciona qué voz SAPI5 instalada se utiliza para anunciar los cambios de pista. La lista se rellena en segundo plano a partir de las voces instaladas en el sistema. |
| Dispositivo de salida de audio | Establece el dispositivo de salida de audio para la reproducción de la radio. La lista incluye todos los dispositivos del sistema BASS-compatible más una opción "valor predeterminado del sistema". Los cambios se aplican inmediatamente después de guardarlos; Si el dispositivo seleccionado se desconecta, el complemento vuelve automáticamente al valor predeterminado del sistema y anuncia el cambio. |
| Modo de actualización del dispositivo de audio | Controla cómo freeAudio actualiza los números de dispositivos de salida de BASS. El modo **Confiable** (predeterminado) analiza los dispositivos en vivo y rastrea los cambios de Bluetooth/USB con mayor precisión, pero puede hacer que los cambios del dispositivo sean un poco más lentos. El modo **Rápido** utiliza la lista actual de dispositivos de BASS y es más rápido, pero los números de dispositivos pueden permanecer obsoletos hasta que se reinicie el BASS o NVDA. |
| Volumen | Establece el volumen cuando se inicia el complemento (0–100). Los cambios realizados durante la reproducción con `Ctrl+Win+↑` puede aumentar el volumen hasta 200, pero el volumen inicial guardado aquí está limitado a 100. |
| Efectos de audio | Establece qué efectos (Coro, Compresión, Distorsión, Eco, Flanger, Gargle, Reverberación, Raro y los tres refuerzos de EQ) están activos cuando se inicia NVDA o una emisora comienza a reproducirse. Se pueden marcar varios efectos a la vez, igual que en la lista de Efectos del navegador de emisoras. |
| Ganancia de EQ (Bass / Treble / Vocal) | Establece el nivel de ganancia en dB para cada banda de EQ (−15 a +15). Estos valores se aplican cuando el efecto EQ correspondiente está activo y se guardan globalmente. Las reemplazos por emisora se pueden almacenar utilizando el botón **Guardar perfil de audio** en la pestaña Favoritos. |
| Transición de cambio de emisora | Controla el comportamiento de transición al conmutar entre las **emisoras de radio en directo**. **Corte instantáneo** (por defecto) detiene la emisora anterior justo antes de que comience la nueva. **Fundido encadenado corto (1 segundo)** y **Fundido encadenado normal (2 segundos)** inicia inmediatamente la nueva emisora sin interrupción, luego desaparece gradualmente la emisora anterior en segundo plano una vez confirmado el nuevo flujo activo. **Efecto de sonido de sintonización de emisora** detiene la emisora anterior inmediatamente y reproduce un efecto de sonido de sintonizador de emisora antes de que comience la nueva. No tiene ningún efecto ni impacto en el rendimiento cuando se establece en Corte instantáneo. No se aplica a podcasts ni audiolibros — su reanudación siempre reproduce un breve efecto de sonido de casete, independientemente de este ajuste; consulta la sección [Detalles de Reproducción del Podcast](#podcast-playback-details). |
| Reanudar la última emisora al iniciar NVDA | Cuando está habilitado, la última emisora escuchada se reinicia automáticamente cada vez que se inicia NVDA. |
| Anunciar automáticamente los cambios de pista (metadatos ICY) | Cuando está habilitado, NVDA lee automáticamente el nombre de la nueva pista cada vez que cambia en una emisora que transmite metadatos ICY. La primera canción también se anuncia inmediatamente al cambiar a una nueva emisora. Deshabilitado por defecto. |
| Silenciar notificaciones | Cuando está habilitado, NVDA no anuncia cambios de emisora, cambios de estado de reproducción (reproducir, pausar, detener) o eventos de grabación (iniciado, detenido, terminado). Mensajes de error, comentarios sobre favoritos, resultados de reconocimiento de música y notificaciones de las actualizaciones no se ven afectadas. También se puede activar sobre la marcha mediante un gesto de entrada no asignado. Deshabilitado por defecto. |
| Mostrar los mensajes de freeAudio en la pantalla braille | Cuando está habilitado, freeAudio también envía sus notificaciones directamente en la pantalla braille. Esto es útil para títulos de pistas, cambios de emisora, estado de reproducción y cambios de volumen. Deshabilitado por defecto. |
| Activar búfer de desplazamiento temporal (rebobinar radio en directo) | Activa o desactiva los controles de rebobinado (`Ctrl+Win+J`/`Ctrl+Win+K`) y aumenta la captura en segundo plano de ~45 segundos hasta la **Duración del búfer de desplazamiento temporal**. Una pequeña captura en segundo plano de la emisora en reproducción siempre se ejecuta, incluso cuando está deshabilitada — consulta la nota en la sección **Desplazamiento temporal (rebobinar radio en directo)** a continuación. También se puede alternar al instante con `Ctrl+Win+T`. Deshabilitado por defecto — consulta la sección **Desplazamiento temporal (rebobinar radio en directo)** a continuación para obtener más detalles. No tiene ningún efecto sobre los podcasts ni los audiolibros. |
| Duración del búfer de desplazamiento temporal | Establece la duración máxima del búfer de rebobinado. Las opciones van desde 10 minutos hasta 5 horas. Los búferes más largos consumen más espacio temporal en el disco. |
| Guardar el búfer de desplazamiento temporal en la carpeta de grabaciones al cambiar de emisora o detener | Cuando está activada, el búfer de desplazamiento temporal de la emisora que abandonas se guarda en tu carpeta de grabaciones, nombrado como una grabación instantánea y utilizando el **Formato de salida de grabación**, en lugar de eliminarse. Se aplica al cambiar de emisora o detener la reproducción con `Ctrl+Win+S`, y solo está disponible mientras el búfer de desplazamiento temporal esté habilitado. Los búferes de menos de 10 segundos no se guardan. Desactivada de forma predeterminada  — consulta la sección [Guardar el Búfer Al Cambiar de Emisora o Detener](#saving-the-buffer-when-you-switch-station-or-stop). |
| Guardar las canciones favoritas en un archivo de texto | Cuando está habilitado, la información de la pista se copia al portapapeles pulsando `Ctrl+Win+I` tres veces y también se añade a `Documentos\freeAudio Recordings\likedSongs.txt`. Si no hay metadatos ICY disponibles, el resultado del reconocimiento de Shazam se guarda en el mismo archivo. Deshabilitado por defecto. |
| Cuando Ctrl+Win+P se pulsa sin reproducción activa | Determina qué sucede cuando se pulsa este atajo y no hay nada  en reproducción: iniciar la última emisora o abrir la lista de favoritos. |
| Cuando Ctrl+Win+P se pulsa dos veces | Selecciona lo que sucede cuando se pulsa el atajo dos veces en sucesión rápida: no hacer nada, abrir la lista de favoritos, abrir la pestaña de grabación o abrir la pestaña del temporizador. Cuando "No hacer nada" es seleccionado, la primera pulsación responde instantáneamente sin demora. |
| Cuando Ctrl+Win+P se pulsa tres veces | Selecciona lo que sucede cuando se pulsa el atajo tres veces en sucesión rápida: no hacer nada, abrir la lista de favoritos, abrir búsqueda de emisoras, abrir la pestaña de grabación o abrir la pestaña del temporizador. |
| Buscar actualizaciones automáticamente al iniciar | Cuando está habilitado, una verificación de actualización en segundo plano se ejecuta cada vez que se inicia NVDA; se le notificará si se encuentra una nueva versión. Cuando está deshabilitado, los controles automáticos se detienen pero los controles manuales permanecen disponibles. |
| Buscar actualizaciones ahora | Un botón que comprueba si hay una nueva versión inmediatamente, incluso cuando las comprobaciones automáticas están desactivadas. Mientras se ejecuta la comprobación, el botón muestra "Comprobación...". |
| Ruta ffmpeg.exe | Ruta de acceso al ffmpeg.exe usado para el reconocimiento de música y para guardar fragmentos de audio entre los marcadores. Si se deja vacío, un ffmpeg.exe en la carpeta del complementos se usa automáticamente. |
| Carpeta de grabaciones | Establece la carpeta donde se guardan los archivos grabados. Si se deja en blanco, la ubicación predeterminada `Documentos\freeAudio Recordings\` se utiliza. Un botón Explorar carpeta le permite seleccionar la carpeta de forma interactiva. Los cambios entran en vigor inmediatamente después de guardarlos. |
| Módulos | Una lista de verificación de las partes opcionales de freeAudio: **Podcasts**, **Audiolibros** y **Jukebox**. Las tres están habilitadas por defecto. Al desmarcar una, se elimina su pestaña del Navegador de emisoras y sus comandos del diálogo de Gestos de Entrada de NVDA, sin borrar nada de lo que hayas guardado allí (suscripciones, biblioteca, lista del Jukebox); al marcarla de nuevo, todo vuelve a aparecer. Los cambios se aplican la próxima vez que se abra el Navegador de emisoras. |
| Incluir unidades de red al buscar en el jukebox | Cuando está habilitada, **Buscar en dispositivos** del Jukebox también escanea las unidades de red. Está deshabilitada de forma predeterminada, ya que la búsqueda en un recurso compartido de red puede tardar minutos o bloquearse si no se puede acceder al recurso compartido. |
| Fuentes de audiolibros | Una lista de verificación para seleccionar qué fuentes de audiolibros (**GETEM**, **LibriVox**, **Project Gutenberg**, **Internet Archive**) se buscan y se muestran en la pestaña Audiolibros. Las cuatro están habilitadas por defecto. Al desmarcar una fuente, sus libros se ocultan de los resultados de búsqueda combinados y de la lista de la biblioteca sin eliminar nada de lo que ya hayas añadido desde ella — consulta la sección [Audiolibros (GETEM, LibriVox, Project Gutenberg y Internet Archive)](#audio-books-getem-librivox-and-internet-archive). |
| Nombre de usuario de GETEM / Contraseña de GETEM | Sus credenciales de membresía de audiolibros [GETEM](https://getem.boun.edu.tr/), necesarias para escuchar o descargar el audio de un libro — consulta la sección [Iniciar sesión](#signing-in). Almacenadas cifradas en disco a través de la API de protección de datos de Windows, vinculadas a su cuenta de usuario de Windows; nunca se almacenan como texto sin formato. Si deja ambos campos vacíos y guarda, se eliminarán las credenciales almacenadas. LibriVox y el Project Gutenberg no requieren cuenta y no tienen un campo equivalente. |
| Formato de salida de grabación | Conserva el flujo original, extrae el audio sin cambiar su codec o convierte grabaciones completas a MP3. El valor predeterminado es el formato de flujo original. |
| Velocidad de bits de grabación de MP3 | Establece la velocidad de bits utilizada cuando el formato de salida de grabación es MP3. El valor predeterminado es 128 kbps. |
| Desactivar la comprobación de conectividad a Internet antes de reproducir | Recomendado para usuarios que experimentan un retraso antes de que una emisora comience a reproducirse. También es útil cuando el DNS está bloqueado. |
| Limpieza: restablecer las opciones y eliminar los datos guardados... | Este botón abre un cuadro de diálogo que le permite restablecer las opciones de freeAudio y eliminar los datos que ha guardado — consulta la sección [Limpieza: Restablecer las Opciones y Eliminar los Datos Guardados](#clean-up-reset-settings-and-delete-saved-data). |

### Limpieza: Restablecer las Opciones y Eliminar los Datos Guardados

El botón **Limpieza: restablecer las opciones y eliminar los datos guardados...** ubicado en la parte inferior de la página de opciones de freeAudio abre el cuadro de diálogo **Restablecer opciones / borrar datos guardados**. Muestra, mediante casillas de verificación, lo que freeAudio almacena en la carpeta de configuración de NVDA. **Nada está marcado por defecto.** Cada elemento indica el espacio ocupado o "nada guardado":

- **Opciones** — restablecer a los valores predeterminados. La carpeta de grabaciones y la opción **Guardar las canciones favoritas en un archivo de texto** se conservan.
- **Emisoras favoritas**
- **Listado de emisoras en caché** — se vuelve a descargar cuando es necesario.
- **Suscripciones a podcasts**
- **Bibliotecas de audiolibros** — GETEM, LibriVox, Project Gutenberg y Internet Archive.
- **Inicio de sesión GETEM guardado** — el nombre de usuario y la contraseña almacenados.
- **Lista del jukebox** — tus archivos de música no se eliminan.
- **Posiciones de reanudación guardadas** — podcasts, audiolibros y carpetas del jukebox.
- **Bookmarks** — every bookmark, including its text note and voice note.
- **Temporizadores de apagado y alarmas**
- **Planes de grabación programados** — las grabaciones en sí no se eliminan.

**Seleccionar todo** marca todos los elementos. **Restablecer/eliminar seleccionado** aplica su elección; si no se marca nada, freeAudio dice "No hay nada seleccionado." **Cancelar** (o `Escape`) cierra el cuadro de diálogo sin hacer nada.

Antes de realizar cualquier cambio, freeAudio muestra la lista de los elementos marcados, advierte que esta acción es irreversible y pide confirmación; la respuesta predeterminada es **No**. Después aparece un mensaje que dice "Hecho.", o muestra los elementos que no se pudieron eliminar — generalmente porque un archivo está en uso. Si el Navegador de emisoras está abierto cuando se eliminan los datos guardados, se cierra y se reconstruye con los datos restantes la próxima vez que lo abra.

Las grabaciones, la carpeta de grabaciones y el archivo de texto de las canciones favoritas **nunca** se ven afectadas, y restablecer las opciones no permite que freeAudio vuelva a importar datos a partir del antiguo complemento FreeRadio.

Tras restablecer las opciones, los valores que aún se muestran en la página de opciones no se guardan al pulsar Aceptar, por lo que no se puede deshacer el restablecimiento. Se recomienda reiniciar NVDA para que todas las opciones surtan efecto.

## Silenciar Notificaciones

Cuando **Silenciar notificaciones** está habilitado en las Opciones, NVDA silencia los siguientes anuncios automáticos:

- Nombre de la emisora cuando comienza a reproducirse una nueva emisora
- Cambios de estado de reproducción: reproducir, pausar, detener
- Modo Obligato: iniciado / detenido
- Eventos de grabación: iniciado, detenido, terminado (grabaciones instantáneas, de canción, de todas las canciones y programadas)
- Anuncios de cambio de pista ICY, incluso cuando **Anunciar automáticamente los cambios de pista**   también está habilitado
- El aviso de que una emisora ​​se está reproduciendo en un modo de compatibilidad especial (consulta la sección [Reproducción](#playback))

Los siguientes anuncios **no** se ven afectados intencionalmente: mensajes de error, comentarios sobre favoritos (añadido / ya en la lista), resultados de reconocimiento de música y notificaciones de actualización.

La configuración se puede alternar desde el Menú NVDA → Preferencias → Opciones → freeAudio, o instantáneamente en cualquier momento mediante un gesto de entrada no asignado (asignar uno desde el Menú NVDA → Preferencias → Gestos de Entrada → freeAudio). Cuando está habilitado, NVDA anuncia una vez "Notificaciones silenciadas" o "Notificaciones reactivadas" para confirmar el cambio.

## Anunciar automáticamente los cambios de pista

Cuando la opción **Anunciar automáticamente los cambios de pista** se activa en las Opciones, freeAudio comprueba el flujo de metadatos ICY de la emisora activa en segundo plano aproximadamente cada 5 segundos. Cuando cambia la pista, NVDA lee automáticamente el nuevo título; no es necesario pulsar ninguna tecla.

Al cambiar a una nueva emisora, la información de la primera pista se anuncia tan pronto como se establece la conexión. Si cambia a una emisora que no transmite metadatos ICY, el sistema permanece en silencio y la información de la pista de la emisora anterior no se repite.

Esta función está desactivada de forma predeterminada y se puede alternar desde el Menú NVDA → Preferencias → Opciones → freeAudio.

## Reproducción

freeAudio utiliza **BASS** como único motor de reproducción para todo: radio por internet, podcasts, audiolibros y pistas del jukebox. No requiere instalación adicional; viene incluido con el complemento. freeAudio no utiliza VLC, PotPlayer ni Windows Media Player.

BASS envía el audio directamente a la pila de audio de Windows y aparece en el mezclador de volumen de Windows como una fuente de audio independiente llamada "pythonw.exe", separada de NVDA. Esto significa que el audio de freeAudio circula en un canal completamente separado del habla de NVDA: la radio no se corta, no se mezcla ni se ve afectada por la propia configuración de audio de NVDA mientras NVDA está hablando. El usuario puede ajustar el volumen de la radio independientemente de NVDA en el Mezclador de volumen de Windows. Admite HTTP, HTTPS y la mayoría de los formatos de flujo integrados.

Los episodios de podcasts, los capítulos de audiolibros y las pistas del jukebox se reproducen a través de BASS porque éste puede abrir el flujo como un archivo buscable (incluso durante la descarga), lo que permite un seguimiento preciso de la posición, rebobinado/avance rápido por niveles, velocidad de lectura, transposición de tono y reanudación. La puesta en espejo  de audio, el desplazamiento temporal, así como la búsqueda y la reanudación de podcasts/audiolibros/jukebox dependen de BASS y están siempre disponibles.

**Emisoras HLS que necesitan un modo de compatibilidad:** Algunas emisoras  HLS (`.m3u8`) empaquetan su audio de una manera que BASS no puede leer con fluidez — reabre constantemente la transmisión, lo que produce microcortes continuos. Para estas (actualmente las transmisiones de radio de ABC Australia), freeAudio vuelve a empaquetar automáticamente el mismo audio, sin necesidad de recodificarlo, en un formato convencional, se utiliza un pequeño servidor que se ejecuta únicamente en tu ordenador y reproduce la señal desde allí. No es necesario configurar nada. La primera vez que reproduzcas una emisora ​​de este tipo tras iniciar NVDA, este anunciará: "Esta emisora utiliza un modo de reproducción especial para evitar interrupciones." Este anuncio se activa tras la configuración de **Silenciar notificaciones**.

## Comprobación de Actualización

freeAudio busca automáticamente nuevas versiones a través de GitHub.

**Comprobación automática:** Se ejecuta silenciosamente en segundo plano 15 segundos después de que se inicia NVDA. Si se encuentra una nueva versión, se le notificará; si no se encuentra ninguno, no se muestra ningún mensaje.

**Comprobación manual:** Se puede activar a solicitud desde Herramientas NVDA → freeAudio → **Buscar actualizaciones…**. Cuando se inicia de esta manera, el resultado se anuncia incluso si la versión está actualizada.

**Cuando se encuentra una actualización:** Se abre un cuadro de diálogo que muestra el número de versión y la versión instalada.

- Si hay un archivo `.nvda-addon` directamente descargable disponible en la release de GitHub, se muestra un botón **Descargar y Instalar**. Una vez confirmado, el archivo se descarga en segundo plano, NVDA anuncia cuándo comienza la descarga y La propia pantalla de instalación se abre automáticamente.
- Si no hay ningún enlace de descarga directa disponible,, un botón **Abrir la página** se muestra y la página de la release en GitHub se abre en el navegador predeterminado.

**Para desactivar las comprobaciones automáticas:** Deshabilitar la opción **Buscar actualizaciones automáticamente al iniciar** desde el Menú NVDA → Preferencias → Opciones → freeAudio.

## Agradecimientos & Créditos

* **Fundamentos y conceptos originales:** Un sincero agradecimiento a **Gary Mp** ([GaryMp/freeradio](https://github.com/GaryMp/freeradio)) por los conceptos originales del complemento de radio y las estructuras principales de gestión de favoritos que sirvieron como base fundamental para este proyecto.
* **Herramientas de IA y LLM:** Agradecemos sinceramente a las herramientas modernas de modelos de lenguaje a gran escala (LLM, por sus siglas en inglés) (incluidas Claude, ChatGPT y Gemini) por su ayuda durante las fases de desarrollo, refactorización de código e implementación de funciones.
* **Servicio de directorio:** Directorio de emisoras impulsado por la [API de Radio Browser](https://www.radio-browser.info/).
* **Comunidad:** Nuestro más sincero agradecimiento a todos los miembros de la comunidad NVDA y a los traductores por su continuo apoyo, comentarios y contribuciones a la localización.

## Licencia

GPL v2
