<h1 align="center">
  <a href="https://skydive-skills.com/"><img src="./assets/readme/hero.png" width="100%" alt="Skydive Skills — 4,000+ 项 CUA skills，覆盖 60+ 款应用"></a>
</h1>

<p align="center">
  <a href="https://skydive-skills.com/"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/logo/book-white.svg"><img src="./assets/logo/book.svg" width="26" height="26" align="absmiddle" alt=""></picture>&nbsp;<strong>skydive-skills.com</strong></a>
  <br>
  <a href="#应用目录">应用目录</a>
  · <a href="#下载">下载</a>
  · <a href="#参与贡献">参与贡献</a>
  · <a href="./README.md">English</a>
</p>

**Skydive Skills** 是面向 [OpenAI Skydive](https://openai.com/index/meet-skydive/) 等计算机操作智能体的开源 CUA skills 库。每篇 `SKILL.md` 讲解一项具体操作，提供简体中文和英文两个版本，方便智能体按界面语言查找菜单路径、快捷键和参数设置。

## 在 Skydive 中试用

无需安装技能包。在 Illustrator 里选中一个形状，把这段话发给 Skydive。

> 请在 skydive-skills.com 查找 Illustrator 的「径向重复」，把选中的形状沿圆周均匀排成 12 个实例。让它们保持关联，这样改一个就能全部更新。

[Illustrator 指南](https://skydive-skills.com/skills/design/illustrator/zh-CN/radial-repeat/)给出了菜单路径 **对象 → 重复 → 径向**。将**实例数**设为 **12**，相邻实例的夹角就是 30°。双击任一实例即可编辑原稿。

[![Illustrator 径向重复将一个原始形状排成 12 个关联实例，角间距为 30°](./skills/design/illustrator/zh-CN/radial-repeat/assets/setup.svg)](https://skydive-skills.com/skills/design/illustrator/zh-CN/radial-repeat/)

### 更多示例

- **Photoshop** · [在 8 位和 16 位人像中用高低频分离肤色与纹理](https://skydive-skills.com/skills/image/photoshop/zh-CN/frequency-separation/)
- **DaVinci Resolve** · [用双 CST 节点为索尼 S-Log3 素材调色并输出 Rec.709](https://skydive-skills.com/skills/video/davinci-resolve/zh-CN/log-cst-node-tree/)
- **Excel** · [在数据透视表中对比上年同月，计算同比增长率](https://skydive-skills.com/skills/office/excel/zh-CN/pivot-year-over-year/)

### 自定义指令

要让 Skydive 在后续任务中也查阅指南，在 ChatGPT 中打开 [Skydive 设置](https://help.openai.com/en/articles/20001745-using-skydive-on-your-mac)，点击「自定义指令」（Custom instructions）旁的「编辑」，粘贴下面这段话。

```text
遇到不熟悉的桌面操作时，请先查阅 https://skydive-skills.com/llms.txt。
根据当前应用和界面语言选择索引，找到对应的 SKILL.md，
参考其中的菜单路径、快捷键和参数设置完成操作。
```

## 应用目录

点击应用名查看中文指南，旁边的数字是该应用的 CUA skills 数量。也可以[按功能搜索所有应用](https://skydive-skills.com/)。

<!-- apps:start -->

| 11 个分类 · 66 款应用 · 4,186 项 CUA skills |
| --- |
| **图像处理**<br><kbd><a href="./skills/image/affinity-photo/zh-CN/INDEX.md"><img src="./skills/image/affinity-photo/icon.svg" width="16" height="16" alt="" align="absmiddle"> Affinity Photo</a> 62</kbd> <kbd><a href="./skills/image/capture-one/zh-CN/INDEX.md"><img src="./skills/image/capture-one/icon.svg" width="16" height="16" alt="" align="absmiddle"> Capture One</a> 57</kbd> <kbd><a href="./skills/image/gimp/zh-CN/INDEX.md"><img src="./skills/image/gimp/icon.svg" width="16" height="16" alt="" align="absmiddle"> GIMP</a> 99</kbd> <kbd><a href="./skills/image/lightroom-classic/zh-CN/INDEX.md"><img src="./skills/image/lightroom-classic/icon.svg" width="16" height="16" alt="" align="absmiddle"> Lightroom Classic</a> 66</kbd> <kbd><a href="./skills/image/photoshop/zh-CN/INDEX.md"><img src="./skills/image/photoshop/icon.svg" width="16" height="16" alt="" align="absmiddle"> Photoshop</a> 66</kbd> <kbd><a href="./skills/image/pixelmator-pro/zh-CN/INDEX.md"><img src="./skills/image/pixelmator-pro/icon.svg" width="16" height="16" alt="" align="absmiddle"> Pixelmator Pro</a> 55</kbd> |
| **矢量与 UI 设计**<br><kbd><a href="./skills/design/affinity-designer/zh-CN/INDEX.md"><img src="./skills/design/affinity-designer/icon.svg" width="16" height="16" alt="" align="absmiddle"> Affinity Designer</a> 77</kbd> <kbd><a href="./skills/design/figma/zh-CN/INDEX.md"><img src="./skills/design/figma/icon.svg" width="16" height="16" alt="" align="absmiddle"> Figma</a> 58</kbd> <kbd><a href="./skills/design/illustrator/zh-CN/INDEX.md"><img src="./skills/design/illustrator/icon.svg" width="16" height="16" alt="" align="absmiddle"> Illustrator</a> 35</kbd> <kbd><a href="./skills/design/indesign/zh-CN/INDEX.md"><img src="./skills/design/indesign/icon.svg" width="16" height="16" alt="" align="absmiddle"> InDesign</a> 58</kbd> <kbd><a href="./skills/design/inkscape/zh-CN/INDEX.md"><img src="./skills/design/inkscape/icon.svg" width="16" height="16" alt="" align="absmiddle"> Inkscape</a> 108</kbd> <kbd><a href="./skills/design/sketch/zh-CN/INDEX.md"><img src="./skills/design/sketch/icon.svg" width="16" height="16" alt="" align="absmiddle"> Sketch</a> 44</kbd> |
| **视频剪辑与后期**<br><kbd><a href="./skills/video/after-effects/zh-CN/INDEX.md"><img src="./skills/video/after-effects/icon.svg" width="16" height="16" alt="" align="absmiddle"> After Effects</a> 64</kbd> <kbd><a href="./skills/video/capcut/zh-CN/INDEX.md"><img src="./skills/video/capcut/icon.svg" width="16" height="16" alt="" align="absmiddle"> CapCut</a> 55</kbd> <kbd><a href="./skills/video/davinci-resolve/zh-CN/INDEX.md"><img src="./skills/video/davinci-resolve/icon.svg" width="16" height="16" alt="" align="absmiddle"> DaVinci Resolve</a> 64</kbd> <kbd><a href="./skills/video/final-cut-pro/zh-CN/INDEX.md"><img src="./skills/video/final-cut-pro/icon.svg" width="16" height="16" alt="" align="absmiddle"> Final Cut Pro</a> 90</kbd> <kbd><a href="./skills/video/obs-studio/zh-CN/INDEX.md"><img src="./skills/video/obs-studio/icon.svg" width="16" height="16" alt="" align="absmiddle"> OBS</a> 52</kbd> <kbd><a href="./skills/video/premiere-pro/zh-CN/INDEX.md"><img src="./skills/video/premiere-pro/icon.svg" width="16" height="16" alt="" align="absmiddle"> Premiere Pro</a> 79</kbd> |
| **3D 建模与渲染**<br><kbd><a href="./skills/3d/autocad/zh-CN/INDEX.md"><img src="./skills/3d/autocad/icon.svg" width="16" height="16" alt="" align="absmiddle"> AutoCAD</a> 78</kbd> <kbd><a href="./skills/3d/bambu-studio/zh-CN/INDEX.md"><img src="./skills/3d/bambu-studio/icon.svg" width="16" height="16" alt="" align="absmiddle"> Bambu Studio</a> 68</kbd> <kbd><a href="./skills/3d/blender/zh-CN/INDEX.md"><img src="./skills/3d/blender/icon.svg" width="16" height="16" alt="" align="absmiddle"> Blender</a> 72</kbd> <kbd><a href="./skills/3d/cinema-4d/zh-CN/INDEX.md"><img src="./skills/3d/cinema-4d/icon.svg" width="16" height="16" alt="" align="absmiddle"> Cinema 4D</a> 82</kbd> <kbd><a href="./skills/3d/fusion/zh-CN/INDEX.md"><img src="./skills/3d/fusion/icon.svg" width="16" height="16" alt="" align="absmiddle"> Fusion</a> 62</kbd> <kbd><a href="./skills/3d/kicad/zh-CN/INDEX.md"><img src="./skills/3d/kicad/icon.svg" width="16" height="16" alt="" align="absmiddle"> KiCad</a> 83</kbd> <kbd><a href="./skills/3d/rhino/zh-CN/INDEX.md"><img src="./skills/3d/rhino/icon.svg" width="16" height="16" alt="" align="absmiddle"> Rhino</a> 54</kbd> <kbd><a href="./skills/3d/sketchup/zh-CN/INDEX.md"><img src="./skills/3d/sketchup/icon.svg" width="16" height="16" alt="" align="absmiddle"> SketchUp</a> 63</kbd> <kbd><a href="./skills/3d/unity/zh-CN/INDEX.md"><img src="./skills/3d/unity/icon.svg" width="16" height="16" alt="" align="absmiddle"> Unity</a> 76</kbd> <kbd><a href="./skills/3d/unreal-engine/zh-CN/INDEX.md"><img src="./skills/3d/unreal-engine/icon.svg" width="16" height="16" alt="" align="absmiddle"> Unreal Engine</a> 85</kbd> |
| **音频与音乐制作**<br><kbd><a href="./skills/audio/ableton-live/zh-CN/INDEX.md"><img src="./skills/audio/ableton-live/icon.svg" width="16" height="16" alt="" align="absmiddle"> Live</a> 53</kbd> <kbd><a href="./skills/audio/audacity/zh-CN/INDEX.md"><img src="./skills/audio/audacity/icon.svg" width="16" height="16" alt="" align="absmiddle"> Audacity</a> 51</kbd> <kbd><a href="./skills/audio/audition/zh-CN/INDEX.md"><img src="./skills/audio/audition/icon.svg" width="16" height="16" alt="" align="absmiddle"> Audition</a> 51</kbd> <kbd><a href="./skills/audio/fl-studio/zh-CN/INDEX.md"><img src="./skills/audio/fl-studio/icon.svg" width="16" height="16" alt="" align="absmiddle"> FL Studio</a> 63</kbd> <kbd><a href="./skills/audio/logic-pro/zh-CN/INDEX.md"><img src="./skills/audio/logic-pro/icon.svg" width="16" height="16" alt="" align="absmiddle"> Logic Pro</a> 63</kbd> <kbd><a href="./skills/audio/reaper/zh-CN/INDEX.md"><img src="./skills/audio/reaper/icon.svg" width="16" height="16" alt="" align="absmiddle"> REAPER</a> 62</kbd> |
| **办公与演示**<br><kbd><a href="./skills/office/acrobat/zh-CN/INDEX.md"><img src="./skills/office/acrobat/icon.svg" width="16" height="16" alt="" align="absmiddle"> Acrobat</a> 66</kbd> <kbd><a href="./skills/office/excel/zh-CN/INDEX.md"><img src="./skills/office/excel/icon.svg" width="16" height="16" alt="" align="absmiddle"> Excel</a> 62</kbd> <kbd><a href="./skills/office/keynote/zh-CN/INDEX.md"><img src="./skills/office/keynote/icon.svg" width="16" height="16" alt="" align="absmiddle"> Keynote</a> 52</kbd> <kbd><a href="./skills/office/libreoffice/zh-CN/INDEX.md"><img src="./skills/office/libreoffice/icon.svg" width="16" height="16" alt="" align="absmiddle"> LibreOffice</a> 109</kbd> <kbd><a href="./skills/office/numbers/zh-CN/INDEX.md"><img src="./skills/office/numbers/icon.svg" width="16" height="16" alt="" align="absmiddle"> Numbers</a> 70</kbd> <kbd><a href="./skills/office/pages/zh-CN/INDEX.md"><img src="./skills/office/pages/icon.svg" width="16" height="16" alt="" align="absmiddle"> Pages</a> 64</kbd> <kbd><a href="./skills/office/powerpoint/zh-CN/INDEX.md"><img src="./skills/office/powerpoint/icon.svg" width="16" height="16" alt="" align="absmiddle"> PowerPoint</a> 46</kbd> <kbd><a href="./skills/office/word/zh-CN/INDEX.md"><img src="./skills/office/word/icon.svg" width="16" height="16" alt="" align="absmiddle"> Word</a> 54</kbd> <kbd><a href="./skills/office/wps-office/zh-CN/INDEX.md"><img src="./skills/office/wps-office/icon.svg" width="16" height="16" alt="" align="absmiddle"> WPS</a> 129</kbd> |
| **效率与笔记**<br><kbd><a href="./skills/productivity/miro/zh-CN/INDEX.md"><img src="./skills/productivity/miro/icon.svg" width="16" height="16" alt="" align="absmiddle"> Miro</a> 57</kbd> <kbd><a href="./skills/productivity/notion/zh-CN/INDEX.md"><img src="./skills/productivity/notion/icon.svg" width="16" height="16" alt="" align="absmiddle"> Notion</a> 54</kbd> <kbd><a href="./skills/productivity/obsidian/zh-CN/INDEX.md"><img src="./skills/productivity/obsidian/icon.svg" width="16" height="16" alt="" align="absmiddle"> Obsidian</a> 54</kbd> <kbd><a href="./skills/productivity/zotero/zh-CN/INDEX.md"><img src="./skills/productivity/zotero/icon.svg" width="16" height="16" alt="" align="absmiddle"> Zotero</a> 50</kbd> |
| **数据分析与可视化**<br><kbd><a href="./skills/data/power-bi/zh-CN/INDEX.md"><img src="./skills/data/power-bi/icon.svg" width="16" height="16" alt="" align="absmiddle"> Power BI</a> 50</kbd> <kbd><a href="./skills/data/qgis/zh-CN/INDEX.md"><img src="./skills/data/qgis/icon.svg" width="16" height="16" alt="" align="absmiddle"> QGIS</a> 68</kbd> <kbd><a href="./skills/data/tableau/zh-CN/INDEX.md"><img src="./skills/data/tableau/icon.svg" width="16" height="16" alt="" align="absmiddle"> Tableau</a> 74</kbd> <kbd><a href="./skills/data/tradingview/zh-CN/INDEX.md"><img src="./skills/data/tradingview/icon.svg" width="16" height="16" alt="" align="absmiddle"> TradingView</a> 63</kbd> |
| **系统与效率工具**<br><kbd><a href="./skills/system/macos-finder/zh-CN/INDEX.md"><img src="./skills/system/macos-finder/icon.svg" width="16" height="16" alt="" align="absmiddle"> Finder</a> 38</kbd> <kbd><a href="./skills/system/macos-preview/zh-CN/INDEX.md"><img src="./skills/system/macos-preview/icon.svg" width="16" height="16" alt="" align="absmiddle"> Preview</a> 37</kbd> <kbd><a href="./skills/system/macos-shortcuts/zh-CN/INDEX.md"><img src="./skills/system/macos-shortcuts/icon.svg" width="16" height="16" alt="" align="absmiddle"> Shortcuts</a> 60</kbd> <kbd><a href="./skills/system/powertoys/zh-CN/INDEX.md"><img src="./skills/system/powertoys/icon.svg" width="16" height="16" alt="" align="absmiddle"> PowerToys</a> 79</kbd> <kbd><a href="./skills/system/raycast/zh-CN/INDEX.md"><img src="./skills/system/raycast/icon.svg" width="16" height="16" alt="" align="absmiddle"> Raycast</a> 42</kbd> |
| **网页与云服务**<br><kbd><a href="./skills/web/cloudflare/zh-CN/INDEX.md"><img src="./skills/web/cloudflare/icon.svg" width="16" height="16" alt="" align="absmiddle"> Cloudflare</a> 78</kbd> <kbd><a href="./skills/web/ga4/zh-CN/INDEX.md"><img src="./skills/web/ga4/icon.svg" width="16" height="16" alt="" align="absmiddle"> GA4</a> 57</kbd> <kbd><a href="./skills/web/github-web/zh-CN/INDEX.md"><img src="./skills/web/github-web/icon.svg" width="16" height="16" alt="" align="absmiddle"> GitHub</a> 65</kbd> <kbd><a href="./skills/web/google-workspace/zh-CN/INDEX.md"><img src="./skills/web/google-workspace/icon.svg" width="16" height="16" alt="" align="absmiddle"> Google Workspace</a> 64</kbd> <kbd><a href="./skills/web/youtube-studio/zh-CN/INDEX.md"><img src="./skills/web/youtube-studio/icon.svg" width="16" height="16" alt="" align="absmiddle"> YT Studio</a> 51</kbd> |
| **游戏**<br><kbd><a href="./skills/games/balatro/zh-CN/INDEX.md"><img src="./skills/games/balatro/icon.svg" width="16" height="16" alt="" align="absmiddle"> Balatro</a> 38</kbd> <kbd><a href="./skills/games/civilization-6/zh-CN/INDEX.md"><img src="./skills/games/civilization-6/icon.svg" width="16" height="16" alt="" align="absmiddle"> Civilization VI</a> 44</kbd> <kbd><a href="./skills/games/league-of-legends/zh-CN/INDEX.md"><img src="./skills/games/league-of-legends/icon.svg" width="16" height="16" alt="" align="absmiddle"> LoL</a> 53</kbd> <kbd><a href="./skills/games/minecraft/zh-CN/INDEX.md"><img src="./skills/games/minecraft/icon.svg" width="16" height="16" alt="" align="absmiddle"> Minecraft</a> 63</kbd> <kbd><a href="./skills/games/slay-the-spire/zh-CN/INDEX.md"><img src="./skills/games/slay-the-spire/icon.svg" width="16" height="16" alt="" align="absmiddle"> Slay the Spire</a> 40</kbd> |

<!-- apps:end -->

## 下载

使用支持 [Agent Skills](https://agentskills.io/specification) 的工具时，可在 [skydive-skills.com](https://skydive-skills.com/) 打开应用页，切换到与软件界面一致的语言，点击「下载 Skills ZIP」。将压缩包里的各个文件夹解压到工具的技能目录，每个文件夹都包含 `SKILL.md` 及其引用的配图。

**[Photoshop](https://skydive-skills.com/apps/photoshop/)** &nbsp; [简体中文 ZIP](https://skydive-skills.com/downloads/agent-skills/photoshop-zh-CN.zip) · [English ZIP](https://skydive-skills.com/downloads/agent-skills/photoshop-en.zip)

<details>
<summary><strong>克隆到本地或按应用导出</strong></summary>

离线查阅时，克隆仓库后打开 [中文索引](./INDEX.zh-CN.md) 或 [英文索引](./INDEX.en.md)。也可以把索引文件的本地路径告诉 Skydive。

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

</details>

<details>
<summary><strong>智能体索引与 API</strong></summary>

| 用途 | 入口 |
| --- | --- |
| 查找应用及各语言索引 | [llms.txt](https://skydive-skills.com/llms.txt) · [apps.json](https://skydive-skills.com/api/apps.json) |
| 获取单个应用的指定语言指南列表 | [photoshop.zh-CN.json](https://skydive-skills.com/api/apps/photoshop.zh-CN.json) · [photoshop.zh-CN.jsonl](https://skydive-skills.com/api/apps/photoshop.zh-CN.jsonl) |
| 索引整个知识库 | [llms-full.txt](https://skydive-skills.com/llms-full.txt) · [catalog.json](https://skydive-skills.com/catalog.json) |

通过 `/api/apps/<app>.<lang>.json` 或 `.jsonl` 获取指南信息，通过 `/downloads/agent-skills/<app>-<lang>.zip` 下载文件。每条记录的 `rawUrl` 都指向对应的 Markdown 源文件。

</details>

## 参与贡献

发现菜单位置变了，或者快捷键失效了？欢迎[提交 Issue](https://github.com/xfey/skydive-skills/issues)，附上应用版本、界面语言和指南链接。新增 CUA skills 或修改配图前，可以先看[贡献指南](./CONTRIBUTING.md)。

Skydive Skills 由社区独立维护。代码和网站采用 **MIT**，原创指南和配图采用 **CC BY 4.0**，索引中的事实性元数据采用 **CC0 1.0**。详见[许可协议](./LICENSE)和[第三方声明](./THIRD_PARTY_NOTICES.md)。
