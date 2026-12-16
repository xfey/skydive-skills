---
name: miro-stickies-capture
title: "纸质便签采集、轮廓修正与文字识别"
description: "在浏览器中拆分照片里的纸质便签，保留无法转成文字的手写内容。"
app: miro
app_name: "Miro"
app_version: "2026"
category: productivity
lang: zh-CN
os: [macos, windows]
tags: ["原始照片", "修正轮廓", "文字或图像"]
sources:
  - title: "Stickies capture"
    url: "https://help.miro.com/hc/en-us/articles/360017572074-Stickies-capture"
  - title: "Toolbars"
    url: "https://help.miro.com/hc/en-us/articles/360017730553-Toolbars"
---

# 纸质便签采集、轮廓修正与文字识别

在浏览器中拆分照片里的纸质便签，保留无法转成文字的手写内容。

1. 在网页版白板创建栏打开 `Stickies capture`。未固定时在 `Tools, Media and Integrations` 搜索。该功能需要启用 Miro AI。

2. 从电脑选择照片。拍照时将便签分开放在纯色背景上，用深色笔书写并均匀打光，便于识别边缘。

3. 点击漏识别的便签补轮廓，修正同时圈住两张便签的边界。每个轮廓对应一个采集区域。

![原始照片 · 修正轮廓 · 文字或图像](./assets/diagram.svg)

4. 点 `Add to board`。文字识别仅支持英文，未识别的笔迹会以图片呈现。中文手写内容可保留原图，另建便签录入。

5. 手机端采集另有 `Convert to text` 开关，关闭即可保留图片。回到网页端双击识别成功的便签校对文字，用 `Tag` 分类。
