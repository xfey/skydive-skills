---
name: obsidian-quick-switcher
title: "快速切换的打开位置与新建方式"
description: "按名称或别名查找，在旁边打开匹配项，或按输入的完整名称新建笔记。"
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["快速切换", "别名", "新标签页"]
sources:
  - title: "Obsidian 帮助 · 快速切换"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E6%8F%92%E4%BB%B6/%E5%BF%AB%E9%80%9F%E5%88%87%E6%8D%A2.md"
  - title: "Obsidian 帮助 · 别名"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E9%93%BE%E6%8E%A5%E7%AC%94%E8%AE%B0%E4%B8%8E%E6%96%87%E4%BB%B6/%E5%88%AB%E5%90%8D.md"
  - title: "Obsidian 帮助 · 标签页"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E7%94%A8%E6%88%B7%E7%95%8C%E9%9D%A2/%E6%A0%87%E7%AD%BE%E9%A1%B5.md"
  - title: "Obsidian 桌面版界面译文"
    url: "https://github.com/obsidianmd/obsidian-translations/blob/master/translations/zh.txt"
---

# 快速切换的打开位置与新建方式

**快速切换**按顺序匹配文件名和别名中的字符，允许跳字，未输入关键词时列出最近打开的文件。

1. 启用`设置 > 核心插件 > 快速切换`。按 `⌘O`（`Ctrl+O`），输入名称或别名，用 ↑/↓ 选择。同名时看文件夹路径。

2. 回车在当前位置打开。`⌘Enter`（`Ctrl+Enter`）新开标签页，底栏显示**在新标签组中打开**时按 `⌥⌘Enter`（`Ctrl+Alt+Enter`）在右侧分屏打开。

![所选结果的打开位置](./assets/quick-switcher.svg)

3. 无匹配项时回车即按输入名称创建。存在相近结果时，按 `Shift+Enter` 按原样新建，避免打开高亮项。

4. 要指定位置可输入 `文件夹/名称`。默认路径见`设置 > 文件与链接 > 新建笔记的存放位置`。
