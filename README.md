# The Princess and the Outlaws

La princesa y los forajidos — aventura cooperativa de Aleria.

Independent web game. Spanish and English. Work in progress.

## Native packaging preparation

Run `python -m pip install Pillow` and `python scripts/prepare_web.py` from the repository root. Use the resulting `dist-web/` as the web asset directory of the native wrapper. It includes only the four application files, 31 runtime graphics and two bell MP3 files, with the Spanish logo transparency precomputed. The original assets, reference images and ZIP remain in the repository but are not bundled. Re-run before each native build.

## Bell audio

Upload the supplied compressed files as `assets/bell-warning.mp3` (one strike at the 10-, 5- and 1-minute warnings) and `assets/bell-defeat.mp3` (one playback on defeat, cancelled immediately on leaving the defeat screen). The web app falls back to cancellable synthesized bells until the files are available; the native bundle requires both files. Once uploaded, reload online to cache the new files for offline play.
