# Skydive Skills

> A curated, atomic, search-friendly GUI reference & tutorial library for **OpenAI Skydive** and other computer-use agents.

Skydive can learn unfamiliar desktop workflows on the fly by reading documentation—**Skydive Skills** organizes practical intermediate and advanced desktop application capabilities (shortcuts, exact UI paths, parameter mechanics, and localized visual diagrams) into clean, one-hop `SKILL.md` references across applications and languages.

- **Web Search & Reader**: https://xfey.github.io/skydive-skills/
- **Compact AI Entrypoint (`llms.txt`)**: [`llms.txt`](./llms.txt) · Full listing: [`llms-full.txt`](https://xfey.github.io/skydive-skills/llms-full.txt)
- **Lightweight JSON API**: [`api/apps.json`](https://xfey.github.io/skydive-skills/api/apps.json) · Per-app JSON/JSONL: `api/apps/<app>.<lang>.json`
- **Language Indices**: [`INDEX.en.md`](./INDEX.en.md) · [`INDEX.zh-CN.md`](./INDEX.zh-CN.md)
- **Full Machine Catalog**: [`catalog.json`](./catalog.json)

---

## How to Use

### 1. Direct Web Lookup with Skydive (Zero Setup)
Ask Skydive to browse `https://xfey.github.io/skydive-skills/`, pick the target app or search a feature keyword, and follow the referenced guide.

### 2. Local Clone + Skydive Custom Instructions
Clone the repository locally:

```bash
git clone https://github.com/xfey/skydive-skills.git ~/skydive-skills
```

Add a short pointer to **ChatGPT Desktop → Settings → Integrations → Skydive → Custom Instructions**:

```text
When operating specialized desktop applications on tasks involving non-trivial workflows, features, or parameter tuning, check https://xfey.github.io/skydive-skills/ (or local ~/skydive-skills/INDEX.zh-CN.md / INDEX.en.md) for concise GUI reference guides.
```

### 3. Strict `agentskills.io` Export & Downloadable Bundles
Source guides live at `skills/<category>/<app>/<lang>/<skill-slug>/SKILL.md` so multilingual slugs stay aligned and web URLs stay clean.

For strict [Agent Skills](https://agentskills.io/specification) loaders (Codex, Claude Code, OpenGCUA, etc.) that require each folder name to match its frontmatter `name`, either download a prebuilt per-app bundle from:

```text
https://xfey.github.io/skydive-skills/downloads/agent-skills/<app>-<lang>.zip
```

or export locally with the included CLI:

```bash
# Export one app in a single language
python3 scripts/export_agent_skills.py --app photoshop --lang zh-CN --out ~/.agents/skills

# Export all apps in English
python3 scripts/export_agent_skills.py --lang en --out ./dist-agent-skills

# Export both languages together (auto-adds -en / -zh-cn suffixes to prevent name collisions)
python3 scripts/export_agent_skills.py --lang all --out ./dist-agent-skills
```

---

## Structure

```text
skills/
  <category>/<app>/
    app.json
    icon.svg
    INDEX.md          # Per-app overview across all languages
    <lang>/
      INDEX.md        # Per-app, per-language skill list
      <skill-slug>/
        SKILL.md      # Self-contained atomic reference guide
        assets/       # Crisp localized SVG/PNG visual diagrams
```

See [`CONTRIBUTING.md`](./CONTRIBUTING.md) for authoring conventions, validation commands, and local site preview.

---

## License & Notices

- **Code, build scripts & static site** (`scripts/`, `site/`, `.github/`): **MIT License**
- **Original reference guides & visual diagrams** (`skills/`): **CC BY 4.0**
- **Generated factual indexes & catalogs** (`INDEX*.md`, `llms*.txt`, `catalog.json`, `api/`): **CC0 1.0 Universal**

See [`LICENSE`](./LICENSE) and [`THIRD_PARTY_NOTICES.md`](./THIRD_PARTY_NOTICES.md) for full details and upstream documentation/localization acknowledgements.
