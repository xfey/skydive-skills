---
name: obsidian-file-recovery
title: "本地快照间隔、差异比较与恢复"
description: "查找 Markdown 或白板的早期内容，比较快照并恢复片段或整个文件。"
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["文件恢复", "快照生成间隔", "快照", "显示差异"]
sources:
  - title: "Obsidian 帮助 · 文件恢复"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E6%8F%92%E4%BB%B6/%E6%96%87%E4%BB%B6%E6%81%A2%E5%A4%8D.md"
  - title: "Obsidian 帮助 · 版本历史"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/Obsidian%20Sync/%E7%89%88%E6%9C%AC%E5%8E%86%E5%8F%B2.md"
---

# 本地快照间隔、差异比较与恢复

**文件恢复**在本机保存有改动的 `.md` 和 `.canvas` 文件快照。同步服务的版本历史单独管理。

1. 启用`设置 > 核心插件 > 文件恢复`。**快照生成间隔**是最短间隔，单位为分钟。**快照保存时长**以天计。默认分别为 5 分钟和 7 天。

2. 打开`设置 > 文件恢复 > 快照 > 查看`。输入文件名，选中匹配项后回车。点击时间戳查看内容。

![比较历史版本并选择恢复范围](./assets/file-recovery.svg)

3. 开启**显示差异**比较版本。只需部分内容时选**复制到剪贴板**，再粘贴所需段落。**恢复此版本**会将所选版本写回文件。

4. 快照保存在仓库外并按绝对路径索引，需在原设备查找。绕过仓库管理器移动仓库可能导致早期记录无法显示。
