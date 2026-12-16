---
name: obsidian-uri-actions
title: "Obsidian URI 动作与路径编码"
description: "复制直达链接，按名称或 ID 指定仓库，为跳转、搜索和新建笔记编码参数。"
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["obsidian://", "复制 Obsidian URI", "URI"]
sources:
  - title: "Obsidian 帮助 · Obsidian URI"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E6%89%A9%E5%B1%95%20Obsidian/Obsidian%20URI.md"
  - title: "Obsidian 帮助 · 更多选项菜单"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E7%94%A8%E6%88%B7%E7%95%8C%E9%9D%A2/%E6%9B%B4%E5%A4%9A%E9%80%89%E9%A1%B9%E8%8F%9C%E5%8D%95.md"
  - title: "Obsidian 帮助 · 搜索"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E6%8F%92%E4%BB%B6/%E6%90%9C%E7%B4%A2.md"
---

# Obsidian URI 动作与路径编码

`obsidian://` 地址向桌面应用发送操作。`?` 前指定动作，参数之间用 `&` 分隔。

1. 按 `⌘P`（`Ctrl+P`）执行**复制 Obsidian URI**，或选`更多选项 > 复制路径 > Obsidian URL`。将生成的地址粘贴到支持自定义链接的应用。

2. 在 `obsidian://open?vault=V&file=A%2FB` 中将 `V` 换成仓库名或 ID。`file` 从仓库根目录起算，可省略 `.md`。绝对路径参数 `path` 优先于以上两项。

![URI 参数值的编码方式](./assets/uri-actions.svg)

3. 分别编码各个值，空格写 `%20`，斜杠写 `%2F`，井号写 `%23`。启用搜索核心插件后，`obsidian://search?vault=V&query=tag%3A%23a` 会执行 `tag:#a`。

4. `obsidian://new?vault=V&file=A&content=x&append=true` 将内容追加到 A。在`设置 > 核心插件`启用**日记**后，`obsidian://daily?vault=V` 可打开或创建今天的日记。
