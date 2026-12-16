---
name: gimp-tool-presets
title: "工具预设的保存与调用"
description: "指定恢复工具配置时要一起载入的颜色、笔刷和动态。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["工具预设", "工具参数", "附带资源", "调用预设", "工作区"]
sources:
  - title: "GIMP 3.0 — Tool Presets Dialog"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tool-preset-dialog.html"
  - title: "GIMP 3.0 — Tool Preset Editor"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tool-preset-editor-dialog.html"
---

# 工具预设的保存与调用

工具预设可以切换工具并恢复选项。资源勾选框决定哪些设置一起切换。

`窗口 > 可停靠对话框 > 工具预设`

1. 先调好工具。用新建预设按钮记录当前设置，起一个容易区分的名字。
2. 打开预设编辑器。若笔触依赖特定资源，勾选存储的笔刷或动态。
3. 取消前景色与背景色的勾选，即可沿用当前色块。

![工具参数 · 附带资源 · 调用预设](./assets/diagram.svg)

4. 切到其他工具，再点预设恢复配置。此后在工具选项里的修改对当前工具生效。
5. 用保存工具选项为预设的命令更新可写条目。只读预设先再制再编辑。
