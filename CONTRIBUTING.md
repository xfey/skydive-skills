# Skydive Skills Conventions

`xfey/skydive-skills` is a curated, search-friendly GUI reference library for OpenAI Skydive and other computer-use agents.

## Core Principles

1. **Atomic High-Level Reference Manual (Not Case-Study Lessons)**:
   - Frame skills around **specific features, tools, panels, mechanics, or general-purpose workflows**—not fictional mini-projects or arbitrary props (e.g., write *"Radial Repeat: Instance Count, Radius, and Split Handles"*, not *"Construct a 12-Petal Flower Logo"*).
   - Explain clearly: where the feature lives (macOS/Windows shortcuts, command search, exact menu/panel paths), how core controls/handles/modifier keys work, how key modes or options differ, and typical parameter ranges or formulas.
   - General-purpose multi-step technique recipes (e.g., *Teal & Orange Color Grading*, *8-bit & 16-bit Frequency Separation*, *Dual-CST Log Node Tree*, *Fairlight Sidechain Ducking to −14 LUFS*) are welcome as long as they stay general and avoid fictional scene/character binding.
2. **Pure Reference Knowledge (Do Not Overstep)**: Keep every `SKILL.md` concise and directly scannable. Do **not** add bloated generic AI SOPs, artificial preconditions checklists, safety lectures, or subjective verification filler.
3. **Calibrated Coverage (No Preset Count)**:
   - For mainstream applications, cover genuinely useful **intermediate and advanced** capabilities users actually look up; skip trivial single-click basics.
   - For niche/specialized applications, also include **essential core workflows** alongside intermediate and advanced capabilities.
   - Never aim for an arbitrary skill count—cover every practical capability worth referencing, and stop once additional topics would become trivial or redundant.
4. **One-Hop Self-Contained Skills**: No separate glossary lookups. Each language version under an app is completely self-contained and uses the authentic official UI labels of that language.
5. **Shortcuts + Exact Menu Paths**: Prioritize macOS shortcuts (with Windows equivalents in parentheses) and built-in command search alongside exact UI menu paths.
6. **Multilingual Union Sync**: For apps supporting multiple languages (e.g., `en` and `zh-CN`), research documentation and tutorials in all target languages, take the **union** of worthwhile topics, map authentic official UI terminology, and publish the full union in every language using matching `<skill-slug>` directories.
7. **Rich, Crisp Visuals**: Include intuitive visual diagrams, control/handle schematics, parameter/curve charts, node/layer stacks, or effect comparisons inside each skill's `./assets/` directory (prefer clean localized SVGs and lightweight compressed PNG/WebP images; avoid broken hotlinks and copyrighted third-party screenshots). Diagrams should illustrate tool mechanics and parameter structure rather than arbitrary story scenes.
8. **Per-App Feature Sections (`app.json` `sections`)**: Organize each application's skills into 5–8 domain-authentic feature modules inside `app.json`'s `sections` array (each entry has a lowercase hyphenated `id`, localized `title` covering all app languages, and ordered `skills` slug list covering 100% of the app's skills with no duplicates). Both the static website's app overview page and the generated `INDEX.md` files group skills by these sections.

## Directory Layout

```text
skills/
  <category>/               # image, design, video, 3d, audio, office, productivity, data, system
    <app>/                  # lowercase slug, e.g. photoshop
      app.json              # app metadata (see templates/app.template.json)
      icon.svg              # clean square vector icon for the static site
      INDEX.md              # auto-generated per-app index
      <lang>/               # BCP-47 language code, e.g. en, zh-CN
        INDEX.md            # auto-generated per-app, per-language index
        <skill-slug>/       # matching slug across languages for the same topic
          SKILL.md          # skill document with YAML frontmatter
          assets/           # local images referenced via ./assets/...
```

## Validation & Indexing

Install the dependencies listed below, then run the indexer after editing skills.

```bash
python3 scripts/build_index.py
```

This validates all `app.json` and `SKILL.md` files (including relative image links and cross-language parity checks) and regenerates `INDEX.<lang>.md`, per-app `INDEX.md`, `llms.txt`, and `catalog.json`.

The same command refreshes the app directory and counts in [README.md](./README.md) and [README.zh-CN.md](./README.zh-CN.md). Each directory counts only guides in its own language. Keep manual edits outside the `<!-- apps:start -->` and `<!-- apps:end -->` markers.

Run `python3 scripts/build_index.py --check` to validate without writing files. It fails if any generated files are stale.

## Website preview

Use Python 3.12 and run these commands from the repository root.

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r site/requirements.txt
python3 scripts/build_index.py --check
python3 scripts/build_site.py
python3 -m http.server 8000 --directory dist
```

Open http://localhost:8000/. The build replaces `dist/` each time. Relative links support both the local root and the GitHub Pages project path. Edit templates in `site/` and styles, scripts, or artwork in `site/static/`.

GitHub Pages should use **GitHub Actions** as its publishing source. The Pages workflow validates the checked-in indexes and deploys on pushes to `main` or a manual run.
