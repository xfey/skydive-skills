---
name: obsidian-web-clipper
title: "Web Clipper 网页剪藏、模板字段与仓库选择"
description: "剪藏选区或文章，将网页元数据映射到笔记，下载外链图片供离线使用。"
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["Web Clipper", "Markdown", "下载当前文件内的所有附件"]
sources:
  - title: "Obsidian 帮助 · 剪藏网页"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/Obsidian%20%E7%BD%91%E9%A1%B5%E5%89%AA%E8%97%8F%E5%99%A8/%E5%89%AA%E8%97%8F%E7%BD%91%E9%A1%B5.md"
  - title: "Obsidian 帮助 · 模板"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/Obsidian%20%E7%BD%91%E9%A1%B5%E5%89%AA%E8%97%8F%E5%99%A8/%E6%A8%A1%E6%9D%BF.md"
  - title: "Obsidian 帮助 · 变量"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/Obsidian%20%E7%BD%91%E9%A1%B5%E5%89%AA%E8%97%8F%E5%99%A8/%E5%8F%98%E9%87%8F.md"
  - title: "Obsidian Web Clipper"
    url: "https://obsidian.md/clipper"
---

# Web Clipper 网页剪藏、模板字段与仓库选择

Obsidian Web Clipper 是独立的官方浏览器扩展。剪藏模板在浏览器中处理内容，再送入桌面仓库。

1. 从 Obsidian 的 Web Clipper 页面安装扩展。选中文字可剪藏片段，不选择则提取文章。支持快捷键的浏览器可按 `⇧⌘O`（`Ctrl+Shift+O`）打开扩展。

2. 打开扩展设置，选**新建模板**。用 `{{title}}` 设置笔记名，`{{url}}` 填入来源属性，`{{content}}` 获取文章、选区或高亮内容。

![网页数据与笔记字段的映射](./assets/web-clipper.svg)

3. 可新建笔记，或插入已有笔记开头或末尾。写入日记需启用`设置 > 核心插件 > 日记`。在底栏选择仓库和文件夹，点击**添加到 Obsidian**。

4. 图片默认保留网络地址。在已保存的笔记中按 `⌘P`（`Ctrl+P`）执行**下载当前文件内的所有附件**，下载本地副本。
