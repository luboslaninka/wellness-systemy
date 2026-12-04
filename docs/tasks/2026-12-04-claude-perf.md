# Optimalizácia rýchlosti a základy SEO

- Zadanie od Ľuba (4. 12. 2026).
- Autor: Claude
- Vetva: `claude/perf` (z `claude/nav-dropdown`)

## Zmeny

- Hero fotky homepage z PNG (2,3 + 2,9 MB) do JPG; duplicitné kópie nahradené odkazom na rovnaký súbor.
- `scripts/optimize_images.py` (Pillow, spúšťa sa ručne po pridaní fotiek) vytvorí `*.webp` a `*-800.webp` a zapíše `scripts/image-variants.json`.
- `scripts/build.py` pri zostavení obalí `<img>` do `<picture>` s WebP a srcset, hero fotke dá `fetchpriority="high"`, odkazy galérie vedú na WebP, doplní favicon, Open Graph (náhľad pri zdieľaní) a vytvorí `sitemap.xml`. Adresa webu v `SITE_URL`.
- `base.css`: `picture{display:contents}`, aby obal neovplyvnil rozloženie.
- Favicon z pôvodného webu v `public/`.
- Radíme vám: nadpisy kariet h2 (poradie nadpisov).

## Meranie (Lighthouse, mobil, lokálne)

home výkon 73→90, LCP 30,3→3,4 s, 8,3 MB→1,2 MB; sauny 80→96; realizácie 77→94; kariéra 76→95; radíme vám 84→96. SEO 66 len kvôli `robots.txt` Disallow (zámerne na testovacom webe). Prístupnosť 96: biely text na zlatých tlačidlách má nízky kontrast (dizajnové rozhodnutie, neupravované).
