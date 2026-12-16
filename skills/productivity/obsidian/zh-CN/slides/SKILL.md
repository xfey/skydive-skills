---
name: obsidian-slides
title: "幻灯片分隔符与演示控制"
description: "用 Markdown 分隔页面并控制放映，区分 YAML 边界与幻灯片分隔线。"
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["幻灯片", "开始演示", "Markdown"]
sources:
  - title: "Obsidian 帮助 · 幻灯片"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E6%8F%92%E4%BB%B6/%E5%B9%BB%E7%81%AF%E7%89%87.md"
  - title: "Obsidian 帮助 · 基本格式语法"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E7%BC%96%E8%BE%91%E4%B8%8E%E6%A0%BC%E5%BC%8F%E5%8C%96/%E5%9F%BA%E6%9C%AC%E6%A0%BC%E5%BC%8F%E8%AF%AD%E6%B3%95.md"
  - title: "Obsidian 帮助 · 属性"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E7%BC%96%E8%BE%91%E4%B8%8E%E6%A0%BC%E5%BC%8F%E5%8C%96/%E5%B1%9E%E6%80%A7.md"
---

# 幻灯片分隔符与演示控制

**幻灯片**按正文顺序放映笔记，水平分隔线标记换页位置。

1. 启用`设置 > 核心插件 > 幻灯片`。在编辑视图中用独占一行的 `---` 分隔相邻页面，前后各留一空行。

2. 首张幻灯片从开头的 YAML 属性块之后开始。标题只改变文字层级，需要换页时另插分隔线。

![用 Markdown 分隔线划分两张幻灯片](./assets/slides.svg)

3. 右键单击笔记标签页选**开始演示**，或按 `⌘P`（`Ctrl+P`）执行该命令。Markdown 格式和嵌入内容仍保存在源笔记中。

4. 按 `←`、`→` 或点击右下角箭头翻页。空格前进一页。按 `Esc` 或点右上角 × 返回笔记。
