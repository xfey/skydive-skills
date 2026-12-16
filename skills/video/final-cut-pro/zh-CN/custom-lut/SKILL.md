---
name: final-cut-pro-custom-lut
title: "自定义 LUT 的输入、输出与效果顺序"
description: "在片段效果列表的指定位置插入 LUT。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["自定义 LUT", "混合", "效果顺序"]
sources:
  - title: "Apple · 应用 LUT"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver24f966423/mac"
  - title: "Apple · 更改片段效果顺序"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver761c7810/mac"
  - title: "Apple · 在片段之间拷贝效果"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver3029fc422/mac"
---

# 自定义 LUT 的输入、输出与效果顺序

自定义 LUT 处理上方效果的结果。更改顺序会改变查找表收到的数值。

1. 按 **⌘5** 打开效果浏览器，搜索“自定义 LUT”并拖到时间线片段。按 **⌘4** 打开视频检查器。

2. 选取“LUT > 选取自定义 LUT”，选择 .cube 等受支持的文件。导入文件夹会生成子菜单。

![从上到下处理，平衡校正、自定义 LUT、输出微调、结果](./assets/diagram.svg)

3. 依照查找表规格设置“输入”和“输出”。若用于 Log 转换，先查看信息检查器中的摄像机 LUT 是否已转换源素材。

4. 将效果拖到平衡校正下方、最终微调上方。风格 LUT 可降低“混合”，必要的技术转换应保持全量。

5. 用“LUT > 在访达中显示”定位查找表。迁移资源库时应把 LUT 文件单独带到另一台 Mac。
