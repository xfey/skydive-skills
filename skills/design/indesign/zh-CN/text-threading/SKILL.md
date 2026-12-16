---
name: indesign-text-threading
title: "框架串接、溢流文本与文章编辑器"
description: "追踪文本流向，在已有串接中插入框架并编辑未显示的溢流内容。"
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["文本串接", "入端口", "出端口", "溢流文本", "文章编辑器"]
sources:
  - title: "串接文本框架"
    url: "https://helpx.adobe.com/cn/indesign/desktop/add-and-manage-text/add-and-import-text/thread-text-frames.html"
  - title: "打开和使用故事编辑器"
    url: "https://helpx.adobe.com/cn/indesign/desktop/add-and-manage-text/add-and-manage-text-frames/open-and-use-story-editor.html"
  - title: "查看或显示隐藏字符"
    url: "https://helpx.adobe.com/cn/indesign/desktop/language-and-proofing/glyphs-characters-and-expressions/view-or-show-hidden-characters.html"
---

# 框架串接、溢流文本与文章编辑器

一条串接承载一篇连续的文章。空端口表示起止位置，箭头表示连接，红色加号表示溢流。

1. **追踪**　用选择工具（`V`），开启 `视图 > 附加项 > 显示文本串接`。横排框架从左上入端口流向右下出端口。

2. **扩展**　单击出端口载入文本，再单击空框架或拖出新框架。从已连接的出端口开始，可在下一框架之前插入新框架。

![端口串接 · 出端口接入下一框架的入端口 · 溢流 · 红色加号 · 尚有未排入的文字](./assets/text-threading.svg)

3. **断开**　双击已连接的端口可断开该处。下游框架清空，原文字变成上游溢流。直接删除中间框架时，文字会经过剩余框架重新流动。

4. **查看**　在文章中按 `⌘Y`（`Ctrl+Y`）执行 `编辑 > 在文章编辑器中编辑`。溢流边界后的文字仍可编辑。按 `⌘⌥I`（`Ctrl+Alt+I`）显示隐藏字符。切回版面后扩大框架或接排到新框架，才能输出这些文字。
