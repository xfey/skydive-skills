---
name: obsidian-web-viewer
title: "网页浏览器标签页、阅读与本地保存"
description: "在桌面分屏中打开外部链接，简化网页显示，并将页面内容保存到仓库。"
app: obsidian
app_name: "Obsidian"
app_version: "1.8+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["网页浏览器", "打开外部链接", "阅读视图", "保存到仓库"]
sources:
  - title: "Obsidian 帮助 · 网页查看器"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E6%8F%92%E4%BB%B6/%E7%BD%91%E9%A1%B5%E6%9F%A5%E7%9C%8B%E5%99%A8.md"
  - title: "Obsidian 帮助 · 标签页"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E7%94%A8%E6%88%B7%E7%95%8C%E9%9D%A2/%E6%A0%87%E7%AD%BE%E9%A1%B5.md"
  - title: "Obsidian 帮助 · 白板"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E6%8F%92%E4%BB%B6/%E7%99%BD%E6%9D%BF.md"
---

# 网页浏览器标签页、阅读与本地保存

桌面版核心插件**网页浏览器**可在普通标签页中打开网站，也支持白板中的网页卡片。

1. 启用`设置 > 核心插件 > 网页浏览器`。在`设置 > 网页浏览器`用**打开外部链接**设置默认行为。单个链接可右键选择**在网页浏览器中打开**或**在默认浏览器打开**。

2. 按 `⌘P`（`Ctrl+P`）执行**打开网页浏览器**。执行**聚焦地址栏**输入网址或搜索。将标签页拖到窗口边缘即可与笔记并排。

![网页、简化正文与本地副本](./assets/web-viewer.svg)

3. 点击眼镜图标进入**阅读视图**，提取正文并隐藏网站导航。再点一次回到原页面。

4. 在`设置 > 网页浏览器`设置**页面保存文件夹**。在网页标签页的 ⋯ 菜单选择**保存到仓库**，生成本地 Markdown 副本。网页后续修改不会更新已保存文件。
