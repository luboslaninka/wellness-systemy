# Podstránka Vírivky

- Zadanie od Ľuba: zjednodušená podstránka podľa https://wellness-systemy.sk/virivky/ – hero, modro-biela sekcia cez celú šírku ako vrstvené plochy, ktoré zasahujú do hero aj do ponuky pod ňou (`sp-split-intro`), ponuka víriviek iba so značkou KingSpas a bez preklikov na detail, komerčné vírivky s fotkou, Sanus per aquam s preklikom na Radíme vám (blog príde neskôr), realizované projekty ako na homepage, pätička.
- Autor: Claude
- Vetva: `claude/virivky`

## Súbory

- `src/pages/virivky/index.html`, `src/partials/virivky/*.html`
- `assets/images/virivky/*` – zo vzorového webu
- `assets/css/shared/subpage.css` – nové spoločné prvky `sp-duo` (zaboxovaný úvod), `sp-brand`, `sp-tel`, `sp-trio`
- Realizované projekty: `virivky/realizacie.html` – rovnaký blok ako na homepage, 8 fotiek víriviek z galérie „Realizované projekty“ na pôvodnej stránke (`assets/images/virivky/realizacie/`)

Texty doslova zo vzoru. „Radíme vám“ je zatiaľ kotva `#`.

- Úvod: bloky cez celú šírku, text zarovnaný na šírku obsahu; tmavá karta so zlatým rámikom leží nad bielou plochou. CTA v ponuke: „Pozrieť ponuku“.

- Hlavná fotka: dodaná fotka vírivky pri západe slnka; pôvodná hero fotka je ako pás cez celú šírku medzi úvodom a ponukou (`virivky/foto.html`, `sp-photo-band`), vychádza spod úvodu.

- Výmena: hore opäť vírivka s modrým podsvietením (bez podnadpisu), pás nižšie je slnečná fotka s textom „Vírivky pre každého“ / „Do interiéru aj do záhrady, pre rodinu aj pre hotel.“ a tlačidlom Pozrieť ponuku (na sekciu Ponuka víriviek).
