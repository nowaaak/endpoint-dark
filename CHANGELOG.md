# Changelog

## 0.5.1

- Kotlin (`.kt`, `.kts`): annotations in the decorator color, package and import paths as namespaces, code inside `${...}` string templates no longer takes the string color.
- Batch (`.bat`, `.cmd`): commands like `echo` and `set` in the function color as in Shell, `%VAR%` in the variable color, `REM` comments fully dimmed.

## 0.5.0

- Renamed everything to **Endpoint**: **Endpoint Dark**, **Endpoint Dark (Quiet)**, **Endpoint Icons** and **Endpoint Product Icons**.
- Breaking: theme labels and icon theme ids changed. If VS Code falls back to the default theme after the update, pick the Endpoint themes again (`workbench.colorTheme`, `workbench.iconTheme`, `workbench.productIconTheme`).

## 0.4.1

- Activity Bar: support for the modern UI in VS Code 1.148. The active item now shows an ember tile with an orange icon, hover shows a neutral tile.
- Product icons: view icons in the Activity Bar and panel are drawn at 80 % for a calmer look.
- Context menus and lists: visible hover background, selected items now stand out more clearly than hovered ones.

## 0.4.0

- New **Endpunkt Product Icons**: rounded outline icons for the Activity Bar (Explorer, Search, Source Control, Run, Extensions, Accounts, Settings), tree arrows and common buttons.

## 0.3.0

- Icons: **Endpunkt Icons** now uses slim Seti glyphs recolored to the Endpunkt palette (about 240 extensions, 100 file names, 80 languages). Folders keep the small orange end point.
- UI: orange-tinted selection in menus, subtle active background in the activity bar, clearer hover tooltips.
- Renamed the quiet variant to **Endpunkt Dark (Quiet)**. Documentation is now in English.

## 0.2.0

- New variant **Endpunkt Dark (Quiet)** with a dark status bar.
- New file icon set and extension icon.

## 0.1.0

- First release: workbench colors, syntax highlighting and semantic tokens.
