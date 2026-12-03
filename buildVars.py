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
	addon_version="2026.25.7",
	
	# Brief changelog for this version
	# Translators: what's new content for the add-on version
	addon_changelog=_("""
# Release Notes for 2026.25.7

### New Features

- **Favourite categories**: Organise stations into custom categories without duplicating station records. A station can belong to several categories, and deleting a category does not delete its stations. Categories keep their own order and cursor positions, support copying multiple marked stations, and can be managed from the category list context menu (New, Rename, Delete, Move up, Move down). The comma key reorganises the category list.
- **Per-station audio profiles**: Save volume, effects and EQ independently for each station, with six save combinations. Unsaved groups use global defaults. The EQ page's Save stores global defaults; Save Audio Profile stores the station profile.
- **Eleven-band equalizer**: Bands are 32, 64, 125, 250, 500, 1000, 2000, 4000, 8000, 12000 and 16000 Hz. Adds a 32 Hz band and replaces 62 Hz with 64 Hz. Existing nine/ten-band settings are retained through compatibility mapping.
- **Floating-point audio headroom**: Playback and DSP paths stay in floating point so boosted audio is not clipped before final volume is applied. No automatic limiter, compressor, normalisation or fixed attenuation is added; large boosts can still clip the final output.

* New: "Go to time" command (Ctrl+Win+G). While a podcast, audio book or jukebox file is playing, it asks for a time (H:MM:SS, M:SS or seconds) and jumps straight to it.
  - The dialog starts with the current position and shows the file's length.
  - Invalid times, or times past the end of the file, are explained and can be corrected without retyping.
  - The new position is announced as elapsed and remaining time.

* New: "Save the time-shift buffer to the recordings folder when switching stations or stopping" option in the freeAudio settings (off by default). When enabled, the buffer of the station you are leaving is kept as a normal recording instead of being deleted.
  - Saved files use the same folder, file naming and output format settings as instant recordings.
  - Requires the time-shift buffer to be enabled. Buffers shorter than 10 seconds are not saved.
  - Automatic stops (such as a lost connection) and closing NVDA do not save the buffer.

### Improvements

- Copy/Paste station commands can be found in the favourites list context menu (including Paste into an empty category); Ctrl+C/Ctrl+V and multi-station copying are available as well.
- Shorter period-key marking announcement, reusing existing "Marked"/"Unmarked" strings and suppressing redundant selection speech.
- Favourites/category data protected after a master-file load error; UTF-8 BOM favourites files accepted.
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