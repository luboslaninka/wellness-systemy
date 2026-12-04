# Rozbaľovacie podmenu v hlavnej navigácii

- Zadanie od Ľuba (4. 12. 2026), návrh schválený v rozhovore.
- Autor: Claude
- Vetva: `claude/nav-dropdown` (z `claude/radime-vam`)
- Stav: v súkromnom náhľade, čaká na „nahraj“.

## Správanie

Riešenia na mieru → Bazény, Sauny, Wellness; Produkty → IronWell, IronPool, Vírivky. Na desktope tmavý panel so zlatým rámikom, okrúhle náhľady a krátky popis; otvára sa pri prejdení myšou, tabulátorom aj kliknutím na šípku, zatvára Esc. Na mobile šípka rozbalí odsadený zoznam.

## Súbory (spoločné – dotýka sa všetkých stránok)

- `src/partials/shared/header.html`, `assets/js/shared/navigation.js`
- nový `assets/css/shared/nav.css`, pripojený vo všetkých `src/pages/**/index.html`
- `assets/images/shared/nav/*.jpg` (náhľady 160 × 160)

- Desktop panel v sklenenom štýle (backdrop-filter blur). Kvôli tomu odstránený `view-transition-name` z `.header` v `base.css` – ten bránil rozmazaniu pozadia; hlavička sa pri prechode stránok teraz prelína spolu s obsahom.
