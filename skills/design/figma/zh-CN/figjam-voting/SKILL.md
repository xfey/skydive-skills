---
name: figma-figjam-voting
title: "FigJam 表格导入、便签转换与投票设置"
description: "将单元格转换为分组便签，控制每人票数、投票可见性与结果查看。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [FigJam, CSV 导入, 便签, 投票, 亲和图]
sources:
  - title: "Import spreadsheet data, images, and designs to FigJam"
    url: "https://help.figma.com/hc/en-us/articles/4407533721239-Import-spreadsheet-data-images-and-designs-to-FigJam"
  - title: "Tables in FigJam"
    url: "https://help.figma.com/hc/en-us/articles/12583849250199-Tables-in-FigJam"
  - title: "Organize your FigJam board with sections"
    url: "https://help.figma.com/hc/en-us/articles/4939765379351-Organize-your-FigJam-board-with-sections"
  - title: "Run voting sessions in FigJam"
    url: "https://help.figma.com/hc/en-us/articles/9359912208663-Run-voting-sessions-in-FigJam"
---

# FigJam 表格导入、便签转换与投票设置

付费团队可发起投票，参与者需要编辑权限。投票期间选择隐藏，结束后可以看到每个人的投票。

- 拖入 CSV 生成表格。转换时每个单元格对应一张便签。超过 **500 个单元格** 时分批导入，以免数据截断。

- 选表格，按 FigJam 快捷操作 **Cmd+/**（Windows **Ctrl+/**），搜 **Convert to stickies**，按 **Enter**。

- 按 **Shift+S** 框住便签组建立命名分区。白板可建立多个投票题目，同一时间只运行一场。

![单元格转换为可独立投票的便签](./assets/figjam-voting.svg)

- 打开 **Timer, voting, and music**，输入题目，用 **+ / −** 设每人票数，点 **Start**。参与者通过印章投票。

- 计时归零不会结束投票。点 **End for everyone** 并确认，之后可在 **Results** 查看历史结果。
