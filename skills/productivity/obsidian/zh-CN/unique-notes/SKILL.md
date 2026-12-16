---
name: obsidian-unique-notes
title: "时间戳笔记与卡片盒前缀"
description: "选择时间戳精度，了解同名处理方式，为卡片笔记指定专用模板。"
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["时间戳笔记生成器", "时间戳格式", "创建时间戳笔记", "Zettelkasten"]
sources:
  - title: "Obsidian 帮助 · 时间戳笔记生成器"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E6%8F%92%E4%BB%B6/%E6%97%B6%E9%97%B4%E6%88%B3%E7%AC%94%E8%AE%B0%E7%94%9F%E6%88%90%E5%99%A8.md"
  - title: "Obsidian 帮助 · 模板"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E6%8F%92%E4%BB%B6/%E6%A8%A1%E6%9D%BF.md"
---

# 时间戳笔记与卡片盒前缀

**时间戳笔记生成器**每次调用都分配新的时间戳文件名，同一分钟内重复调用也会另建笔记。

1. 启用`设置 > 核心插件 > 时间戳笔记生成器`。进入插件设置，将**新建笔记的存放位置**指向目标文件夹。

2. **时间戳格式**用 `YYYYMMDDHHmm` 从年记录到分，加 `ss` 可精确到秒。字段等宽时按名称排序即可保持时间顺序。

![时间戳精度与同名处理](./assets/unique-notes.svg)

3. 按 `⌘P`（`Ctrl+P`）执行**创建时间戳笔记**。文件名已存在时插件会寻找下一个可用时间戳，因此编号可能与实际创建时间略有不同。

4. **模板文件位置**可指向一篇 Markdown 模板笔记，留空则创建空白笔记。补充描述性后缀时可保留生成的前缀。
