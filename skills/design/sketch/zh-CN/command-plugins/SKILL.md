---
name: sketch-command-plugins
title: "命令栏与插件管理"
description: "搜索命令、自定义唤起键、更新插件并通过安全模式排查异常。"
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: zh-CN
os: [macos]
tags: ["命令栏", "插件", "安全模式", "快捷键"]
sources:
  - title: "The Command Bar"
    url: "https://www.sketch.com/docs/interface-and-settings/the-mac-app-interface/the-command-bar/"
  - title: "Managing plugins"
    url: "https://www.sketch.com/docs/interface-and-settings/plugins/"
  - title: "Disabling and uninstalling Plugins"
    url: "https://www.sketch.com/docs/interface-and-settings/mac-app-settings/plugins/"
  - title: "Mac app shortcuts"
    url: "https://www.sketch.com/docs/shortcuts/mac/"
---

# 命令栏与插件管理

在文档按 **⌘K** 打开 Command Bar。如需改用 ⌘/ 或其他快捷键，可在 **Sketch → Settings → General → Command Bar** 录入。

- 输入菜单命令或插件操作名，用方向键和 **Return** 执行。结果显示快捷键。**⌃⇧R** 可再次运行上次的插件。

- 插入组件按 **C** 或 **Y**。替换时（**⌥⌘R**），**⌘F** 按组或库筛选，**⌘P** 保留尺寸。退出选择器后 ⌘P 打开预览。

![命令搜索执行操作，插件设置管理可用性](./assets/command-plugins.svg)

- **Plugins → Manage Plugins… → Get Plugins** 打开插件目录。双击下载的插件安装。Mac App Store 版本不支持插件。

- 在 **Settings → Plugins** 取消勾选可停用插件。按 Control 点击可卸载或在 Finder 定位。**Update All** 安装可用更新。

- 若 Sketch 启动时卡住，按住 **⇧** 重新打开进入安全模式。正常重启会恢复加载插件。要持续停用可疑插件，需单独取消勾选。
