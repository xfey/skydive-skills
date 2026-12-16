---
name: cinema-4d-cineware-after-effects
title: "Cineware 标签、After Effects 提取与 AEC 文件"
description: "可链接场景编辑三维控制项，也可导出引用已渲染通道的合成。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["Cineware", "外部合成标签", "渲染标签", "Cinema 4D", "After Effects"]
sources:
  - title: "Cinema 4D 2026 · External Compositing Tag · Tag Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/COMPOSITING3DTAG-ID_TAGPROPERTIES.html"
  - title: "Cinema 4D 2026 · Scene · Cineware"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/DDOC-DOCUMENT_GROUP_CINEWARE.html"
  - title: "Cinema 4D 2026 · Render Setting · Save"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/DRENDERSETTINGS-RDATA_GROUP_SAVE.html"
  - title: "Cinema 4D 2026 · Compositing Tag · Add to Object Buffer"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TCOMPOSITING-COMPOSITINGTAG_GROUPOBJBUFFER.html"
  - title: "Cineware · The Cineware Effects Settings"
    url: "https://help.maxon.net/cw/en-us/Content/html/CINEWARE_ADOBE_AFTER_EFFECTS_EFFECT.html"
  - title: "Cineware · Working with composition files"
    url: "https://help.maxon.net/cw/en-us/Content/html/CINEWARE_ADOBE_AFTER_EFFECTS_COMPOSITION.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# Cineware 标签、After Effects 提取与 AEC 文件

可链接场景编辑三维控制项，也可导出引用已渲染通道的合成。

- 在**对象管理器 → 标签 → 渲染标签**给跟踪对象添加 **Cineware 标签**（旧称外部合成标签）。实体、尺寸和定位点控制 AE 纯色层。导出合成时关闭实体即可生成空对象。

- 链接流程先保存工程并包含资源，在 After Effects 导入 .c4d 并放进合成。在 Cineware 用提取 Cinema 4D 场景数据获取摄像机、灯光和标记对象。

![渲染标签 (实体与定位点) → Cinema 4D (.c4d · .aec) → After Effects (摄像机与图层)](./assets/controls.svg)

- 需要回写变换时，在 Cineware 列表选对象并用 **Create Null**。调整链接的空对象后用 **Save Scene** 写回。在 Cinema 4D 重新载入文档查看修改。

- 输出渲染合成时，在**保存 → 合成方案文件**选 After Effects，启用包括 3D 数据。渲染多通道序列后用 C4D 导入器载入 .aec。传统对象缓存通道的 ID 要与合成标签的缓存 ID 一致。
