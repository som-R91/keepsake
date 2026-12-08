# Changelog

All notable changes are listed here. Versions follow [Semantic Versioning](https://semver.org).

## [0.1.0] - unreleased

First version.

- Guided interactive tool (`python3 -m keepsake`, `Start.command`, `Start.bat`) with saved answers and resume.
- Google Takeout support: Step 0 zip check, Step 1 inventory, Step 2 albums, Step 3 conflicts, Step 4 metadata, Step 5 organize, Step 6 verify, Step 7 clean up, Step 8 merge.
- Per-file checks after every metadata write, with automatic restore on failure.
- Space review and per-file choice (copy, none, alias, shortcut) for photos in several albums.
- End-to-end tests on a generated fake Takeout library.
- Motion photo video checks read the Google container from the raw XMP when needed, so they work with exiftool 12.60 to 12.86, which don't name those tags `XMP-GContainer`. The test fixture writes a Pixel-style XMP packet and stops on any exiftool warning.
