[← Skydive Skills](../README.md) · [简体中文](./downloads.zh-CN.md)

# Downloads and API

For [Agent Skills](https://agentskills.io/specification) tools, open an app on [skydive-skills.com](https://skydive-skills.com/), switch to the language of your app and select **Download Skills ZIP**. Extract the folders into your tool’s skills directory. Each folder contains a `SKILL.md` and any illustrations it references.

**[Photoshop](https://skydive-skills.com/apps/photoshop/)** &nbsp; [English ZIP](https://skydive-skills.com/downloads/agent-skills/photoshop-en.zip) · [简体中文 ZIP](https://skydive-skills.com/downloads/agent-skills/photoshop-zh-CN.zip)

## Clone the library or export selected apps

For offline reading, clone the repository and start with [INDEX.en.md](../INDEX.en.md) or [INDEX.zh-CN.md](../INDEX.zh-CN.md). You can also give Skydive the local path to either index.

```bash
git clone https://github.com/xfey/skydive-skills.git
cd skydive-skills
```

Source guides live at `skills/<category>/<app>/<lang>/<slug>/SKILL.md`. The exporter names each folder after the `name` in its guide’s YAML frontmatter. Use Python 3.12 and a fresh output directory. Running the exporter again replaces matching folders.

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r site/requirements.txt
python3 scripts/export_agent_skills.py --app photoshop --lang en --out ./export
```

- Repeat `--app` to select several apps or omit it to export all apps.
- Use `--lang all` to keep both languages together. Folder names and YAML names get `-en` or `-zh-cn` suffixes.
- Use `--zip-dir ./bundles` in place of `--out ./export` for a separate ZIP per app and language.

## Indexes and API for agents

| Use case | Endpoint |
| --- | --- |
| Find an app and its language indexes | [llms.txt](https://skydive-skills.com/llms.txt) · [apps.json](https://skydive-skills.com/api/apps.json) |
| List guides for one app and language | [photoshop.en.json](https://skydive-skills.com/api/apps/photoshop.en.json) · [photoshop.en.jsonl](https://skydive-skills.com/api/apps/photoshop.en.jsonl) |
| Index the full library | [llms-full.txt](https://skydive-skills.com/llms-full.txt) · [catalog.json](https://skydive-skills.com/catalog.json) |

Use `/api/apps/<app>.<lang>.json` or `.jsonl` for guide metadata and `/downloads/agent-skills/<app>-<lang>.zip` for the files. Each guide’s `rawUrl` points to its Markdown source.
