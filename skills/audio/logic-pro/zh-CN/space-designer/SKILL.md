---
name: logic-pro-space-designer
title: "Space Designer 脉冲响应与混响返回时序"
description: "载入空间采样，区分预延迟与脉冲响应偏移，在湿声返回上塑造尾音。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["Space Designer", "脉冲响应", "预延迟", "辅助通道"]
sources:
  - title: "Apple · Logic Pro · 使用脉冲响应"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcef2af4d05/mac"
  - title: "Apple · Logic Pro · 使用全局控制"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcee0be400c/mac"
  - title: "Apple · Logic Pro · 使用输出控制"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcece95b995/mac"
---

# Space Designer 脉冲响应与混响返回时序

卷积通过脉冲响应（IR）将空间的反射模式施加到输入声音上。

1. 将轨道发送到空闲总线。在辅助通道插入 `音频效果 > 混响 > Space Designer`。将 `Dry` 设为 −∞，用 Wet 设置效果电平。

2. 选 `Sampled IR`，用 `IR Sample > Load IR & Init` 载入文件并初始化包络。`Synthesized IR` 则在内部生成响应。

3. 增加 `Predelay` 会推迟整段湿声。增大 `IR Offset` 会跳过响应开头，移除部分早期反射。

![延后与跳过反射的区别](./assets/diagram.svg)

4. 缩短 `Length` 可缩短响应。在 `Volume Env` 中降低末端电平或提前衰减，削弱后期能量。

5. 用输出均衡器单独过滤混响，保留源声。各发送量决定各自的混响贡献，辅助推子控制整个返回。
