# Hillside 2001

A retro PyCharm theme inspired by the early 2000s desktop look: glossy blue window chrome, beige dialogs, a crisp white editor and chunky, colorful icons. It ships in two variants, **Hillside 2001** (day) and **Hillside 2001 Night**, and works in PyCharm and other JetBrains IDEs.

![Hillside 2001 Night](![alt text](docs/hillside_night.png))

![Hillside 2001 Day](docs/hillside_day.png)


## What's included

- **Two UI themes**: title bar, toolbars, tool windows, tabs, buttons, menus, progress bars, tooltips and notifications.
- **Two editor color schemes** with Python tuned highlighting: keywords, strings, docstrings, numbers, comments, decorators, built-ins, `self`, function and class definitions, console output, breakpoints, search results and inspections.
- **About 120 XP-style icons**, replacing the standard IDE icons: folders, file types, code structure, run and debug controls, tool window buttons, status icons and the window title buttons.
- **Folder icons that change with the folder name**, so `db`, `core`, `src`, `models`, `tests` and about 200 other common names each get their own badge.
- **File icons by type**, for Python, Markdown, JSON, YAML, config files, Office documents, spreadsheets, PDF, SQL, shell scripts, images, Docker and Git files, and more.

### Palette

| Role | Day | Night |
|---|---|---|
| Title bar | `#0058EE` | `#163FA8` |
| Window face | `#ECE9D8` | `#2F2D28` |
| Editor background | `#FFFFFF` | `#121A2E` |
| Default text | `#1A1A1A` | `#E6E3D3` |
| Keyword | `#0046D5` | `#5C9DFF` |
| String | `#2A7D1C` | `#7FD45A` |
| Number | `#C45A00` | `#FFA94D` |
| Comment | `#7A7A5C` | `#8A9078` |
| Selection | `#316AC5` | `#316AC5` |
| Caret | `#000000` | `#FFC83C` |
| Active tab edge | `#FFC83C` | `#FFC83C` |

The full palettes are the `DAY` and `NIGHT` dictionaries at the top of `build_plugin.py`.

## Icons

![General icons](docs/icons.png)

### Folders by name

Each folder keeps the yellow folder shape and gets a badge that says what it holds. Tests get a green folder, while source and virtual environment folders get a blue one.

![Folder icons on light and dark backgrounds](docs/folders.png)

| Badge | Folder names |
|---|---|
| Blue database | `db`, `database`, `databases`, `repository`, `repositories`, `repo`, `repos`, `dao`, `crud`, `sql`, `persistence` |
| Green data drum | `data`, `datasets`, `dataset`, `fixtures`, `seeds`, `seed`, `dumps` |
| Chip | `core`, `kernel`, `engine`, `internal`, `common`, `shared`, `domain` |
| Code `</>` (blue folder) | `src`, `source`, `sources`, `lib`, `libs`, `app`, `apps`, `pkg` |
| Cube | `models`, `model`, `entities`, `entity`, `orm` |
| Braces `{ }` | `schemas`, `schema`, `dto`, `dtos`, `types`, `typings`, `interfaces`, `contracts`, `serializers` |
| Globe | `api`, `apis`, `routes`, `routers`, `router`, `endpoints`, `web`, `http`, `www`, `public`, `static`, `i18n`, `locales`, `locale`, `lang` |
| Blue gear | `services`, `service`, `providers`, `handlers`, `controllers`, `usecases`, `use_cases` |
| Silver gear | `config`, `configs`, `configuration`, `conf`, `settings`, `.vscode`, `.idea`, `.claude`, `.platform`, `.config` |
| Wrench | `utils`, `util`, `helpers`, `helper`, `tools`, `tooling`, `misc`, `support` |
| Picture | `assets`, `images`, `img`, `imgs`, `media`, `icons`, `fonts`, `resources`, `res` |
| Terminal | `scripts`, `script`, `bin`, `cli`, `commands`, `command` |
| Window | `templates`, `template`, `views`, `view`, `ui`, `components`, `layouts`, `pages`, `frontend`, `widgets`, `screens` |
| Up and down arrows | `migrations`, `migration`, `alembic`, `versions`, `upgrades` |
| Padlock | `auth`, `authentication`, `authorization`, `security`, `permissions`, `secrets`, `certs`, `keys` |
| Branch | `.git`, `.github`, `.gitlab`, `.husky` |
| Package box | `node_modules`, `vendor`, `packages`, `dist`, `build`, `target`, `out`, `deps`, `site-packages` |
| Log page | `logs`, `log`, `reports`, `coverage`, `htmlcov` |
| Document | `docs`, `doc`, `documentation`, `wiki`, `guides`, `openspec` |
| Speech bubble | `messages`, `notifications`, `notification`, `chat` |
| Sparkle | `ai`, `ml`, `llm`, `agents`, `agent`, `prompts`, `skills`, `superpowers` |
| Lightning bolt | `events`, `signals`, `middleware`, `middlewares`, `listeners`, `subscribers` |
| Hook | `hooks` |
| Notebook | `notebooks`, `notebook`, `jupyter` |
| Python (blue folder) | `.venv`, `venv`, `env`, `virtualenv`, `__pycache__`, `python` |
| Container | `docker`, `.docker`, `deploy`, `deployment`, `infra`, `k8s`, `kubernetes`, `helm`, `terraform`, `ops` |
| Clock | `workers`, `worker`, `jobs`, `tasks`, `celery`, `cron`, `schedulers`, `queue`, `queues` |
| Envelope | `email`, `emails`, `mail`, `mailers` |
| Check (green folder) | `tests`, `test`, `__tests__`, `spec`, `specs`, `e2e`, `integration`, `unit`, `testing`, `mocks`, `fakes` |

