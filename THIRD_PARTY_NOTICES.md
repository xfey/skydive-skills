# Third-Party Notices & Attribution

## Trademarks & Software Brand Names

`xfey/skydive-skills` is an independent, community-maintained GUI reference library and is **not** affiliated with, endorsed by, or sponsored by any of the software vendors listed in this repository.

Product names, menu commands, UI labels, keyboard shortcuts, and file formats referenced across `skills/` (including Adobe Photoshop, Adobe Lightroom Classic, Adobe Illustrator, Adobe Premiere Pro, Adobe After Effects, Apple Final Cut Pro, Apple Logic Pro, Apple Keynote, Microsoft Excel, Microsoft Word, Microsoft PowerPoint, Blackmagic DaVinci Resolve, Figma, Blender, CapCut / 剪映专业版, OBS Studio, QGIS, Obsidian, Audacity, and others) remain the trademarks or property of their respective owners and are used strictly for descriptive reference and interoperability.

Application icons stored under `skills/<category>/<app>/icon.svg` are custom minimalist vector emblems created solely for navigation inside the repository and static site.

The README banner and book icon adapt the Skydive symbol shown in the macOS Dock and ChatGPT sidebar in OpenAI’s [Meet Skydive](https://openai.com/index/meet-skydive/). They identify Skydive as a supported product. Skydive Skills is an independent community project.

---

## Official Documentation & Open-Source Localization Sources

Each `SKILL.md` document includes a `sources` frontmatter section linking directly to the authoritative official documentation and community references consulted while authoring that guide. All prose and visual diagrams in `skills/` are independently written and drawn unless explicitly attributed below.

Where open-source software localization files or openly licensed official manuals are consulted to verify authentic UI terminology, keyboard shortcuts, or mechanics, upstream credits and licenses are recorded here:

| Software / Resource | Upstream Source | Upstream License | How Used |
|---|---|---|---|
| Blender Manual & Localization | [Blender Manual](https://docs.blender.org/manual/) · [Blender `zh_HANS.po`](https://github.com/blender/blender) | Manual: CC BY-SA 4.0 (excluding logos/trademarks/code); Software/PO: GPL-2.0-or-later | Terminology & versioned UI verification (prose & SVGs independently authored) |
| OBS Studio Localization | [obsproject/obs-studio](https://github.com/obsproject/obs-studio) (`frontend/data/locale/*.ini`, `plugins/*/data/locale/*.ini`) | GPL-2.0-or-later | Authentic EN / `zh-CN` UI string verification (prose & SVGs independently authored) |
| QGIS Documentation & Localization | [qgis/QGIS](https://github.com/qgis/QGIS) (`i18n/qgis_zh-Hans.ts`) · [QGIS Documentation](https://github.com/qgis/QGIS-Documentation) | Software/TS: GPL-2.0-or-later; Docs: GFDL 1.3+ | Authentic EN / `zh-CN` UI string & shortcut verification |
| Audacity Manual | [Audacity Manual](https://manual.audacityteam.org/) | CC BY 3.0 | Reference verification & attribution where consulted |
| Microsoft Terminology | [Microsoft Language Resources](https://learn.microsoft.com/en-us/globalization/reference/microsoft-terminology) | Microsoft Terminology terms | Authentic EN / `zh-CN` Microsoft 365 UI terminology verification |
| Open-Source Shortcut References | [vladik-Didyk/oss-keyshortcut](https://github.com/vladik-Didyk/oss-keyshortcut) | MIT | Official vendor shortcut documentation link discovery & cross-checking |

If you believe any reference, attribution, or visual asset requires correction or removal, please open an issue on [xfey/skydive-skills](https://github.com/xfey/skydive-skills/issues).
