# mcvcgames.github.io

The MCVC Games website, served by GitHub Pages at https://mcvcgames.com (custom domain, `CNAME`).

- **Studio pages:** home, Arcanomaly and About, in English (`/`) and Turkish (`/tr/`). Layout S2 in the Signal palette with the studio logo, approved by the owner in December 2026.
- **Policy pages:** each game's privacy policy and terms of service (Arcanomaly: `arcanomaly/privacy.html`, `arcanomaly/terms.html`). Google Play links to these addresses, so they never move. They are written by hand and use `assets/site.css`.
- `app-ads.txt` for AdMob.
- **Licence pages:** `/license/` lists the MCVC Games licences and `/license/1.1/` is the current one, made by `python tools/build_license.py` from `license/<version>/LICENSE.txt` (the text exactly as it ships in the repositories). A published version is never edited: a change is a new folder and a new row in the script's `VERSIONS`.

## How the studio pages are made

`tools/build_site.py` writes every studio page (`index.html`, `arcanomaly/index.html`, `about/index.html` and the `tr/` copies) from the texts inside it. Edit the script, not the HTML. Styles are in `assets/studio.css`.

```
python tools/build_site.py            # the pages as they go live
python tools/build_site.py --assets   # also re-makes fonts, pictures and icons (sources on the studio PC)
python tools/build_site.py --review   # adds frames where pictures are still being drawn, for review only
```

Never commit or push a `--review` build: its frames are placeholders. Run the plain build before committing.

No cookies, trackers or outside requests: the fonts (Barlow and Barlow Semi Condensed, SIL Open Font License, licence texts in `assets/fonts/`) are served from this site.

To see the site locally, serve the folder (the pages use root paths): `python -m http.server 8790`, then open http://127.0.0.1:8790/.
