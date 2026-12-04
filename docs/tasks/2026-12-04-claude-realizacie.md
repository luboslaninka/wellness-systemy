# Podstránka Realizácie

- Zadanie od Ľuba (4. 12. 2026), návrh schválený v rozhovore.
- Autor: Claude
- Vetva: `claude/realizacie` (z `claude/ironwell`)
- Stav: v súkromnom náhľade, čaká na „nahraj“.

## Obsah

Podľa https://wellness-systemy.sk/realizacie/ a galérií galeria-bazeny/sauny/wellness: hero, štyri galérie v jednom bloku 2 × 2 (veľká úvodná fotka + 3 menšie, „Zobraziť všetky“ otvorí prehliadač; hero = fotka z panelu Komplexné riešenia na homepage; Bazény 37, Vírivky 8, Sauny 32, Wellness projekty 61), prehliadač cez celú obrazovku (šípky, klávesnica, potiahnutie, Esc), výzva „Zaujali vás naše projekty?“ na Kontakty. Galéria víriviek na pôvodnom webe je prázdna (nefunkčný Instagram), preto sú použité fotky realizácií z podstránky Vírivky. Instagram sekcia vynechaná.

## Súbory

- `src/pages/realizacie/`, `src/partials/realizacie/*` (galérie generované z poradia na pôvodnom webe)
- `assets/css/pages/realizacie.css`, `assets/js/pages/realizacie.js`
- `assets/images/realizacie/<sekcia>/NN.jpg` (max 1600 px) a `NN-t.jpg` (náhľad 720 px)
- Spoločné: `src/partials/shared/header.html` – položka Realizácie vedie na podstránku
- Tlačidlá „Pozrieť viac realizácií“ na homepage, Bazénoch, Vírivkách, Saunách a Wellness vedú na príslušnú sekciu.
