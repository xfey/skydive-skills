---
name: raycast-script-output
title: "选择脚本输出模式与刷新间隔"
description: "用脚本头部设置将标准输出显示在命令列表、提示条、浮层或完整结果页。"
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: zh-CN
os: [macos]
tags: ["@raycast.mode", "fullOutput", "inline", "refreshTime", "系统与扩展"]
sources:
  - title: "Script Commands · Raycast Manual"
    url: "https://manual.raycast.com/script-commands"
  - title: "Output Modes · Raycast"
    url: "https://github.com/raycast/script-commands/blob/master/documentation/OUTPUTMODES.md"
  - title: "Script Commands · Raycast"
    url: "https://github.com/raycast/script-commands"
---

# 选择脚本输出模式与刷新间隔

用脚本头部设置将标准输出显示在命令列表、提示条、浮层或完整结果页。

1. 打开 **Settings → Script Commands** 已注册目录中的脚本。在 Bash 头部保留一行 `# @raycast.mode` 声明并保存。

2. `# @raycast.mode compact` 在提示条显示输出的最后一行。把简短摘要放在末行。

3. `# @raycast.mode fullOutput` 打开单独视图显示全部输出，适用于表格、多行报告或持续输出的日志。

![compact → 末行显示在提示条 · fullOutput → 单独显示完整输出 · inline + 1m → 每分钟刷新首行 · silent → 关闭后浮层显示末行](./assets/diagram.svg)

4. `# @raycast.mode silent` 会关闭 Raycast。若有末行输出，仍可能显示浮动提示。成功时不输出文字即可静默完成。

5. `# @raycast.mode inline` 把第一行显示在命令条目上。另起一行加 `# @raycast.refreshTime 1m`，省略间隔会退回 `compact`。

6. 最短间隔为 `10s`。只有前十条内联命令自动刷新。选中条目按 `↩` 可手动刷新。
