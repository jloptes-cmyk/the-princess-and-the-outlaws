# The Princess and the Outlaws

La princesa y los forajidos — aventura cooperativa de Aleria.

Independent web game. Spanish and English. Work in progress.

## Native packaging preparation

Run `python scripts/prepare_web.py` from the repository root. Use the resulting `dist-web/` as the web asset directory of the native wrapper. It includes only the four application files, 31 runtime graphics and two bell MP3 files, using the approved transparent Spanish and English logos directly. The original assets, reference images and ZIP remain in the repository but are not bundled. Re-run before each native build.

## Bell audio

Upload the supplied compressed files as `assets/bell-warning.mp3` (one strike at the 10-, 5- and 1-minute warnings) and `assets/bell-defeat.mp3` (one playback on defeat, cancelled immediately on leaving the defeat screen). The web app falls back to cancellable synthesized bells until the files are available; the native bundle requires both files. Once uploaded, reload online to cache the new files for offline play.

The approved Spanish logo is `assets/logo-es-transparent.webp`. The original Spanish logo remains in the repository for reference only and is excluded from native builds. No automatic transparency processing is applied.

## Android development (Capacitor 8.6.3)

Install Node.js 22+, Python and Android Studio with its Android SDK. Download or clone this repository, then run in the project directory:

```sh
npm install
npm run android:add
npm run android:open
```

Run `npm run android:add` only once per local checkout. For subsequent updates use `npm run android:sync` then open the Android project. The native build serves the bundled web files locally and disables the PWA service worker in the generated copy only. No remote server URL is configured. The provisional application ID is `com.jloptes.princessandoutlaws`; confirm it before publishing. Native launcher resources, screen orientation, lifecycle behavior and APK signing still need to be configured and tested. Keep the locally generated Android folder; it is ignored at this initial setup stage. Do not commit signing keys.
