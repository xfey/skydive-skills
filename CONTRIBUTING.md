# Skydive Skills Conventions

`xfey/skydive-skills` is a curated, search-friendly GUI reference library for OpenAI Skydive and other computer-use agents.

## Core Principles

1. **Pure Reference Knowledge (Do Not Overstep)**: Provide concise, practical tutorials, shortcuts, exact menu paths, and parameter references. Do **not** add bloated generic SOPs, artificial preconditions, safety lectures, or subjective verification checklists that are not part of the tutorial itself.
2. **Focus on Tutorial-Worthy Content**: Skip trivial actions that Skydive already knows (e.g., how to open a file or click Save). Focus on real multi-step workflows, intermediate/advanced techniques, non-obvious tool combinations, and parameter recipes that communities actually write tutorials for. (For niche/specialized apps, essential core workflows are welcome.)
3. **One-Hop Self-Contained Skills**: No separate glossary lookups. Each language version under an app is completely self-contained and uses the authentic UI labels of that language.
4. **Shortcuts + Exact Menu Paths**: Prioritize macOS shortcuts (with Windows equivalents where helpful) and built-in command search alongside exact UI menu paths.
5. **Multilingual Union Sync**: For apps supporting multiple languages (e.g., `en` and `zh-CN`), research tutorials in all target languages, take the **union** of worthwhile topics, map exact official UI terminology, and publish the full union in every language using matching `<skill-slug>` directories.
6. **Rich, Crisp Visuals**: Include intuitive visual diagrams, parameter/curve schematics, layer-stack illustrations, or before/after previews inside each skill's `./assets/` directory (prefer clean localized SVGs and lightweight compressed PNG/WebP images; avoid broken hotlinks and copyrighted third-party screenshots).

## Directory Layout

```text
skills/
  <category>/               # image, design, video, 3d, audio, office, productivity, data, dev, system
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

Open http://localhost:8000/. The build replaces `dist/` each time. Relative links support both the local root and the GitHub Pages project path. Edit templates in `site/` and styles, scripts, or artwork in `site/static/`. The `FEATURES` mapping in `scripts/build_site.py` pairs featured tutorials with their cover images.

GitHub Pages should use **GitHub Actions** as its publishing source. The Pages workflow validates the checked-in indexes and deploys on pushes to `main` or a manual run.
