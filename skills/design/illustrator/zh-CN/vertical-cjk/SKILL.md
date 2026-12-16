---
name: illustrator-vertical-cjk
title: "用纵中横和割注排好竖排标签"
description: "将两位数日期横排在竖行内，再插入随正文流动的双行小注。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [纵中横, 割注, 竖排文字, 东亚排版]
sources:
  - title: "设置东亚文字选项"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/design-with-text/fonts-and-scripts/set-up-east-asian-type-options.html"
  - title: "在垂直文本中设置东亚字符格式"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/design-with-text/edit-format-text/format-east-asian-characters-in-vertical-text.html"
---

# 用纵中横和割注排好竖排标签

竖排“第12期”时，把两个数字放在同一个汉字宽度内，从左向右读。

1. 在 `Illustrator > 偏好设置 > 文字`（Windows `编辑 > 偏好设置 > 文字`）开启**显示东亚选项**。选用含竖排字形的东亚 OpenType 字体。
2. 长按**文字工具（T）**选择**直排文字工具**，输入“第12期”。只选中 **12**，在 `窗口 > 文字 > 字符` 面板菜单选**纵中横**。

![把两位数字排进竖行，数字侧转，纵中横让数字并排正立](./assets/setup.svg)

3. 打开**纵横排设置**，用**左/右**与**上/下**把数字块调到前后汉字的中轴线上。
4. 若正文中还有“春季限定”四字小注，选中这四字，在**字符**面板菜单点**割注**，再打开**割注设置**。
5. 先设**行数 2、缩放 45%**，调**行距**使两列小字合起来不超过正文列宽。正文改动时小注会跟随重排。

![让小注留在正文列内，与正文同号的小注，割注两行，缩放 45%](./assets/result.svg)
