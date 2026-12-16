---
name: logic-pro-chromaglow
title: "ChromaGlow 驱动、低频旁通与滤波顺序"
description: "选择饱和模型，控制哪些频率进入饱和级或保持原样旁通。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["ChromaGlow", "驱动", "低频旁通", "饱和"]
sources:
  - title: "Apple · Logic Pro · ChromaGlow 控制"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp0a30400b/mac"
---

# ChromaGlow 驱动、低频旁通与滤波顺序

ChromaGlow 根据模型、风格与输入电平产生谐波，适用于搭载 M1 或更新芯片的 Mac。

1. 插入 `音频效果 > 失真 > ChromaGlow`。Retro Tube 和 Modern Tube 模拟电子管，Magnetic 模拟磁带，Squeeze 模拟压缩器染色，Analog Preamp 模拟前置放大器。

2. `Style` 随模型变化。Magnetic 的 Colorful 启用变压器成分，Clean 将其关闭。Squeeze 提供 Soft Press 与 Hard Press。

3. 设定 `Level In`，提高 `Drive` 并观察饱和显示。降低 `Level Out`，在相近输出电平下比较。

![低频绕过饱和级](./assets/diagram.svg)

4. 启用 `Bypass Below` 并设置分界频率，低频部分原样通过。Low Cut 则会削减低频能量。

5. 将低切或高切设为 `Pre` 可改变进入饱和级的信号，设为 `Post` 则过滤生成的谐波。降低 `Mix` 可并行混合。
