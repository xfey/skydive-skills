---
name: obsidian-appearance-snippets
title: "主题、CSS 样式代码片段与单篇笔记样式"
description: "切换主题，重新加载本地样式表，用 cssclasses 限定规则生效的笔记。"
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["外观", "主题", "CSS 样式代码片段", "cssclasses"]
sources:
  - title: "Obsidian 帮助 · 主题"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E6%89%A9%E5%B1%95%20Obsidian/%E4%B8%BB%E9%A2%98.md"
  - title: "Obsidian 帮助 · CSS 代码片段"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E6%89%A9%E5%B1%95%20Obsidian/CSS%20%E4%BB%A3%E7%A0%81%E7%89%87%E6%AE%B5.md"
  - title: "Obsidian 帮助 · 属性"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E7%BC%96%E8%BE%91%E4%B8%8E%E6%A0%BC%E5%BC%8F%E5%8C%96/%E5%B1%9E%E6%80%A7.md"
---

# 主题、CSS 样式代码片段与单篇笔记样式

当前主题作用于整个仓库。启用的样式片段可以面向界面或特定笔记。

1. 在`设置 > 外观`调整**基础颜色**和**主题色**。进入`主题 > 管理`，选择主题并点**下载并使用**。

2. 在**CSS 样式代码片段**点**打开样式代码片段文件夹**。在默认 `.obsidian/snippets/` 目录保存纯文本 `.css` 文件，写入 `.compact { --p-spacing: 0.5rem; }`。

![笔记类名与 CSS 选择器的对应关系](./assets/appearance-snippets.svg)

3. 点**重新加载样式代码片段**，打开对应文件的开关。之后保存已启用的片段会自动生效。关闭该开关即可停用这些规则。

4. 在目标笔记按 `⌘;`（`Ctrl+;`），设置 `cssclasses` 列表，添加不带点号的 `compact`。`--p-spacing` 改变阅读视图的段间距。
