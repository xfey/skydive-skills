---
name: unreal-engine-virtual-textures
title: "流送虚拟纹理转换与采样器"
description: "按可见区域流送纹理图块，保持材质采样器类型一致。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["材质", "Virtual Texture Streaming", "Virtual Color", "Convert to Virtual Texture"]
sources:
  - title: "Epic Games · 在虚幻引擎中流送虚拟纹理"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/streaming-virtual-texturing-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 虚幻引擎中的纹理资产编辑器"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/texture-asset-editor-in-unreal-engine?application_version=5.6"
---

# 流送虚拟纹理转换与采样器

**项目设置 → 引擎 → 渲染 → 虚拟纹理**

按可见区域流送纹理图块，保持材质采样器类型一致。

- 启用**虚拟纹理支持**并重启。流送虚拟纹理通过GPU反馈请求Mip层级中的可见图块。

- 在内容浏览器选择纹理 → 右键 → **转换为虚拟纹理**。确认前查看尺寸阈值及受影响的材质。

- 单独勾选纹理的**虚拟纹理流送**可能留下不兼容采样。选中采样节点，按需改为 Virtual Color、Virtual Normal 等虚拟类型。

![Mip / 图块网格 · 可见区域 / 请求页 · 采样器 / 虚拟类型](./assets/controls.svg)

- 纹理参数从基础材质继承采样器类型。同一参数插槽无法在实例中混用普通和虚拟纹理。

- 用 `stat virtualtexturing` 与 `stat virtualtexturememory` 查看页更新和内存池。`r.VT.Borders 1` 显示图块边界，0隐藏。
