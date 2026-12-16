---
name: audacity-vocal-isolation
title: "可选人声消除与中央声像隔离"
description: "使用另行下载的 Nyquist 效果，在指定频带内分离立体声共有成分。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["人声消除和隔离", "Nyquist 插件安装程序", "立体声"]
sources:
  - title: "Audacity Manual · Vocal Reduction and Isolation"
    url: "https://manual.audacityteam.org/man/vocal_reduction_and_isolation.html"
  - title: "Audacity Manual · Nyquist Plugin Installer"
    url: "https://manual.audacityteam.org/man/nyquist_plug_in_installer.html"
  - title: "Audacity Manual · Plugin Manager - Add / Remove Effects, Generators and Analyzers"
    url: "https://manual.audacityteam.org/man/manage_effects_generators_and_analyzers.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# 可选人声消除与中央声像隔离

Audacity 从 3.5 起不再附带 `人声消除和隔离`。插件按声道位置和频率区分信号，其他居中乐器也可能受影响。

1. 通过手册链接下载 Nyquist 的 .ny 文件。用 `工具 > Nyquist 插件安装程序` 安装，重启后在 `效果器 > 插件管理器` 检查状态。

2. 选立体声片段，按默认效果分组选 `效果器 > 特殊 > 人声消除和隔离`。外装插件的内部参数可能以英文显示。

3. 先运行插件的声道相关性分析。完全相同的两路相减会抵消。偏在一侧或带宽广混响的人声缺少可消除的共同中央成分。

![立体声输入 左 · 中 · 右，消除中央 侧面成分，隔离中央 双单声道](./assets/diagram.svg)

4. 选择立体声人声消除以保留两侧素材，或隔离中央成分得到双单声道。收窄上下截止频率以保护低音与镲声。

5. 逐步增加分离强度，先试听短段中居中乐器的损失和两侧混响的残留，再处理全段。
