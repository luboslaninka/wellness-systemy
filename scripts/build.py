#!/usr/bin/env python3
"""Build the static site from small HTML partials; Python standard library only."""
import argparse
import html
import json
from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]
PAGES = ROOT / 'src/pages'
PARTIALS = ROOT / 'src/partials'
INCLUDE = re.compile(r'\{\{\s*include:\s*([\w/.-]+)\s*\}\}')
# Verejná adresa webu – pri prechode na vlastnú doménu zmeniť len tu (náhľady pri zdieľaní, sitemap.xml).
SITE_URL = 'https://luboslaninka.github.io/wellness-systemy/'
VARIANTS_FILE = ROOT / 'scripts/image-variants.json'
VARIANTS = json.loads(VARIANTS_FILE.read_text(encoding='utf-8')) if VARIANTS_FILE.exists() else {}
IMG = re.compile(r'<img\b[^>]*>')
HERO_MARKERS = ('sp-hero-photo', 'class="backdrop base"')


def render(text, base, stack=()):
    def include(match):
        path = (PARTIALS / match.group(1)).resolve()
        if PARTIALS.resolve() not in path.parents:
            raise ValueError('Include outside src/partials: ' + match.group(1))
        if path in stack:
            raise ValueError('Circular include: ' + match.group(1))
        return render(path.read_text(encoding='utf-8'), base, stack + (path,))
    result = INCLUDE.sub(include, text).replace('{{ base }}', base)
    if '{{' in result or '}}' in result:
        raise ValueError('Unresolved template expression')
    return result


def webp(rel, size=None):
    stem = rel.rsplit('.', 1)[0]
    return stem + (f'-{size}' if size else '') + '.webp'


def attr(tag, name):
    match = re.search(r'\s' + name + r'="([^"]*)"', tag)
    return match.group(1) if match else None


def enhance(text, base, page_path):
    """WebP v <picture>, prednostné načítanie hero fotky, ikony a náhľad pri zdieľaní."""
    hero = {'done': False, 'src': None}

    def picture(match):
        tag = match.group(0)
        src = attr(tag, 'src') or ''
        rel = src[len(base):] if src.startswith(base) else src
        before = text[max(0, match.start() - 220):match.start()]
        is_hero = not hero['done'] and any(m in before + tag for m in HERO_MARKERS)
        if is_hero:
            hero['done'] = True
            hero['src'] = rel
            tag = re.sub(r'\sloading="lazy"', '', tag).replace('<img ', '<img fetchpriority="high" ', 1)
        info = VARIANTS.get(rel)
        if not info:
            return tag
        srcset = base + webp(rel) + f" {info['w']}w"
        if 'm' in info:
            srcset = base + webp(rel, info['m']) + f" {info['m']}w, " + srcset
        wide = info['w'] >= 1500 or 'backdrop' in (attr(tag, 'class') or '')
        sizes = '100vw' if wide else '(max-width: 760px) 100vw, 50vw'
        return f'<picture><source type="image/webp" srcset="{srcset}" sizes="{sizes}">{tag}</picture>'

    text = IMG.sub(picture, text)

    def link(match):
        rel = match.group(2)
        return match.group(1) + base + (webp(rel) if rel in VARIANTS else rel) + '"'
    text = re.sub(r'(<a\b[^>]*\shref=")' + re.escape(base) + r'(assets/images/[^"]+\.(?:jpe?g|png))"', link, text)

    title = re.search(r'<title>(.*?)</title>', text, re.S)
    description = re.search(r'<meta name="description" content="([^"]*)"', text)
    url = SITE_URL + page_path
    head = [f'<link rel="icon" href="{base}favicon.ico" sizes="any">',
            f'<link rel="icon" type="image/png" href="{base}favicon-32.png">',
            f'<link rel="apple-touch-icon" href="{base}apple-touch-icon.png">',
            '<meta property="og:type" content="website">',
            '<meta property="og:locale" content="sk_SK">',
            '<meta property="og:site_name" content="WELLNESS SYSTEMY">',
            f'<meta property="og:url" content="{url}">']
    if title:
        head.append(f'<meta property="og:title" content="{html.escape(html.unescape(title.group(1).strip()))}">')
    if description:
        head.append(f'<meta property="og:description" content="{description.group(1)}">')
    if hero['src']:
        head += [f'<meta property="og:image" content="{SITE_URL}{hero["src"]}">',
                 '<meta name="twitter:card" content="summary_large_image">']
    return text.replace('</head>', '\n'.join(head) + '\n</head>', 1)


def sitemap(paths):
    urls = ''.join(f'<url><loc>{SITE_URL}{p}</loc></url>\n' for p in paths)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + '</urlset>\n')


def build(destination):
    destination = destination.resolve()
    if destination == ROOT or destination in ROOT.parents:
        raise ValueError('Build output cannot replace the project or its parents')
    # Only remove outputs previously created by this builder.
    if destination.exists():
        if not (destination / '.wellness-build').is_file():
            raise ValueError('Output directory exists without .wellness-build marker')
        shutil.rmtree(destination)
    destination.mkdir(parents=True)
    (destination / '.wellness-build').touch()
    shutil.copytree(ROOT / 'assets', destination / 'assets')
    for source in (ROOT / 'public').rglob('*'):
        if source.is_file():
            target = destination / source.relative_to(ROOT / 'public')
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, target)
    paths = []
    for page in sorted(PAGES.rglob('*.html')):
        relative = page.relative_to(PAGES)
        target = destination / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        base = '../' * (len(relative.parts) - 1)
        page_path = relative.parent.as_posix() + '/' if len(relative.parts) > 1 else ''
        paths.append(page_path)
        target.write_text(enhance(render(page.read_text(encoding='utf-8'), base), base, page_path), encoding='utf-8')
    (destination / 'sitemap.xml').write_text(sitemap(sorted(paths, key=lambda p: (p.count('/'), p))), encoding='utf-8')
    print('Built site: ' + str(destination))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', default=str(ROOT / '_site'))
    build(Path(parser.parse_args().output))
