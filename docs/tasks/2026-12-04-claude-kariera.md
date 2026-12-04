# Podstránka Kariéra a detaily pozícií

- Zadanie od Ľuba (4. 12. 2026), návrh schválený v rozhovore.
- Autor: Claude
- Vetva: `claude/kariera` (z `claude/realizacie`)
- Stav: v súkromnom náhľade, čaká na „nahraj“.

## Obsah

Podľa https://wellness-systemy.sk/kariera/ a 7 detailov pozícií: hero (budova firmy), „Kariérny rast a podpora osobného rozvoja“ s grafom obratu (obrázok z pôvodného webu), sivý pás so 7 kartami pozícií, detail každej pozície na `/kariera/<pozicia>/` (náplň, požiadavky, benefity, tmavá karta s nástupnou mzdou a tlačidlom Poslať životopis – e-mail podľa pôvodnej ponuky, pri Majstrovi výroby office@). Opravené len zjavné preklepy, mzdy a podmienky doslova.

## Súbory

- `src/pages/kariera/**`, `src/partials/kariera/*` (detaily generované z textov pôvodného webu)
- `assets/css/pages/kariera.css`, `assets/images/kariera/*`
- Spoločné: `src/partials/shared/header.html` – položka Kariéra v hlavnom menu
