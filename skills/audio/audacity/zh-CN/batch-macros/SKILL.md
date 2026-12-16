---
name: audacity-batch-macros
title: "宏管理器与文件批处理"
description: "建立有顺序的效果链，保存参数，逐目录处理并导出源文件。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["宏管理器", "应用宏到文件", "宏输出"]
sources:
  - title: "Audacity Manual · Macros"
    url: "https://manual.audacityteam.org/man/macros.html"
  - title: "Audacity Manual · Tools Menu: Apply Macro"
    url: "https://manual.audacityteam.org/man/tools_menu_apply_macro.html"
  - title: "Audacity Manual · Directories Preferences"
    url: "https://manual.audacityteam.org/man/directories_preferences.html"
  - title: "Audacity Manual · Tools Menu"
    url: "https://manual.audacityteam.org/man/tools_menu.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# 宏管理器与文件批处理

项目模式处理当前选区。文件模式逐一打开所选源文件，需要导出步骤才能留下处理结果。

1. 打开 `工具 > 宏管理器`，点 `新建` 命名。在步骤列表选插入位置，点 `插入`。

2. 按信号顺序插入处理器，如先 `过滤曲线 EQ` 后 `压缩器`。分别编辑各步参数，将输出步骤移到全部处理之后。

3. 处理文件时在结束标记前加入 `导出为 WAV` 或 `导出为 MP3` 并保存宏。`工具 > 应用宏` 下的同名项用于当前项目。

![文件 每批一个目录，宏管理器 均衡 → 压缩，导出为 WAV macro-output/](./assets/diagram.svg)

4. 在 `首选项 > 目录 > 宏输出`（**⌘,** 或 **Ctrl+P**）指定父目录。Audacity 在其中创建 `macro-output` 子目录。

5. 从空项目选宏，点 `应用宏至` 下的 `文件`。每次选同一目录中的一批文件。不同目录有同名源文件时分批更换输出父目录。
