#!/usr/bin/env python3
"""Baut 'Endpoint Icons': Seti-Glyphen (MIT, jesseweed/seti-ui, via vscode-theme-seti)
in der Endpoint-Palette, plus eigene Ordner-Icons mit Endpunkt.
Aufruf: python3 make-icon-theme.py <seti-quelle> <icons-ordner>"""
import json, os, shutil, sys, glob

SRC, OUT = sys.argv[1], sys.argv[2]
seti = json.load(open(os.path.join(SRC, 'vs-seti-icon-theme.json'), encoding='utf-8'))

# Seti-Farbfamilien (Dark) -> Endpoint-Palette
RECOLOR = {
    '#519aba': '#6cb4ff',  # blau   -> Himmelblau
    '#cc3e44': '#ff6b81',  # rot    -> Rot
    '#e37933': '#ff8c42',  # orange -> Ember
    '#a074c4': '#b6a6f7',  # lila   -> Flieder
    '#8dc149': '#8fd9a8',  # grün   -> Mint
    '#cbcb41': '#f4c06a',  # gelb   -> Bernstein
    '#d4d7d6': '#d5d9e2',  # weiß   -> Standardtext
    '#6d8086': '#8f9ab0',  # grau   -> Operator-Grau
    '#f55385': '#c792ea',  # pink   -> Orchidee
    '#4d5a5e': '#667186',  # dunkelgrau
    '#41535b': '#5d677b',  # dunkelgrau 2
}

defs = {}
for key, d in seti['iconDefinitions'].items():
    if key.endswith('_light'):
        continue  # Light-Varianten braucht ein reines Dark-Theme nicht
    nd = dict(d)
    if 'fontColor' in nd:
        old = nd['fontColor'].lower()
        if old not in RECOLOR:
            raise SystemExit(f'Unbekannte Farbe {old} in {key}')
        nd['fontColor'] = RECOLOR[old]
    defs[key] = nd

# Eigene Ordner-Icons (SVG)
os.makedirs(OUT, exist_ok=True)
for f in glob.glob(os.path.join(OUT, '*.svg')):
    os.remove(f)


def svg(body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16" width="16" height="16">{body}</svg>\n'


def folder(stroke, dot):
    return svg(f'<path d="M1.5 3.5h4l1.5 1.5h7.5v8.5h-13z" fill="#1a2230" stroke="{stroke}" stroke-width="1.2" stroke-linejoin="round"/>'
               f'<circle cx="12.3" cy="11" r="1.6" fill="{dot}"/>')


def folder_open(stroke, dot):
    return svg(f'<path d="M1.5 13.5v-10h4l1.5 1.5h6.5v2.2" fill="none" stroke="{stroke}" stroke-width="1.2" stroke-linejoin="round"/>'
               f'<path d="M3.3 7.2h11.7l-1.9 6.3H1.5z" fill="#1a2230" stroke="{stroke}" stroke-width="1.2" stroke-linejoin="round"/>'
               f'<circle cx="12.2" cy="11.2" r="1.5" fill="{dot}"/>')


folders = {
    'ep_folder': folder('#8892a8', '#ff8c42'),
    'ep_folder_open': folder_open('#8892a8', '#ff8c42'),
    'ep_folder_dim': folder('#5d677b', '#3a4252'),
    'ep_folder_dim_open': folder_open('#5d677b', '#3a4252'),
}
for name, body in folders.items():
    open(os.path.join(OUT, name + '.svg'), 'w', encoding='utf-8').write(body)
    defs['_' + name] = {'iconPath': f'./{name}.svg'}

# Eigene Zusatzzuordnungen
lua = seti['languageIds'].get('lua')
file_names = dict(seti['fileNames'])
if lua:
    for n in ['.luarc.json', 'stylua.toml', '.stylua.toml']:
        file_names.setdefault(n, lua)
defs['_ep_claude'] = {'fontCharacter': seti['iconDefinitions']['_default']['fontCharacter'], 'fontColor': '#ff8c42'}
file_names['claude.md'] = '_ep_claude'

dim_dirs = ['node_modules', 'dist', 'build', '.git', 'target', '.next', '.turbo', 'coverage']
theme = {
    'fonts': seti['fonts'],
    'iconDefinitions': defs,
    'file': seti['file'],
    'folder': '_ep_folder', 'folderExpanded': '_ep_folder_open',
    'rootFolder': '_ep_folder', 'rootFolderExpanded': '_ep_folder_open',
    'folderNames': {d: '_ep_folder_dim' for d in dim_dirs},
    'folderNamesExpanded': {d: '_ep_folder_dim_open' for d in dim_dirs},
    'fileExtensions': seti['fileExtensions'],
    'fileNames': file_names,
    'languageIds': seti['languageIds'],
}

# Referenzen prüfen
used = set(theme['fileExtensions'].values()) | set(theme['fileNames'].values()) | set(theme['languageIds'].values()) \
    | set(theme['folderNames'].values()) | set(theme['folderNamesExpanded'].values()) \
    | {theme['file'], theme['folder'], theme['folderExpanded']}
missing = sorted(u for u in used if u not in defs)
if missing:
    raise SystemExit(f'Verweise ohne Definition: {missing}')

json.dump(theme, open(os.path.join(OUT, 'endpoint-icon-theme.json'), 'w', encoding='utf-8'), indent=2, ensure_ascii=False)
shutil.copy(os.path.join(SRC, 'seti.woff'), os.path.join(OUT, 'seti.woff'))
print(f'{len(defs)} Definitionen, {len(theme["fileExtensions"])} Endungen, {len(theme["fileNames"])} Dateinamen, '
      f'{len(theme["languageIds"])} Sprachen -> {OUT}')
