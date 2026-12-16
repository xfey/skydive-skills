---
name: zotero-collection-membership
title: "分类归属与子分类显示"
description: "把同一条目归入多个分类，移动归属并高亮显示所在分类。"
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["新建子分类", "显示子分类中的条目", "文库和分类"]
sources:
  - title: "Zotero · Collections and Tags"
    url: "https://www.zotero.org/support/collections_and_tags"
  - title: "Zotero · How can I see what collections my item is in?"
    url: "https://www.zotero.org/support/kb/collections_containing_an_item"
  - title: "Zotero 8 · zh-CN · standalone.dtd"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/zh-CN/zotero/standalone.dtd"
---

# 分类归属与子分类显示

右击**我的文库**选**新建分类…**，再右击分类选**新建子分类…**。分类记录条目归属，不决定文件在磁盘上的位置。

1. 从 A 拖到 B 会同时保留两处归属。拖动时按住 `⌘`（`Shift`）可从 A 移到 B。同一条目的修改会反映到各分类中。

2. **查看 > 显示子分类中的条目**将下级内容汇总到上层视图，条目仍只归入原来的子分类。

![从 A 拖入 B → A 和 B · ⌘ / Shift 拖放 → 仅 B · 文库总数 → 1 条](./assets/collection-membership.svg)

3. 选中一行后按住 `⌥`（7/8 的 Windows、Linux 均为 `Ctrl`，旧版 Linux 用 `Alt`）可高亮所在分类。条目窗格的**文库和分类**也会列出归属。

4. **从分类中移除条目…**仅取消一处归属。**移动到回收站**会从文库各分类中移走条目。单独删除分类会保留其中的条目。
