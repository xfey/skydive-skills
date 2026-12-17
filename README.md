<h1 align="center">
  <a href="https://skydive-skills.com/"><img src="./assets/readme/hero.png" width="100%" alt="Skydive Skills — 4,000+ CUA skills across 60+ apps"></a>
</h1>

<p align="center">
  <a href="https://skydive-skills.com/"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/logo/book-white.svg"><img src="./assets/logo/book.svg" width="26" height="26" align="absmiddle" alt=""></picture>&nbsp;<strong>skydive-skills.com</strong></a>
  <br>
  <a href="#app-directory">Apps</a>
  · <a href="#downloads">Downloads</a>
  · <a href="#contributing">Contribute</a>
  · <a href="./README.zh-CN.md">简体中文</a>
</p>

**Skydive Skills** is an open library of CUA skills for [OpenAI Skydive](https://openai.com/index/meet-skydive/) and other computer-use agents (CUAs). Each `SKILL.md` covers one task, with menu paths, shortcuts and settings for both English and Simplified Chinese interfaces.

## Try it with Skydive

Select a shape in Illustrator and send this prompt to Skydive. You can try it without installing a skill pack.

> Look up Illustrator’s Radial Repeat on skydive-skills.com. Arrange the selected shape in a circle with 12 evenly spaced instances. Keep them linked so I can edit all 12 at once.

The [Illustrator guide](https://skydive-skills.com/skills/design/illustrator/en/radial-repeat/) points to **Object → Repeat → Radial**. Set **Number of instances** to **12** for 30° spacing. Double-click any instance to edit the shared shape.

[![Illustrator Radial Repeat turns one shape into 12 linked instances at 30° intervals](./skills/design/illustrator/en/radial-repeat/assets/setup.svg)](https://skydive-skills.com/skills/design/illustrator/en/radial-repeat/)

### More examples

- **Photoshop** · [Separate skin texture from tone in 8-bit and 16-bit portraits](https://skydive-skills.com/skills/image/photoshop/en/frequency-separation/)
- **DaVinci Resolve** · [Grade Sony S-Log3 footage and deliver Rec.709 with two color space transforms](https://skydive-skills.com/skills/video/davinci-resolve/en/log-cst-node-tree/)
- **Excel** · [Compare each month with the same month last year in a PivotTable](https://skydive-skills.com/skills/office/excel/en/pivot-year-over-year/)

### Custom instructions

To use the library across tasks, open [Skydive settings in ChatGPT](https://help.openai.com/en/articles/20001745-using-skydive-on-your-mac). Select **Edit** next to **Custom instructions** and paste the following text.

```text
For unfamiliar desktop tasks, check https://skydive-skills.com/llms.txt.
Choose the app index that matches the interface language.
Read the relevant SKILL.md for menu paths, shortcuts and settings.
```

## App directory

Choose an app to browse its English guides or [search across apps](https://skydive-skills.com/). The number beside each app shows how many CUA skills it covers.

<!-- apps:start -->

| 11 categories · 66 apps · 4,186&nbsp;CUA&nbsp;skills |
| --- |
| **Image Editing**<br><kbd><a href="./skills/image/affinity-photo/en/INDEX.md"><img src="./skills/image/affinity-photo/icon.svg" width="16" height="16" alt="" align="absmiddle"> Affinity Photo</a> 62</kbd> <kbd><a href="./skills/image/capture-one/en/INDEX.md"><img src="./skills/image/capture-one/icon.svg" width="16" height="16" alt="" align="absmiddle"> Capture One</a> 57</kbd> <kbd><a href="./skills/image/gimp/en/INDEX.md"><img src="./skills/image/gimp/icon.svg" width="16" height="16" alt="" align="absmiddle"> GIMP</a> 99</kbd> <kbd><a href="./skills/image/lightroom-classic/en/INDEX.md"><img src="./skills/image/lightroom-classic/icon.svg" width="16" height="16" alt="" align="absmiddle"> Lightroom Classic</a> 66</kbd> <kbd><a href="./skills/image/photoshop/en/INDEX.md"><img src="./skills/image/photoshop/icon.svg" width="16" height="16" alt="" align="absmiddle"> Photoshop</a> 66</kbd> <kbd><a href="./skills/image/pixelmator-pro/en/INDEX.md"><img src="./skills/image/pixelmator-pro/icon.svg" width="16" height="16" alt="" align="absmiddle"> Pixelmator Pro</a> 55</kbd> |
| **Design & UI**<br><kbd><a href="./skills/design/affinity-designer/en/INDEX.md"><img src="./skills/design/affinity-designer/icon.svg" width="16" height="16" alt="" align="absmiddle"> Affinity Designer</a> 77</kbd> <kbd><a href="./skills/design/figma/en/INDEX.md"><img src="./skills/design/figma/icon.svg" width="16" height="16" alt="" align="absmiddle"> Figma</a> 58</kbd> <kbd><a href="./skills/design/illustrator/en/INDEX.md"><img src="./skills/design/illustrator/icon.svg" width="16" height="16" alt="" align="absmiddle"> Illustrator</a> 35</kbd> <kbd><a href="./skills/design/indesign/en/INDEX.md"><img src="./skills/design/indesign/icon.svg" width="16" height="16" alt="" align="absmiddle"> InDesign</a> 58</kbd> <kbd><a href="./skills/design/inkscape/en/INDEX.md"><img src="./skills/design/inkscape/icon.svg" width="16" height="16" alt="" align="absmiddle"> Inkscape</a> 108</kbd> <kbd><a href="./skills/design/sketch/en/INDEX.md"><img src="./skills/design/sketch/icon.svg" width="16" height="16" alt="" align="absmiddle"> Sketch</a> 44</kbd> |
| **Video & VFX**<br><kbd><a href="./skills/video/after-effects/en/INDEX.md"><img src="./skills/video/after-effects/icon.svg" width="16" height="16" alt="" align="absmiddle"> After Effects</a> 64</kbd> <kbd><a href="./skills/video/capcut/en/INDEX.md"><img src="./skills/video/capcut/icon.svg" width="16" height="16" alt="" align="absmiddle"> CapCut</a> 55</kbd> <kbd><a href="./skills/video/davinci-resolve/en/INDEX.md"><img src="./skills/video/davinci-resolve/icon.svg" width="16" height="16" alt="" align="absmiddle"> DaVinci Resolve</a> 64</kbd> <kbd><a href="./skills/video/final-cut-pro/en/INDEX.md"><img src="./skills/video/final-cut-pro/icon.svg" width="16" height="16" alt="" align="absmiddle"> Final Cut Pro</a> 90</kbd> <kbd><a href="./skills/video/obs-studio/en/INDEX.md"><img src="./skills/video/obs-studio/icon.svg" width="16" height="16" alt="" align="absmiddle"> OBS</a> 52</kbd> <kbd><a href="./skills/video/premiere-pro/en/INDEX.md"><img src="./skills/video/premiere-pro/icon.svg" width="16" height="16" alt="" align="absmiddle"> Premiere Pro</a> 79</kbd> |
| **3D & CAD**<br><kbd><a href="./skills/3d/autocad/en/INDEX.md"><img src="./skills/3d/autocad/icon.svg" width="16" height="16" alt="" align="absmiddle"> AutoCAD</a> 78</kbd> <kbd><a href="./skills/3d/bambu-studio/en/INDEX.md"><img src="./skills/3d/bambu-studio/icon.svg" width="16" height="16" alt="" align="absmiddle"> Bambu Studio</a> 68</kbd> <kbd><a href="./skills/3d/blender/en/INDEX.md"><img src="./skills/3d/blender/icon.svg" width="16" height="16" alt="" align="absmiddle"> Blender</a> 72</kbd> <kbd><a href="./skills/3d/cinema-4d/en/INDEX.md"><img src="./skills/3d/cinema-4d/icon.svg" width="16" height="16" alt="" align="absmiddle"> Cinema 4D</a> 82</kbd> <kbd><a href="./skills/3d/fusion/en/INDEX.md"><img src="./skills/3d/fusion/icon.svg" width="16" height="16" alt="" align="absmiddle"> Fusion</a> 62</kbd> <kbd><a href="./skills/3d/kicad/en/INDEX.md"><img src="./skills/3d/kicad/icon.svg" width="16" height="16" alt="" align="absmiddle"> KiCad</a> 83</kbd> <kbd><a href="./skills/3d/rhino/en/INDEX.md"><img src="./skills/3d/rhino/icon.svg" width="16" height="16" alt="" align="absmiddle"> Rhino</a> 54</kbd> <kbd><a href="./skills/3d/sketchup/en/INDEX.md"><img src="./skills/3d/sketchup/icon.svg" width="16" height="16" alt="" align="absmiddle"> SketchUp</a> 63</kbd> <kbd><a href="./skills/3d/unity/en/INDEX.md"><img src="./skills/3d/unity/icon.svg" width="16" height="16" alt="" align="absmiddle"> Unity</a> 76</kbd> <kbd><a href="./skills/3d/unreal-engine/en/INDEX.md"><img src="./skills/3d/unreal-engine/icon.svg" width="16" height="16" alt="" align="absmiddle"> Unreal Engine</a> 85</kbd> |
| **Audio & Music**<br><kbd><a href="./skills/audio/ableton-live/en/INDEX.md"><img src="./skills/audio/ableton-live/icon.svg" width="16" height="16" alt="" align="absmiddle"> Live</a> 53</kbd> <kbd><a href="./skills/audio/audacity/en/INDEX.md"><img src="./skills/audio/audacity/icon.svg" width="16" height="16" alt="" align="absmiddle"> Audacity</a> 51</kbd> <kbd><a href="./skills/audio/audition/en/INDEX.md"><img src="./skills/audio/audition/icon.svg" width="16" height="16" alt="" align="absmiddle"> Audition</a> 51</kbd> <kbd><a href="./skills/audio/fl-studio/en/INDEX.md"><img src="./skills/audio/fl-studio/icon.svg" width="16" height="16" alt="" align="absmiddle"> FL Studio</a> 63</kbd> <kbd><a href="./skills/audio/logic-pro/en/INDEX.md"><img src="./skills/audio/logic-pro/icon.svg" width="16" height="16" alt="" align="absmiddle"> Logic Pro</a> 63</kbd> <kbd><a href="./skills/audio/reaper/en/INDEX.md"><img src="./skills/audio/reaper/icon.svg" width="16" height="16" alt="" align="absmiddle"> REAPER</a> 62</kbd> |
| **Office & Docs**<br><kbd><a href="./skills/office/acrobat/en/INDEX.md"><img src="./skills/office/acrobat/icon.svg" width="16" height="16" alt="" align="absmiddle"> Acrobat</a> 66</kbd> <kbd><a href="./skills/office/excel/en/INDEX.md"><img src="./skills/office/excel/icon.svg" width="16" height="16" alt="" align="absmiddle"> Excel</a> 62</kbd> <kbd><a href="./skills/office/keynote/en/INDEX.md"><img src="./skills/office/keynote/icon.svg" width="16" height="16" alt="" align="absmiddle"> Keynote</a> 52</kbd> <kbd><a href="./skills/office/libreoffice/en/INDEX.md"><img src="./skills/office/libreoffice/icon.svg" width="16" height="16" alt="" align="absmiddle"> LibreOffice</a> 109</kbd> <kbd><a href="./skills/office/numbers/en/INDEX.md"><img src="./skills/office/numbers/icon.svg" width="16" height="16" alt="" align="absmiddle"> Numbers</a> 70</kbd> <kbd><a href="./skills/office/pages/en/INDEX.md"><img src="./skills/office/pages/icon.svg" width="16" height="16" alt="" align="absmiddle"> Pages</a> 64</kbd> <kbd><a href="./skills/office/powerpoint/en/INDEX.md"><img src="./skills/office/powerpoint/icon.svg" width="16" height="16" alt="" align="absmiddle"> PowerPoint</a> 46</kbd> <kbd><a href="./skills/office/word/en/INDEX.md"><img src="./skills/office/word/icon.svg" width="16" height="16" alt="" align="absmiddle"> Word</a> 54</kbd> <kbd><a href="./skills/office/wps-office/en/INDEX.md"><img src="./skills/office/wps-office/icon.svg" width="16" height="16" alt="" align="absmiddle"> WPS</a> 129</kbd> |
| **Productivity & Notes**<br><kbd><a href="./skills/productivity/miro/en/INDEX.md"><img src="./skills/productivity/miro/icon.svg" width="16" height="16" alt="" align="absmiddle"> Miro</a> 57</kbd> <kbd><a href="./skills/productivity/notion/en/INDEX.md"><img src="./skills/productivity/notion/icon.svg" width="16" height="16" alt="" align="absmiddle"> Notion</a> 54</kbd> <kbd><a href="./skills/productivity/obsidian/en/INDEX.md"><img src="./skills/productivity/obsidian/icon.svg" width="16" height="16" alt="" align="absmiddle"> Obsidian</a> 54</kbd> <kbd><a href="./skills/productivity/zotero/en/INDEX.md"><img src="./skills/productivity/zotero/icon.svg" width="16" height="16" alt="" align="absmiddle"> Zotero</a> 50</kbd> |
| **Data & Analytics**<br><kbd><a href="./skills/data/power-bi/en/INDEX.md"><img src="./skills/data/power-bi/icon.svg" width="16" height="16" alt="" align="absmiddle"> Power BI</a> 50</kbd> <kbd><a href="./skills/data/qgis/en/INDEX.md"><img src="./skills/data/qgis/icon.svg" width="16" height="16" alt="" align="absmiddle"> QGIS</a> 68</kbd> <kbd><a href="./skills/data/tableau/en/INDEX.md"><img src="./skills/data/tableau/icon.svg" width="16" height="16" alt="" align="absmiddle"> Tableau</a> 74</kbd> <kbd><a href="./skills/data/tradingview/en/INDEX.md"><img src="./skills/data/tradingview/icon.svg" width="16" height="16" alt="" align="absmiddle"> TradingView</a> 63</kbd> |
| **OS & Utilities**<br><kbd><a href="./skills/system/macos-finder/en/INDEX.md"><img src="./skills/system/macos-finder/icon.svg" width="16" height="16" alt="" align="absmiddle"> Finder</a> 38</kbd> <kbd><a href="./skills/system/macos-preview/en/INDEX.md"><img src="./skills/system/macos-preview/icon.svg" width="16" height="16" alt="" align="absmiddle"> Preview</a> 37</kbd> <kbd><a href="./skills/system/macos-shortcuts/en/INDEX.md"><img src="./skills/system/macos-shortcuts/icon.svg" width="16" height="16" alt="" align="absmiddle"> Shortcuts</a> 60</kbd> <kbd><a href="./skills/system/powertoys/en/INDEX.md"><img src="./skills/system/powertoys/icon.svg" width="16" height="16" alt="" align="absmiddle"> PowerToys</a> 79</kbd> <kbd><a href="./skills/system/raycast/en/INDEX.md"><img src="./skills/system/raycast/icon.svg" width="16" height="16" alt="" align="absmiddle"> Raycast</a> 42</kbd> |
| **Web & Cloud**<br><kbd><a href="./skills/web/cloudflare/en/INDEX.md"><img src="./skills/web/cloudflare/icon.svg" width="16" height="16" alt="" align="absmiddle"> Cloudflare</a> 78</kbd> <kbd><a href="./skills/web/ga4/en/INDEX.md"><img src="./skills/web/ga4/icon.svg" width="16" height="16" alt="" align="absmiddle"> GA4</a> 57</kbd> <kbd><a href="./skills/web/github-web/en/INDEX.md"><img src="./skills/web/github-web/icon.svg" width="16" height="16" alt="" align="absmiddle"> GitHub</a> 65</kbd> <kbd><a href="./skills/web/google-workspace/en/INDEX.md"><img src="./skills/web/google-workspace/icon.svg" width="16" height="16" alt="" align="absmiddle"> Google Workspace</a> 64</kbd> <kbd><a href="./skills/web/youtube-studio/en/INDEX.md"><img src="./skills/web/youtube-studio/icon.svg" width="16" height="16" alt="" align="absmiddle"> YT Studio</a> 51</kbd> |
| **Games**<br><kbd><a href="./skills/games/balatro/en/INDEX.md"><img src="./skills/games/balatro/icon.svg" width="16" height="16" alt="" align="absmiddle"> Balatro</a> 38</kbd> <kbd><a href="./skills/games/civilization-6/en/INDEX.md"><img src="./skills/games/civilization-6/icon.svg" width="16" height="16" alt="" align="absmiddle"> Civilization VI</a> 44</kbd> <kbd><a href="./skills/games/league-of-legends/en/INDEX.md"><img src="./skills/games/league-of-legends/icon.svg" width="16" height="16" alt="" align="absmiddle"> LoL</a> 53</kbd> <kbd><a href="./skills/games/minecraft/en/INDEX.md"><img src="./skills/games/minecraft/icon.svg" width="16" height="16" alt="" align="absmiddle"> Minecraft</a> 63</kbd> <kbd><a href="./skills/games/slay-the-spire/en/INDEX.md"><img src="./skills/games/slay-the-spire/icon.svg" width="16" height="16" alt="" align="absmiddle"> Slay the Spire</a> 40</kbd> |

<!-- apps:end -->

## Downloads

For [Agent Skills](https://agentskills.io/specification) tools, open an app on [skydive-skills.com](https://skydive-skills.com/), switch to the language of your app and select **Download Skills ZIP**. Extract the folders into your tool’s skills directory. Each folder contains a `SKILL.md` and any illustrations it references.

**[Photoshop](https://skydive-skills.com/apps/photoshop/)** &nbsp; [English ZIP](https://skydive-skills.com/downloads/agent-skills/photoshop-en.zip) · [简体中文 ZIP](https://skydive-skills.com/downloads/agent-skills/photoshop-zh-CN.zip)

<details>
<summary><strong>Clone the library or export selected apps</strong></summary>

For offline reading, clone the repository and start with [INDEX.en.md](./INDEX.en.md) or [INDEX.zh-CN.md](./INDEX.zh-CN.md). You can also give Skydive the local path to either index.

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

</details>

<details>
<summary><strong>Indexes and API for agents</strong></summary>

| Use case | Endpoint |
| --- | --- |
| Find an app and its language indexes | [llms.txt](https://skydive-skills.com/llms.txt) · [apps.json](https://skydive-skills.com/api/apps.json) |
| List guides for one app and language | [photoshop.en.json](https://skydive-skills.com/api/apps/photoshop.en.json) · [photoshop.en.jsonl](https://skydive-skills.com/api/apps/photoshop.en.jsonl) |
| Index the full library | [llms-full.txt](https://skydive-skills.com/llms-full.txt) · [catalog.json](https://skydive-skills.com/catalog.json) |

Use `/api/apps/<app>.<lang>.json` or `.jsonl` for guide metadata and `/downloads/agent-skills/<app>-<lang>.zip` for the files. Each guide’s `rawUrl` points to its Markdown source.

</details>

## Contributing

Found a menu that moved or a shortcut that changed? [Open an issue](https://github.com/xfey/skydive-skills/issues) with the app version, interface language and guide link. To add a CUA skill or update a diagram, see the [contribution guide](./CONTRIBUTING.md).

Skydive Skills is an independent community project. The code and site use **MIT**, original guides and diagrams use **CC BY 4.0**, and factual index metadata uses **CC0 1.0**. See the [license](./LICENSE) and [third-party notices](./THIRD_PARTY_NOTICES.md).
