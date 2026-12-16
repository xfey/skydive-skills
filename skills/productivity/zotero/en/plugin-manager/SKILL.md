---
name: zotero-plugin-manager
title: "Install XPI plugins and isolate compatibility problems"
description: "Distinguish native tools from optional extensions, install a compatible release and disable it independently."
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Plugins", "XPI", "Better BibTeX"]
sources:
  - title: "Zotero · Plugins for Zotero"
    url: "https://www.zotero.org/support/plugins"
  - title: "Zotero · Word Processor Plugins"
    url: "https://www.zotero.org/support/word_processor_integration"
  - title: "Zotero 8 · en-US · zotero.ftl"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/en-US/zotero/zotero.ftl"
---

# Install XPI plugins and isolate compatibility problems

Choose **Tools > Plugins** in desktop Zotero. Download a trusted plugin release built for your Zotero major version. Choose its `.xpi` installation package.

1. Drag the downloaded XPI onto the plugin manager window. Review the plugin name, confirm installation and restart Zotero if prompted. Extensions can access local files and library data.

2. If a feature disappears after an upgrade, switch off the suspected plugin, reopen Zotero and repeat the same action. Re-enable compatible extensions individually to isolate conflicts.

![.csl → Style Manager · .xpi → Tools / Plugins · Browser extension → Connector](./assets/plugin-manager.svg)

3. BibTeX and BibLaTeX export are built in. Better BibTeX adds its own exporters, key-generation rules and automatic export features. Its preferences only appear with the plugin installed.

4. Install `.csl` files under **Settings > Cite > Style Manager**. The Connector belongs in the browser. Word and LibreOffice integrations are bundled and can be reinstalled under **Cite > Word Processors**.
