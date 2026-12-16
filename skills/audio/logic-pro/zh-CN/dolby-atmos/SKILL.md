---
name: logic-pro-dolby-atmos
title: "杜比全景声底层、对象与 ADM 导出"
description: "设置环绕声底层与独立 3D 对象的路由，监听渲染并导出空间音频母带。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["杜比全景声", "空间音频", "3D 对象声像器", "ADM BWF"]
sources:
  - title: "Apple · Logic Pro · 创建杜比全景声空间音频项目"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp47c1ef2c/mac"
  - title: "Apple · Logic Pro · 环绕声底层和 3D 对象"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp401a83f1/mac"
  - title: "Apple · Logic Pro · 将空间音频项目导出为杜比全景声 ADM BWF 主文件"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp258ed132/mac"
---

# 杜比全景声底层、对象与 ADM 导出

底层轨道汇总到扬声器声道，对象则把独立音频与位置元数据交给渲染器。

1. 选 `文件 > 项目设置 > 音频 > 通用 > 空间音频 > 杜比全景声`。Logic 选用 7.1.2 底层，在主通道添加 Dolby Atmos 插件。

2. 底层轨道保持环绕声输出。对象轨道在通道条选 `输出 > 3D 对象声像器`。连按声像器编辑位置、高度与大小。

3. 在主通道打开 Dolby Atmos。选择扬声器布局或用于耳机的双耳监听。对象检视器独立于监听格式显示位置。

![底层与对象的信号流](./assets/diagram.svg)

4. Dolby Atmos 前面的插件只处理底层。后面的插件作用于监听和基于通道的并轨，不会写入 ADM 文件。

5. 选 `文件 > 导出 > 项目为空间音频`，选择“杜比全景声 ADM BWF”输出母带。双耳并轨得到两声道耳机渲染文件。
