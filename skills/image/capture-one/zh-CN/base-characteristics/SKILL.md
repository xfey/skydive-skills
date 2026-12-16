---
name: capture-one-base-characteristics
title: "相机 ICC 配置文件与基础胶片曲线"
description: "基本特性先确定相机色彩解释和色调响应，再进行创意调整。"
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["基本特性", "胶片标准", "线性响应", "Base Characteristics", "ProStandard", "Film Standard", "Linear Response"]
sources:
  - title: "Selecting an alternative ICC profile"
    url: "https://support.captureone.com/hc/en-us/articles/360002593678-Selecting-an-alternative-ICC-profile"
  - title: "Selecting an alternative tone curve"
    url: "https://support.captureone.com/hc/en-us/articles/360002593758-Selecting-an-alternative-tone-curve"
  - title: "ProStandard camera profiles"
    url: "https://support.captureone.com/hc/en-us/articles/360015331377-ProStandard-camera-profiles"
---

# 相机 ICC 配置文件与基础胶片曲线

**基本特性**先确定相机色彩解释和色调响应，再进行创意调整。

1. 选 RAW 变体，打开**基本特性 > ICC 配置文件**。机型支持时比较 Generic 与 ProStandard，后者有助于在亮度变化时保持色相稳定。

2. **曲线 > 自动**随配置文件选择响应。**胶片标准**黑位深、中间调明亮。比较配置文件时可手动指定同一曲线。

![胶片标准 (黑位深) · 胶片额外阴影 (暗部反差较低) · 线性响应 (整体反差低)](./assets/controls.svg)

3. **胶片额外阴影（Film Extra Shadow）**降低暗部对比度。**胶片高对比度**压深暗部并提亮高光。

4. 选**线性响应**获得较平的起点，再用**曲线**塑造对比度。交付色彩空间的 ICC 配置文件在导出配方中设置。