Names are matched case-insensitively. Any other folder gets the plain yellow folder.

### Files by type

![File icons on light and dark backgrounds](docs/files.png)

## Installation

1. Download or build `build/Hillside2001.jar`.
2. In PyCharm, open **Settings → Plugins → ⚙ → Install Plugin from Disk…** and choose the jar.
3. Restart PyCharm so every icon reloads.
4. Open **Settings → Appearance & Behavior → Appearance → Theme** and pick **Hillside 2001** or **Hillside 2001 Night**. The matching editor color scheme is selected along with it.

Turn off other icon plugins (for example Atom Material Icons). They replace the same icons and win over this theme.

Only want the editor colors? Import `build/Hillside2001.icls` or `build/Hillside2001Night.icls` from **Settings → Editor → Color Scheme → ⚙ → Import Scheme**.

To uninstall, remove **Hillside 2001** under **Settings → Plugins → Installed**.

### Compatibility

- Built and checked against PyCharm 2026.1. The plugin declares 2025.1 as its minimum version, which hasn't been tested.
- Designed for the New UI. The themes build on PyCharm's own New UI Light and Dark themes.
- The name-based icons stay active while the plugin is enabled, even under another theme.

## Building from source

Requirements:

- Python 3.9 or newer (standard library only)
- JDK 21 or newer, with `javac` on the `PATH`
- PyCharm installed under `C:\Program Files\JetBrains` (the build compiles against its libraries)

```sh
python build_plugin.py
```

The build writes:

| File | What it is |
|---|---|
| `build/Hillside2001.jar` | The installable plugin |
| `build/Hillside2001.icls`, `build/Hillside2001Night.icls` | Standalone editor color schemes |
| `build/java/hillside/HillsideIcons.java` | Generated source of the name-based icon provider |

The build also checks its own output: the theme files parse, each theme points to its editor scheme, every mapped icon exists in the jar, and every folder and file icon was generated.

## Project layout

| Path | Purpose |
|---|---|
| `build_plugin.py` | Color palettes, UI keys, editor scheme generator, Java provider template and jar packaging |
| `icons.py` | All icon artwork (SVG drawn in code), the mapping to IDE icon paths, and the folder and file name tables |
| `index.html` | Interactive design preview with a Day / Night switch |
| `docs/` | Images used in this README |

## Customizing

- **Colors**: edit the `DAY` or `NIGHT` dictionary in `build_plugin.py` and rebuild. Both must have the same keys; the build checks this.
- **Folder names**: add names to an entry in the `FOLDERS` table in `icons.py`. Each name may appear only once.
- **File types**: add extensions (with a leading dot) or exact file names to the `FILES` table in `icons.py`.
- **New badge**: draw it in `ICONS` on a 16 unit grid using the `C` color table, then add a `FOLDERS` entry with the same key. The folder icon is generated automatically.
- **Replace another IDE icon**: add its path to `MAPPING` in `icons.py`. Look the path up inside PyCharm's `lib` jars.

Rebuild with `python build_plugin.py` and reinstall the jar after any change.

## How it works

- **Themes**: each variant is a `.theme.json` file. It sets UI colors and maps the IDE's icon paths to the bundled SVGs. A `themeProvider` entry in `plugin.xml` registers it.
- **Editor schemes**: `.icls` XML files generated from the same palette and linked from each theme.
- **Name-based icons**: a small Java class (`hillside.HillsideIcons`) registered as an `iconProvider` and a `fileIconProvider`. It looks up the lowercased folder or file name, or the file extension, in tables generated from `icons.py`, and returns a cached icon. The lookup is a single hash map read per node, so it has no measurable cost.

## Known limitations

- PyCharm can't draw rounded window corners, beveled panels or gradient tool windows, so those parts of the preview are approximated with flat colors.
- Folders that PyCharm marks specially (source roots, excluded folders, `.venv` as a library root) may keep PyCharm's own icon.
- Icons not covered by `MAPPING`, such as some plugin icons, gutter markers and small toolbar actions, keep the standard look.
