# Podstránky Wellness, IronPool, Kontakty a úpravy homepage

- Zadanie od Ľuba (2. – 3. 12. 2026), schvaľované priebežne v súkromnom náhľade.
- Autor: Claude
- Vetva: `claude/work`

## Nové podstránky

- **Wellness** (`src/pages/wellness/`, `src/partials/wellness/*`) podľa https://wellness-systemy.sk/wellness/: hero, vrstvený úvod „Uskutočňujeme vaše sny“ (`sp-split-intro`, jemnejšie tiene), štyri karty s ikonami (`sp-features`), 3D vizualizácie (`sp-viz`), realizované projekty. Obrázky v `assets/images/wellness/`.
- **IronPool** (`src/pages/ironpool/`, `src/partials/ironpool/*`): krátke intro k webu ironpool.sk – hero (dodaná fotka), „Bazén bez stavebných prác“ s výhodami a preklikom na ironpool.sk, pás cez celú šírku „Pre každý pozemok“, sekcia „Súčasť vašej terasy“ s logom a preklikom. Fotky a logo dodal Ľubo (`assets/images/ironpool/`).
- **Kontakty** (`src/pages/kontakty/`, `src/partials/kontakty/*`) podľa https://wellness-systemy.sk/kontakty/: tmavý hero s obrysom Slovenska a textom o doprave zdarma, firemné a fakturačné údaje s fotkou tímu z homepage, tím v tmavej sekcii so sklenenými kartami (fotky z pôvodného webu, Marek Šilon iniciály), Google mapa cez celú šírku s kartou „Kde nás nájdete“. Mapa sa v náhľade na claude.ai nezobrazí (blokované iframe), na webe áno.

## Úpravy

- Homepage dlaždice: fotky = hero fotky podstránok (Sauny = fínska sauna), prekliky na Vírivky, Wellness, IronPool; logá IronWell, IronPool, KingSpas ako biely vodoznak, farebné pri hoveri (`-wm` a `kingspas-light` súbory).
- Vírivky: dlhšie texty v úvode, hero nižšie, jemnejšie tiene úvodu.
- Bazény: „Zistiť viac“ pri IronPool vedie na podstránku IronPool.
- Menu: „Kontaktujte nás“ vedie na podstránku Kontakty.
- Prechod medzi stránkami: View Transitions v `assets/css/shared/base.css` (vypnuté pri obmedzení pohybu).
- Nevyriešené: číslo +421 901 717 597 majú Hlucháň aj Šilon (prevzaté z pôvodného webu).
