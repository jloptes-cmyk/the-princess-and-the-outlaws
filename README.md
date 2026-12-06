# The Princess and the Outlaws

La princesa y los forajidos — aventura cooperativa de Aleria.

Independent web game. Spanish and English. Work in progress.

## Native packaging preparation

Run `python -m pip install Pillow` and `python scripts/prepare_web.py` from the repository root. Use the resulting `dist-web/` as the web asset directory of the native wrapper. It includes only the four application files and 31 runtime graphics, with the Spanish logo transparency precomputed. The original assets, reference images and ZIP remain in the repository but are not bundled. Re-run before each native build.
