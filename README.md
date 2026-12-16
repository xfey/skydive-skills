# Skydive Skills

> A curated, search-friendly GUI tutorial & reference library for **OpenAI Skydive** and other computer-use agents.

Skydive can learn unfamiliar software workflows on the fly by reading documentation—**Skydive Skills** organizes practical, high-signal desktop application tutorials (shortcuts, exact UI paths, parameters, and visual diagrams) into a clean, one-hop `SKILL.md` library across applications and languages.

- **Web Search & Reader**: https://xfey.github.io/skydive-skills/
- **AI Entrypoint (`llms.txt`)**: [`llms.txt`](./llms.txt)
- **Language Indices**: [`INDEX.en.md`](./INDEX.en.md) · [`INDEX.zh-CN.md`](./INDEX.zh-CN.md)
- **Machine Catalog**: [`catalog.json`](./catalog.json)

---

## How to Use with Skydive

### 1. Direct Web Lookup (Zero Setup)
Ask Skydive to browse `https://xfey.github.io/skydive-skills/`, select the app or search a keyword, and follow the referenced tutorial.

### 2. Local Clone + Custom Instructions
Clone the repository locally:

```bash
git clone https://github.com/xfey/skydive-skills.git ~/skydive-skills
```

Add a short pointer to **ChatGPT Desktop → Settings → Integrations → Skydive → Custom Instructions**:

```text
When operating specialized desktop applications on tasks involving non-trivial workflows, techniques, or parameter tuning, check https://xfey.github.io/skydive-skills/ (or local ~/skydive-skills/INDEX.zh-CN.md / INDEX.en.md) for concise GUI reference tutorials.
```

### 3. Open `SKILL.md` Standard
Every tutorial lives in `<category>/<app>/<lang>/<skill-slug>/SKILL.md` with standard YAML frontmatter and local `./assets/` images, making individual skills directly reusable across Skydive bridges, Codex, Claude Code, and other Agent Skills loaders.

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
        SKILL.md      # Self-contained tutorial
        assets/       # Crisp visual diagrams & reference images
```

See [`CONTRIBUTING.md`](./CONTRIBUTING.md) for authoring conventions and validation commands.
