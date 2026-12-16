---
name: unreal-engine-render-passes
title: "MRQ线性EXR、OCIO与Cryptomatte通道"
description: "输出场景线性颜色和可分离对象ID供合成使用。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["影视", "EXR", "OCIO", "ACEScg", "Cryptomatte"]
sources:
  - title: "Epic Games · 虚幻引擎中的过场动画渲染通道"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/cinematic-render-passes-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 虚幻引擎中的过场动画渲染图像质量设置"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/cinematic-rendering-image-quality-settings-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 虚幻引擎过场动画渲染设置与格式"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/cinematic-render-settings-and-formats-in-unreal-engine?application_version=5.6"
---

# MRQ线性EXR、OCIO与Cryptomatte通道

**影片渲染队列 → 作业设置 → +设置 → EXR序列 [16bit]**

输出场景线性颜色和可分离对象ID供合成使用。

- 保留延迟渲染作为主画面。EXR存储半精度浮点颜色。无OCIO变换时选**颜色输出 → 禁用色调曲线**保留超出1的线性值。

- 交付ACEScg时启用OpenColorIO，在**颜色输出**指定OCIO配置资产。源匹配项目工作空间，目标选ACEScg。仅选EXR不会自动转换色域。

- 在插件中启用 **Movie Render Queue Additional Render Passes** 并重启。添加**对象ID（有限）**，按Actor或材质选择ID类型。

![OCIO / 色彩空间 · EXR / 图层 · 对象ID / 遮罩分组](./assets/controls.svg)

- 要使遮罩对齐，在延迟通道启用**禁用多重采样效果**，抗锯齿选无，时间采样1，空间采样至少8。数据通道避免颜色变换。

- 开启EXR **多层**保存Cryptomatte层。用支持Cryptomatte的合成工具读取。该流程的对象ID需要编辑器环境。
