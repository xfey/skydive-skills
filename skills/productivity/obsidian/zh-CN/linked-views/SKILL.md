---
name: obsidian-linked-views
title: "关联标签页与同步阅读分屏"
description: "将编辑区与阅读区配对，或让局部关系图谱、大纲、反向链接跟随指定标签页。"
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["关联标签页…", "打开当前笔记的…", "局部关系图谱", "大纲"]
sources:
  - title: "Obsidian 帮助 · 标签页"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E7%94%A8%E6%88%B7%E7%95%8C%E9%9D%A2/%E6%A0%87%E7%AD%BE%E9%A1%B5.md"
  - title: "Obsidian 帮助 · 编辑与预览笔记"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E7%BC%96%E8%BE%91%E4%B8%8E%E6%A0%BC%E5%BC%8F%E5%8C%96/%E7%BC%96%E8%BE%91%E4%B8%8E%E9%A2%84%E8%A7%88%E7%AC%94%E8%AE%B0.md"
  - title: "Obsidian 帮助 · 更多选项菜单"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E7%94%A8%E6%88%B7%E7%95%8C%E9%9D%A2/%E6%9B%B4%E5%A4%9A%E9%80%89%E9%A1%B9%E8%8F%9C%E5%8D%95.md"
---

# 关联标签页与同步阅读分屏

分屏提供两个显示区域，关联则决定另一个视图跟随哪个标签页。

1. 右键单击笔记标签页，选**左右分屏**。在副本中按 `⌘E`（`Ctrl+E`），即可一侧编辑、一侧阅读。

2. 在标签页菜单选**关联标签页…**，再点另一个笔记标签页。滚动任一侧可同步浏览相应段落。图片渲染或折叠内容可能使两侧高度不同。

![两个视图跟随同一篇笔记](./assets/linked-views.svg)

3. 要搭配辅助面板，先在`设置 > 核心插件`启用对应插件。在笔记的**更多选项**菜单中展开**打开当前笔记的…**，选择局部关系图谱、大纲或反向链接。

4. 源标签页切换笔记时，关联视图随之更新。选择**取消标签页关联**可保留两页并解除联动。
