# Endpoint Dark

A dark theme for VS Code with matching file icons and product icons. Cool graphite surfaces and a single warm ember accent (`#ff8c42`) as the end point: status bar, cursor, keywords.

## What you get

| Choice | Where to pick it |
| --- | --- |
| **Endpoint Dark**: orange status bar | Color Theme |
| **Endpoint Dark (Quiet)**: dark status bar, orange only as an accent | Color Theme |
| **Endpoint Icons**: slim glyph icons in the theme palette, folders with a small orange end point | File Icon Theme |
| **Endpoint Product Icons**: rounded outline icons for the Activity Bar, tree arrows and common buttons | Product Icon Theme |

## Syntax colors

| Role | Color |
| --- | --- |
| Keywords, control flow | `#ff8c42` |
| Functions, methods | `#6cb4ff` |
| Types, classes | `#4fd1c5` |
| Strings | `#8fd9a8` |
| Numbers, constants | `#f4c06a` |
| Properties, keys | `#b6a6f7` |
| Parameters (italic) | `#f0b79a` |
| Regex, boolean, null | `#ff7a9c` |
| Decorators, macros | `#c792ea` |
| Comments (italic) | `#74809a` |

All syntax colors reach at least 4.5 : 1 contrast on the editor background (`#0f1218`).

## Languages

The same roles use the same colors everywhere. Tuned scopes include TypeScript/JavaScript (incl. JSX/TSX), HTML, CSS/SCSS/Less, JSON (nesting levels in different colors), YAML, TOML/INI, Markdown, Python, Rust (lifetimes, macros, attributes), Lua, SQL, Shell/PowerShell, Batch (`.bat`, `.cmd`), Dockerfile, Go, Java, Kotlin, C/C++, C#, PHP, Ruby and Diff.

VS Code has no built-in Kotlin grammar. The Kotlin colors are tuned for the grammars of the common Kotlin extensions (`fwcd.kotlin` and `mathiasfrohlich.Kotlin`).

Semantic highlighting is enabled and used by TypeScript, Rust and Python.

## Setup

1. Color theme: press `Ctrl+K Ctrl+T` and pick **Endpoint Dark** or **Endpoint Dark (Quiet)**.
2. File icons: open the Command Palette (`Ctrl+Shift+P`), run **Preferences: File Icon Theme** and pick **Endpoint Icons**.
3. Activity Bar and UI icons: run **Preferences: Product Icon Theme** and pick **Endpoint Product Icons**.

## Customize

Override the accent per user without touching the theme:

```json
"workbench.colorCustomizations": {
  "[Endpoint Dark]": {
    "statusBar.background": "#4fd1c5",
    "tab.activeBorderTop": "#4fd1c5"
  }
}
```

## Development

The theme file is generated from the palette in `tools/build-theme.js`:

```
node tools/build-theme.js themes
```

`tools/make-icon-theme.py` builds the file icons from the Seti sources and `tools/make-product-icons.py` builds the product icons from the Lucide font. Both need their source folders as the first argument.

Releases are published by GitHub Actions through Trusted Publishing: push a tag like `v0.4.1` after raising the version in `package.json`.

## Credits

The file icon glyphs come from [Seti UI](https://github.com/jesseweed/seti-ui) by Jesse Weed (MIT), as bundled with VS Code, recolored to the Endpoint palette. The product icons use [Lucide](https://lucide.dev) (ISC). See `ThirdPartyNotices.txt`.

Made by Nowak Development.
