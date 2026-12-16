---
name: powerpoint-animation-triggers
title: "对象触发器与独立单击序列"
description: "把效果绑定到指定的单击区域，一次单击启动多个动画。"
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: zh-CN
os: [macos, windows]
tags: [触发器, 单击, 动画窗格, 选择窗格]
sources:
  - title: "触发动画效果 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/powerpoint/trigger-an-animation-effect"
  - title: "对一个对象应用多个动画效果 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/powerpoint/apply-multiple-animation-effects-to-one-object"
  - title: "触发器和超链接应用PPT教程 - 优品PPT"
    url: "https://www.ypppt.com/article/2017/4355.html"
---

# 对象触发器与独立单击序列

在**选择窗格**中分别命名单击对象和动画对象。先选动画对象并添加进入或强调效果。

1. 在`动画 > 动画窗格`选中效果。用`动画 > 触发器 > 单击`指定可点击的形状名。Mac 需使用支持**触发器**的 Microsoft 365 版本。

2. 效果会移到触发器标题下。主序列中普通的**单击时**则响应任意位置的下一步操作。

![触发器、进入、强调](./assets/animation-triggers.svg)

3. 把另一效果分配给同一触发器。第二项选**与上一动画同时**可并行播放，选**上一动画之后**会自动接续。

4. 在放映模式单击目标。上层形状可能截获单击。透明热区可用透明度 100% 的纯色填充并去除轮廓，让内部仍可单击。
