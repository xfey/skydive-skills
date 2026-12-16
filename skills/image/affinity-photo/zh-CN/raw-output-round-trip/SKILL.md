---
name: affinity-photo-raw-output-round-trip
title: "链接与嵌入 RAW 的往返显影"
description: "首次显影时确定输出方式，之后在已有 Photo 调整下重新处理原始数据。"
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["RAW", "显影角色", "Serif Labs", "RAW 图层（链接式）", "RAW 图层（嵌入式）", "像素"]
sources:
  - title: "Affinity Photo 2 · 打开原始图像"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/GetStarted/openRaw.html"
  - title: "Affinity Photo 2 · 开发原始图像"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Raw/raw.html"
---

# 链接与嵌入 RAW 的往返显影

首次显影时确定输出方式，之后在已有 Photo 调整下重新处理原始数据。

1. 要保留 RAW 编辑能力，在 **设置 > 助手 > 开发助手 > RAW 引擎** 选择 **Serif Labs**。用 **文件 > 打开** 载入 RAW。此时确定 **输出**，再次显影时该选项已锁定。

2. **RAW 图层（链接式）** 引用原位置的外部文件。**RAW 图层（嵌入式）** 把副本存入文档，文件更大，但可随文档携带原始数据。

![链接与嵌入 RAW 的往返显影 · RAW 图层（链接式） · RAW 图层（嵌入式） · 像素](./assets/controls.svg)

3. **像素** 生成已渲染的像素图层，之后进入显影角色只能处理渲染值。用 **开发助手设置 > RAW 输出格式** 选择 16 位 RGB 或 32 位 HDR 精度。

4. 在上下文工具栏选择 **开发**。在 **图层** 面板双击 RAW 缩略图返回。切换 **显示所有图层** 可在叠加 Photo 调整和单独查看原始图像之间切换，再次显影即可更新。
