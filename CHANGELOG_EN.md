# Changelog – TrailerHero for SteamOS

## Version 1.7.12

- Steam trailers as background places the video between the library artwork and the original Steam controls. Leaving the page restores the original layers.

## Version 1.7.11

- Fullscreen for Steam trailers is enabled by default. Turn it off to keep the Steam header and footer visible.

- Fit the complete video between the Steam header and footer, preserving its aspect ratio and reserving space for the detected launch row.

## Version 1.7.10

- Render the automatic banner above the library, avoid double clipping on scroll, show frame diagnostics and request compatible playback for audio-only Steam sources.

## Version 1.7.9

- Use a dedicated trailer banner on native game routes without usable hero artwork. Quick Access shows “Auto-Banner” when active.

## Version 1.7.8

- Recognize additional Steam library artwork and cached backgrounds.
- Retry missing Store metadata via Decky.
- Show the AppID even if the hero artwork is missing.

## Version 1.7.7

- Support Decky Loader 4.0 module discovery with older API fallbacks.
- Open per-game settings from the quick access panel on a game page.
- Handle collection pages and responsive artwork. Preserve game titles during bulk downloads.

## Version 1.7.6

- Fixes the **Default audio** preference so the saved choice takes effect when a trailer loads or a new game page opens.
- Mutes ThemeDeck game music while trailer audio is active. Switching back to game music restores ThemeDeck's previous mute state.
- Handles ThemeDeck restarting its music so the two audio tracks do not overlap.
- Builds on the working SteamOS 1.7.5 release, including its decoder fallback.

## Version 1.7.5

- Fixes playback failures for some Steam trailers reporting `DECODER_ERROR_NOT_SUPPORTED`, including when 1080p is selected.
- Handles Store trailers that provide only HLS or DASH streams and no direct MP4 or WebM files.
- Automatically prepares a local MP4 after a decoder error and retries playback. When the system ffmpeg supports `libx264`, it encodes up to 720p H.264 Baseline; otherwise the bundled ffmpeg remuxes the stream into MP4.
- Avoids unsuccessful guesses of MP4 filenames for streaming-only trailers. The Decky status reports when the compatible trailer is being prepared.
- Builds on the stable SteamOS 1.7.4 release. Existing features, including the “download trailers only for installed games” option, are retained.

**Note:** Initial preparation may take some time and temporary disk space. Playback in Steam on a physical Steam Deck still depends on the decoder and ffmpeg available on that device.
