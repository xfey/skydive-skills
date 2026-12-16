---
name: obsidian-attachment-paths
title: "附件目录与本地文件嵌入"
description: "控制粘贴或拖入文件的存放位置，可选仓库根目录、共享目录或相对笔记的目录。"
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["附件默认存放路径", "附件文件夹路径", "子文件夹名称"]
sources:
  - title: "Obsidian 帮助 · 附件"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E7%BC%96%E8%BE%91%E4%B8%8E%E6%A0%BC%E5%BC%8F%E5%8C%96/%E9%99%84%E4%BB%B6.md"
  - title: "Obsidian 帮助 · 插入文件"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E9%93%BE%E6%8E%A5%E7%AC%94%E8%AE%B0%E4%B8%8E%E6%96%87%E4%BB%B6/%E6%8F%92%E5%85%A5%E6%96%87%E4%BB%B6.md"
  - title: "Obsidian 帮助 · 设置"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E7%94%A8%E6%88%B7%E7%95%8C%E9%9D%A2/%E8%AE%BE%E7%BD%AE.md"
---

# 附件目录与本地文件嵌入

附件策略决定新文件的落点，笔记通过嵌入语法引用实际文件。

1. 打开`设置 > 文件与链接 > 附件默认存放路径`。选**仓库的根目录**放在根目录，或选**指定的文件夹**并填写**附件文件夹路径**以集中保存。

2. 选**当前文件所在的文件夹**使附件紧邻笔记。需要独立目录时选**当前文件所在文件夹下指定的子文件夹**并设置**子文件夹名称**。Obsidian 会按需创建目录。

![向 A/Note.md 粘贴图片时的存放路径](./assets/attachment-paths.svg)

3. 粘贴图片或从系统拖文件到编辑器即可导入。已有仓库文件可输入 `![[` 选择，复用原件。

4. 更改位置不会搬移已有附件。按 `⌘P`（`Ctrl+P`）运行**下载当前文件内的所有附件**可将外链图片下载到仓库。
