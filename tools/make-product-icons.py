#!/usr/bin/env python3
"""Baut das Product Icon Theme 'Endpoint Product Icons' aus der Lucide-Icon-Schrift (ISC).
Aufruf: python3 make-product-icons.py <lucide-font-ordner> <ausgabe-ordner>"""
import json, os, sys
from fontTools import subset
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen

BAR_FONT = 'endpoint-bar-icons'
BAR_SCALE = 0.8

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
woff = os.path.join(OUT, 'endpoint-icons.woff')
subset.save_font(font, woff, opts)

bar_keys = sorted(k for k in MAP if k.endswith(('-view-icon', '-view-bar-icon')))
bar_codepoints = sorted({cp(MAP[k]) for k in bar_keys})


def scale_glyphs(target, factor):
    glyf, hmtx = target['glyf'], target['hmtx']
    cx = target['head'].unitsPerEm / 2
    cy = (target['hhea'].ascent + target['hhea'].descent) / 2
    matrix = (factor, 0, 0, factor, cx * (1 - factor), cy * (1 - factor))
    source = target.getGlyphSet()
    scaled = {}
    for name in target.getGlyphOrder():
        if glyf[name].numberOfContours == 0:
            continue
        pen = TTGlyphPen(source)
        source[name].draw(TransformPen(pen, matrix))
        scaled[name] = pen.glyph()
    for name, glyph in scaled.items():
        glyph.recalcBounds(glyf)
        glyf[name] = glyph
        hmtx[name] = (hmtx[name][0], getattr(glyph, 'xMin', 0))


bar = subset.load_font(os.path.join(SRC, 'lucide.woff'), opts)
bar_sub = subset.Subsetter(opts)
bar_sub.populate(unicodes=bar_codepoints)
bar_sub.subset(bar)
scale_glyphs(bar, BAR_SCALE)
bar_woff = os.path.join(OUT, f'{BAR_FONT}.woff')
subset.save_font(bar, bar_woff, opts)


def definition(key, name):
    entry = {'fontCharacter': '\\' + format(cp(name), 'x')}
    if key in bar_keys:
        entry['fontId'] = BAR_FONT
    return entry


theme = {
    'fonts': [{'id': 'endpoint-product-icons', 'src': [{'path': './endpoint-icons.woff', 'format': 'woff'}],
               'weight': 'normal', 'style': 'normal'},
              {'id': BAR_FONT, 'src': [{'path': f'./{BAR_FONT}.woff', 'format': 'woff'}],
               'weight': 'normal', 'style': 'normal'}],
    'iconDefinitions': {k: definition(k, v) for k, v in MAP.items()},
}
json.dump(theme, open(os.path.join(OUT, 'endpoint-product-icon-theme.json'), 'w', encoding='utf-8'), indent=2)
print(f'{len(MAP)} Icon-IDs, {len(codepoints)} Glyphen, woff {os.path.getsize(woff)} Bytes -> {OUT}')
print(f'{len(bar_keys)} Leisten-Icons, {len(bar_codepoints)} Glyphen auf {BAR_SCALE:.0%}, woff {os.path.getsize(bar_woff)} Bytes')
