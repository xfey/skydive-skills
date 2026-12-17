[← Skydive Skills](../README.zh-CN.md) · [English](./downloads.md)

# 下载与 API

使用支持 [Agent Skills](https://agentskills.io/specification) 的工具时，可在 [skydive-skills.com](https://skydive-skills.com/) 打开应用页，切换到与软件界面一致的语言，点击「下载 Skills ZIP」。将压缩包里的各个文件夹解压到工具的技能目录，每个文件夹都包含 `SKILL.md` 及其引用的配图。

**[Photoshop](https://skydive-skills.com/apps/photoshop/)** &nbsp; [简体中文 ZIP](https://skydive-skills.com/downloads/agent-skills/photoshop-zh-CN.zip) · [English ZIP](https://skydive-skills.com/downloads/agent-skills/photoshop-en.zip)

## 克隆到本地或按应用导出

离线查阅时，克隆仓库后打开 [中文索引](../INDEX.zh-CN.md) 或 [英文索引](../INDEX.en.md)。也可以把索引文件的本地路径告诉 Skydive。

```bash
git clone https://github.com/xfey/skydive-skills.git
cd skydive-skills
```

源文件位于 `skills/<category>/<app>/<lang>/<slug>/SKILL.md`。导出脚本会按每篇指南 YAML 文件头中的 `name` 字段为文件夹命名。请使用 Python 3.12，选择新的输出目录。重复导出时，脚本会替换同名文件夹。

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r site/requirements.txt
python3 scripts/export_agent_skills.py --app photoshop --lang zh-CN --out ./export
```

- 重复传入 `--app` 可选择多个应用，省略则导出全部应用。
- 用 `--lang all` 同时导出两种语言。文件夹名和 YAML 中的 `name` 会自动加上 `-en` 或 `-zh-cn` 后缀。
- 将 `--out ./export` 换为 `--zip-dir ./bundles`，即可按应用和语言分别打包。

## 智能体索引与 API

| 用途 | 入口 |
| --- | --- |
| 查找应用及各语言索引 | [llms.txt](https://skydive-skills.com/llms.txt) · [apps.json](https://skydive-skills.com/api/apps.json) |
| 获取单个应用的指定语言指南列表 | [photoshop.zh-CN.json](https://skydive-skills.com/api/apps/photoshop.zh-CN.json) · [photoshop.zh-CN.jsonl](https://skydive-skills.com/api/apps/photoshop.zh-CN.jsonl) |
| 索引整个知识库 | [llms-full.txt](https://skydive-skills.com/llms-full.txt) · [catalog.json](https://skydive-skills.com/catalog.json) |

通过 `/api/apps/<app>.<lang>.json` 或 `.jsonl` 获取指南信息，通过 `/downloads/agent-skills/<app>-<lang>.zip` 下载文件。每条记录的 `rawUrl` 都指向对应的 Markdown 源文件。
