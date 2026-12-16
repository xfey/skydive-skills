---
name: capture-one-eip-packaging
title: "打包与解包增强图像包 EIP"
description: "EIP 把可编辑 RAW、调整与相关配置文件封装起来，便于在不同 Capture One 环境间传递。"
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["增强图像包", "打包为 EIP", "会话", "EIP", "Enhanced Image Package", "Pack as EIP", "Session"]
sources:
  - title: "Enhanced Image Package (EIP) overview"
    url: "https://support.captureone.com/hc/en-us/articles/360002478617-Enhanced-Image-Package-EIP-overview"
  - title: "Pack and Unpack EIP files"
    url: "https://support.captureone.com/hc/en-us/articles/360002478817-Pack-and-Unpack-EIP-files"
  - title: "Importing and exporting EIPs"
    url: "https://support.captureone.com/hc/en-us/articles/360002482478-Importing-and-exporting-EIPs"
---

# 打包与解包增强图像包 EIP

EIP 把可编辑 RAW、调整与相关配置文件封装起来，便于在不同 Capture One 环境间传递。

1. 在**会话**中选受支持的相机 RAW。JPEG、TIFF 和普通 DNG 无法打包。16.5.6 起支持 iPhone DNG。

2. 选**图像 > 打包为 EIP**。软件将设置文件移入包内，带上相关 ICC 与 LCC 数据，保留 RAW 感光数据。

![组成 (RAW · 设置 · ICC) · 打包为 EIP (单个封装文件) · 解包 (原片和设置)](./assets/controls.svg)

3. 导入时在**调整**中勾选**包括现有调整**以读取编辑。目录可读取 EIP，原位打包和解包需在会话内进行。

4. 选中包，执行**图像 > 解包 EIP**恢复独立文件。若接收方需要渲染好的 JPEG 或 TIFF，使用导出配方。
