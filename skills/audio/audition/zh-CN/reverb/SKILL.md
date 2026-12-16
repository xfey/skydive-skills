---
name: audition-reverb
title: "卷积混响与室内混响的总线返回"
description: "选择脉冲响应或合成衰减，独立控制混响返回与干声的比例。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["卷积混响", "室内混响", "总线"]
sources:
  - title: "如何在 Adobe Audition 中应用混响效果  | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/effects-reference/reverb-effects.html"
  - title: "多轨会话中的路由和 EQ 控件 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/mixing-multitrack-sessions/multitrack-routing-eq-controls.html"
---

# 卷积混响与室内混响的总线返回

共享混响总线可让多条音轨使用同一空间，各轨的发送量决定各自的混响深度。

1. 在总线的效果组插入`混响 > 卷积混响`。选择**脉冲**或载入录制的脉冲响应以重现反射。

2. 用**预延迟**将直达声起音与反射分开。**空间大小**改变空间尺度，**阻尼 LF/HF** 缩短对应频段的尾音。

![卷积混响 · 脉冲响应 · 室内混响 · 可调衰减 · 并行返回 · 干声 + 湿声总线](./assets/diagram.svg)

3. 要减轻实时运算量可选`混响 > 室内混响`。**衰减**设尾音长度，**扩散**设反射密度，**立体声宽度**控制返回声的展开程度。

4. 并行使用时将卷积的**混合**设为全湿，或将室内混响的**干**设为零、**湿**设为所需返回电平。源轨输出仍送到**混音**。

5. 用推子后发送接入总线，让混响输入随轨道淡化。降低总线推子即可减小整体返回量。
