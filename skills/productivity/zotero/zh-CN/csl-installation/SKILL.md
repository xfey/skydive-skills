---
name: zotero-csl-installation
title: "安装 CSL 样式与选择 GB/T 7714 版本"
description: "按标准、年份和引注体例查找样式，并把已安装的样式应用到文档。"
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["样式管理器", "GB/T 7714", "CSL", "Zotero 样式库"]
sources:
  - title: "Zotero · Citation Styles"
    url: "https://www.zotero.org/support/styles"
  - title: "Zotero · Cite"
    url: "https://www.zotero.org/support/preferences/cite"
  - title: "Zotero Style Repository"
    url: "https://www.zotero.org/styles"
---

# 安装 CSL 样式与选择 GB/T 7714 版本

打开**设置 > 引用 > 样式管理器 > 获取更多样式…**搜索 Zotero 样式库。单击所需标题并确认安装。

1. 搜索 `7714`。先核对要求的版本，如 GB/T 7714-2015 或 GB/T 7714-2025。再核对标题括号中的体例与语言。

2. 顺序编码制可找 `China National Standard GB/T 7714-2015 (numeric, 中文)` 或所需年份的对应版本。著者—出版年制选 `author-date`，注释体选 `note`。

![顺序编码制 → (1) · 著者—出版年制 → （陈，2024） · 注释体 → 脚注或尾注](./assets/csl-installation.svg)

3. 本地 `.csl` 可用管理器的 **+** 或**从文件添加…**安装。从属期刊样式的排版规则可能来自其上级样式。

4. 在文字处理软件的**文档首选项**中切换到新样式。剪贴板输出需另外设置**导出 > 快速复制 > 条目格式**。
