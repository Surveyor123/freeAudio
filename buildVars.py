# -*- coding: utf-8 -*-
# Build customizations
# Change this file instead of sconstruct or manifest files, whenever possible.

from site_scons.site_tools.NVDATool.typings import AddonInfo, BrailleTables, SymbolDictionaries
from site_scons.site_tools.NVDATool.utils import _

# Add-on information variables
addon_info = AddonInfo(
	# add-on Name/identifier, internal for NVDA
	addon_name="freeAudio",
	
	# Add-on summary/title, usually the user visible name of the add-on
	# Translators: Summary/title for this add-on
	addon_summary=_("freeAudio: Radio and more"),
	
	# Add-on description
	# Translators: Long description to be shown for this add-on
	addon_description=_("""freeAudio is an internet radio, podcast, audio-book, and local music add-on for NVDA that provides seamless access to thousands of internet radio stations via the Radio Browser open directory, RSS/Atom podcast feeds, the libriVox + GETEM digital library for the visually impaired, and your own local audio files and folders through its built-in jukebox. It features a fully accessible station browser with search, country filter, favourites management, and per-station, per-podcast, per-audio-book, and per-jukebox-track audio profiles. Podcast episodes, audio book chapters, and jukebox tracks resume automatically from where you left off - jukebox folders even pick up on the last track you were playing - with adjustable pitch-preserving playback speed and independent pitch-shift (semitone transpose). Playback is handled by BASS, with support for volume control, audio effects, output device selection, and simultaneous audio mirroring to a second device. Additional features include instant and scheduled recording, time-shift rewind of live radio, sleep and alarm timers, automatic ICY metadata announcements, Shazam-based music recognition, and a liked-songs log with lyrics lookup. All controls and shortcuts are designed for NVDA accessibility."""),
	
	# version
	addon_version="2026.26.1",
	
	# Brief changelog for this version
	# Translators: what's new content for the add-on version
	addon_changelog=_("""
## Changes Since 26.0

### New
- Numpad number entry: Turn on NumLock in the command layer to type item numbers on the numpad (Ins is 0). Entry ends when the number is played, on Esc, on NumLock again, or after a few idle seconds.
- Item/group toggle: Tap Shift alone while typing a number to switch between item and group numbers. The new mode is announced with a tone and a message. Shift+digit on the digit row still enters group numbers.
- Enter: Opens the station browser on the active list's tab and focuses the playing item.
- Alt+1 to Alt+5: Directly select stations, favourites, podcasts, audio books or jukebox.
- Numpad / and *: Seek backward and forward in small steps, with NumLock on or off.

### Changed
- V and Shift+V: Now silently stop only the playing item, without asking any question. Recordings, the station list and your position in it are kept. F8 still performs a full stop.
- Navigation after stopping: Previous/next item and group, typed numbers, Home, End and Alt+1 to Alt+5 now work from the stopped item.
- X: Restarts a podcast episode, audiobook part or jukebox track from the beginning, whether it is playing, paused or stopped. Radio behaves as before, and C and Space still pause and resume.

### Fixed
- Home, End and Alt+1 to Alt+5 can now switch from All Stations to Favourites while the playing station is a favourite. Playback continues uninterrupted.
- Typed numbers now pick from the correct list after switching.
- Resumed jukebox tracks now remember their folder and track number, so previous/next and automatic advance work correctly.

## Changes Since 25.7

### Command Layer

Added an optional keyboard mode for controlling freeAudio from anywhere in Windows without opening the Station Browser. Assign a shortcut to **Toggle the freeAudio command layer** in NVDA’s Input Gestures settings; no default toggle is assigned.

While the layer is active, listed shortcuts control freeAudio. Commands that open a window or dialog turn the layer off first. Unassigned keys pass through to Windows or NVDA, and system media keys continue to work normally. Input Help bypasses the layer. All command-layer numpad shortcuts work the same with NumLock on or off.

#### Playback and Navigation

- `Z`, `Numpad4`, `F3`, `Ctrl+←` — Previous item
- `B`, `Numpad6`, `F4`, `Ctrl+→` — Next item
- `Shift+F3`, `S`, `Numpad7` — Previous group
- `Shift+F4`, `D`, `Numpad9` — Next group
- `Numpad1` / `Numpad3` — Jump 10 items backward / forward
- `Home` / `Numpad-` — Switch to the previous source
- `End` / `Numpad+` — Switch to the next source
- `←` / `→`, `J` / `K` — Rewind / fast-forward
- `Alt+←` / `Alt+→`, `Alt+J` / `Alt+K` — Fine seek
- `Shift+←` / `Shift+→`, `Ctrl+J` / `Ctrl+K` — Transpose pitch down / up
- `Page Up` / `Page Down`, `Shift+J` / `Shift+K` — Playback speed up / down
- `↑` / `↓`, `Numpad8` / `Numpad2`, `F5` / `F6` — Volume up / down

Group navigation depends on what is playing: podcasts switch feeds and start the new feed’s first episode, refreshing it if needed; audio books switch parts; jukebox playback switches entries. For radio, it switches stations.

#### Playback Controls and Information

- `X` — Play or resume; announces if playback is already running
- `C`, `Space`, `Numpad0`, `P` — Pause / resume
- `V`, `F8` — Stop
- `Shift+V` — Fade out and stop
- `F2` — Announce what is playing
- `I`, `Numpad5` — Announce what is playing; repeated presses give details, copy track information, or start music recognition

#### Station Browser and FreeAudio Commands

- `F1` — Open help
- `F`, `F9` — Open Favourites
- `R` — Open the Station Browser
- `O` / `L` / `U` — Open Podcasts / Audio Books / Jukebox
- `W` — Open the recordings folder
- `E` — Start or stop recording; repeated presses select current-song or every-song recording
- `T` — Toggle time-shift buffering
- `G` — Go to a time in the playing podcast, audio book, or jukebox track
- `F7` — Pause / resume
- `F11` — Choose the output device
- `F12` — Add a bookmark
- `Ctrl+E` — Toggle the equalizer
- `Ctrl+P` — Choose an equalizer preset
- `Ctrl+Page Up` / `Ctrl+Page Down` — Previous / next Favourites category

#### Other Commands and Number Entry

- `M` — Mute / unmute freeAudio
- `N` — Toggle freeAudio notifications
- `A` — Add the playing station to Favourites, or download the playing podcast episode / audio book
- `Q` — Force music recognition
- `Ctrl+M` / `Shift+M` — Toggle audio mirroring / Obligato mode
- `1`–`0` on the main number row — Enter an item number; it plays after a short pause
- `Shift+1`–`Shift+0` — Enter a group number: podcast feed, jukebox entry, or audio book part
- `Ctrl+1`–`Ctrl+0` — Toggle audio effects
- `Esc` — Turn off the command layer

### Equalizer Presets and Browser Navigation

Expanded preset management for the existing eleven-band equalizer. Presets can be edited and saved, custom presets can be created, and presets can be deleted or restored to their defaults. `Ctrl+E` and `Ctrl+P` work from any Station Browser tab; `Ctrl+S` saves the selected preset and `Ctrl+Shift+S` saves a preset under a new name. Tab navigation covers all nine pages, including the existing Equalizer tab.

### Other Improvements

- Added **Best Match** to station sorting and clarified search result selection.
- Podcast episodes previewed from search results can now be seeked and transposed during playback.
- Jukebox searches announce progress on large disks and include each result’s folder path.
- Context menus omit actions that do not apply to the selected item.
- Deleting audio books requires confirmation. Removed jukebox entries are no longer offered for resuming playback.
"""),
	
	# Author(s)
	addon_author="Çağrı Doğan <cagrid@hotmail.com>",
	
	# URL for the add-on documentation support
	addon_url="https://github.com/Surveyor123/freeAudio",
	
	# URL for the add-on repository where the source code can be found
	addon_sourceURL="https://github.com/Surveyor123/freeAudio",
	
	# Documentation file name
	addon_docFileName="readme.html",
	
	# Minimum NVDA version supported
	addon_minimumNVDAVersion="2025.1.0",
	
	# Last NVDA version supported/tested
	addon_lastTestedNVDAVersion="2026.3.0",
	
	# Add-on update channel (None denotes stable releases)
	addon_updateChannel=None,
	
	# Add-on license
	addon_license="GPL-2.0",
	addon_licenseURL=None,
)

# Define the python files that are the sources of your add-on.
# We point to the specific directory where your code lives.
pythonSources: list[str] = [
	"addon/globalPlugins/freeAudio/*.py",
	"addon/appModules/*.py",
]

# Files that contain strings for translation. Usually your python sources
i18nSources: list[str] = pythonSources + ["buildVars.py"]

# Files that will be ignored when building the nvda-addon file
excludedFiles: list[str] = []

# Base language for the NVDA add-on
# Since your code strings (e.g. _("Table")) are in English, we keep this as "en".
baseLanguage: str = "en"

# Markdown extensions for add-on documentation
markdownExtensions: list[str] = []

# Custom braille translation tables
brailleTables: BrailleTables = {}

# Custom speech symbol dictionaries
symbolDictionaries: SymbolDictionaries = {}