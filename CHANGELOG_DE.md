# Changelog – TrailerHero für SteamOS

## Version 1.7.12

- Steam-Trailer als Hintergrund zeigt das Video hinter der Steam-Oberfläche. Beim Verlassen der Seite wird die ursprüngliche Reihenfolge wiederhergestellt.

## Version 1.7.11

- Steam-Trailer im Vollbild ist standardmäßig aktiv. Ausschalten, um die Steam-Leisten freizuhalten.

- Auto-Banner nutzt den Platz zwischen den Steam-Leisten. Das Video bleibt vollständig und im Originalformat sichtbar. Die Starttaste bleibt bei erkennbarer Position frei.

## Version 1.7.10

- Auto-Banner vor der Steam-Oberfläche anzeigen, doppelte Beschneidung beim Scrollen entfernen und Videodaten im Schnellzugriff einblenden. Bei reinen Tonspuren wird die kompatible Steam-Version angefordert.

## Version 1.7.9

- Eigener Trailerbereich auf erkannten Steam-Spieleseiten ohne nutzbares Hero-Bild. Im Schnellzugriff erscheint „Auto-Banner“.

## Version 1.7.8

- Erkennt weitere Steam-Bibliotheksbilder und zwischengespeicherte Hintergrundbilder.
- Ruft Trailer-Daten bei fehlender Store-Antwort über Decky ab.
- Zeigt die AppID auch bei fehlendem Hintergrundbild für die Fehlersuche an.

## Version 1.7.7

- Decky Loader 4.0 mit Rückfall auf ältere APIs. Neue Suche für Spielmenü und Bildschirmschoner.
- Trailer-Einstellungen direkt über den Schnellzugriff auf einer Spieleseite öffnen.
- Verbesserte Bilderkennung in Sammlungen und bei eigenen Bildern. Spielnamen beim Sammeldownload korrigiert.

## Version 1.7.6

- Behebt die wirkungslose Einstellung **Standardaudio**: Die gespeicherte Wahl wird auch nach dem Laden eines Trailers oder beim Öffnen einer neuen Spieleseite angewendet.
- Schaltet ThemeDecks Spielmusik stumm, während Trailer-Audio aktiv ist. Beim Wechsel zurück zur Spielmusik wird ThemeDecks vorheriger Stummzustand wiederhergestellt.
- Reagiert auf erneutes Abspielen der ThemeDeck-Musik, damit sich beide Tonspuren nicht vermischen.
- Basiert auf der funktionierenden SteamOS-Version 1.7.5 einschließlich des Decoder-Fallbacks.

## Version 1.7.5

- Behebt die fehlgeschlagene Wiedergabe bestimmter Steam-Trailer mit `DECODER_ERROR_NOT_SUPPORTED`, auch wenn 1080p eingestellt ist.
- Unterstützt Store-Trailer, für die Steam nur HLS- oder DASH-Streams und keine direkten MP4- oder WebM-Dateien anbietet.
- Bereitet bei einem Decoderfehler automatisch eine lokale MP4-Datei vor und versucht anschließend erneut, den Trailer abzuspielen. Falls das System-ffmpeg `libx264` unterstützt, wird der Trailer dafür mit bis zu 720p als H.264 Baseline kodiert. Sonst wird der Stream mit dem mitgelieferten ffmpeg in MP4 umgepackt.
- Entfernt bei reinen Streaming-Trailern erfolglose Versuche mit geratenen MP4-Dateinamen. Der Decky-Status zeigt während der Vorbereitung einen Hinweis an.
- Baut auf der stabilen SteamOS-Version 1.7.4 auf. Die vorhandenen Funktionen, einschließlich der Option „Trailer nur für installierte Spiele herunterladen“, bleiben erhalten.

**Hinweis:** Die erste Vorbereitung kann je nach Trailer und Gerät etwas dauern und benötigt vorübergehend Speicherplatz. Die Wiedergabe im Steam-Client auf einem physischen Steam Deck ist weiterhin vom dort verfügbaren Decoder und ffmpeg abhängig.
