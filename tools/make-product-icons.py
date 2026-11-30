#!/usr/bin/env python3
"""Baut das Product Icon Theme 'Endpunkt Product Icons' aus der Lucide-Icon-Schrift (ISC).
Aufruf: python3 make-product-icons.py <lucide-font-ordner> <ausgabe-ordner>"""
import json, os, sys
from fontTools import subset

SRC, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
info = json.load(open(os.path.join(SRC, 'info.json'), encoding='utf-8'))

# VS-Code-Icon-ID -> Lucide-Name
MAP = {
    # Activity Bar und Ansichten
    'explorer-view-icon': 'files', 'open-editors-view-icon': 'files', 'outline-view-icon': 'list-tree',
    'timeline-view-icon': 'history', 'search-view-icon': 'search', 'source-control-view-icon': 'git-branch',
    'run-view-icon': 'bug-play', 'extensions-view-icon': 'blocks', 'remote-explorer-view-icon': 'monitor',
    'test-view-icon': 'flask-conical', 'accounts-view-bar-icon': 'circle-user-round',
    'settings-view-bar-icon': 'settings', 'terminal-view-icon': 'square-terminal',
    'debug-console-view-icon': 'terminal', 'markers-view-icon': 'triangle-alert',
    'output-view-icon': 'scroll-text', 'comments-view-icon': 'message-square', 'settings-sync-view-icon': 'refresh-cw',
    # Häufige Einzelsymbole
    'chevron-right': 'chevron-right', 'chevron-down': 'chevron-down', 'chevron-up': 'chevron-up', 'chevron-left': 'chevron-left',
    'close': 'x', 'add': 'plus', 'refresh': 'refresh-cw', 'new-file': 'file-plus', 'new-folder': 'folder-plus',
    'collapse-all': 'list-collapse', 'ellipsis': 'ellipsis', 'trash': 'trash-2', 'edit': 'pencil', 'check': 'check',
    'copy': 'copy', 'link-external': 'external-link', 'pass': 'circle-check', 'error': 'circle-x', 'info': 'info',
    'warning': 'triangle-alert', 'bell': 'bell', 'gear': 'settings', 'split-horizontal': 'columns-2',
    'arrow-up': 'arrow-up', 'arrow-down': 'arrow-down', 'arrow-left': 'arrow-left', 'arrow-right': 'arrow-right',
    'folder': 'folder', 'folder-opened': 'folder-open', 'file': 'file', 'lightbulb': 'lightbulb',
    'sync': 'refresh-cw', 'debug-start': 'play', 'debug-stop': 'square', 'debug-pause': 'pause',
}
missing = sorted({v for v in MAP.values() if v not in info})
if missing:
    raise SystemExit(f'Fehlende Lucide-Namen: {missing}')

def cp(name):
    return int(info[name]['encodedCode'].lstrip('\\'), 16)

codepoints = sorted({cp(v) for v in MAP.values()})

opts = subset.Options()
opts.flavor = 'woff'
opts.layout_features = []
opts.name_IDs = [1, 2, 3, 4, 6]
font = subset.load_font(os.path.join(SRC, 'lucide.woff'), opts)
sub = subset.Subsetter(opts)
sub.populate(unicodes=codepoints)
sub.subset(font)
woff = os.path.join(OUT, 'endpunkt-icons.woff')
subset.save_font(font, woff, opts)

theme = {
    'fonts': [{'id': 'endpunkt-product-icons', 'src': [{'path': './endpunkt-icons.woff', 'format': 'woff'}],
               'weight': 'normal', 'style': 'normal'}],
    'iconDefinitions': {k: {'fontCharacter': '\\' + format(cp(v), 'x')} for k, v in MAP.items()},
}
json.dump(theme, open(os.path.join(OUT, 'endpunkt-product-icon-theme.json'), 'w', encoding='utf-8'), indent=2)
print(f'{len(MAP)} Icon-IDs, {len(codepoints)} Glyphen, woff {os.path.getsize(woff)} Bytes -> {OUT}')
