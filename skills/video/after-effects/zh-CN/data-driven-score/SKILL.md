---
name: after-effects-data-driven-score
title: "JSON 素材：sourceData 读取与属性联动"
description: "读取数值字段，将滑块归一化，让源文本和缩放共用同一数据。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["JSON", "数据驱动", "数字增长", "进度条"]
sources:
  - title: "使用数据驱动的动画"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/animate-in-after-effects/data-driven-animation/data-driven-animations.html"
  - title: "After Effects 中的表达式语言"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/work-with-expressions/expression-language-reference/expression-language-reference.html"
  - title: "星美男 AE 公开课 • 162–166 数字展示 MG 动画"
    url: "https://www.lookae.com/xmn-ae/"
---

# JSON 素材：sourceData 读取与属性联动

表达式把 0 到 100 的滑块读数转换为 0 到 1 的进度。换数据只改变终值，动画节奏保持不变。

1. 按 **Cmd+I**（Windows **Ctrl+I**）导入 UTF-8 JSON 文件。以下表达式读取 `data.json` 的数值字段 `{"amount":84}`。将文件放入合成作为图层，便于 **收集文件** 时打包。

2. 给名为 `CTRL` 的空对象添加 `效果 > 表达式控制 > 滑块控制`。把效果命名为 `Progress`，在需要的区间把滑块从 **0** 动画到 **100**。

![目标值 84、0%、50%、100%](./assets/diagram.svg)

3. 按住 **Option**（Windows **Alt**）单击 **源文本** 秒表，输入 `const t=thisComp.layer("CTRL").effect("Progress")(1)/100; Math.round(footage("data.json").sourceData.amount*t).toString()` 显示四舍五入的整数。

4. 要把数值限制在百分比范围，选二维图层按 **S**，输入 `const t=thisComp.layer("CTRL").effect("Progress")(1)/100; [clamp(footage("data.json").sourceData.amount,0,100)*t,100]`。第一项控制 X 缩放，Y 保持 **100%**。

5. 修改 JSON 后在项目面板对该素材执行 **重新载入素材**。进度为 **50%** 时，输入 **84** 得到文本 **42** 和 X 缩放 **42%**。若改文件名或字段名，需同步更新两段表达式。
