---
name: logic-pro-loudness-targeting
title: "响度指示器与真峰值限制"
description: "测量完整节目的综合 LUFS，在真峰值限制下估算可用增益。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["响度指示器", "LUFS", "真峰值", "限制器"]
sources:
  - title: "Apple · Logic Pro · 响度指示器"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgce12d9d256/mac"
  - title: "Apple · Logic Pro · 限制器控制"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcef1becd08/mac"
  - title: "Apple · Logic Pro · 电平指示"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcef24f3e79/mac"
---

# 响度指示器与真峰值限制

综合响度描述整个测量区间。峰值上限限制瞬间峰值，无法单独决定综合响度。

1. 在立体声输出的音频效果中，先插入 `动态 > 限制器`，再插入 `指示 > 响度指示器`。将输出推子设为 0 dB，避免表后增益变化。

2. 在限制器的 `Precision` 模式打开真峰值检测，按交付上限设输出电平。再加真峰值模式的电平指示器测量限制后的峰值。

3. 拖动响度指示器的目标线。点按“还原”，用“开始/暂停”启动测量，完整播放一次。M 看 400 毫秒，S 看 3 秒，I 看全程。

![交付限制示例](./assets/diagram.svg)

4. 若目标为 −14 LUFS-I、实测 −17，先估算限制前增益为 +3 dB。若真峰值为 −2 dBTP，上限为 −1 dBTP，则只有 1 dB 直接增益余量。

5. 调整增益后重置并重新测量。限制与响度门控会改变最终 LUFS。两项目标均以交付规格为准。
