---
name: after-effects-particle-spark-burst
title: "CC Particle World：粒子发射、运动与寿命"
description: "分别控制粒子出生率、寿命、发射体范围与初速度。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["CC Particle World", "粒子世界", "出生率", "发射器"]
sources:
  - title: "在 After Effects 中使用模拟效果"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/apply-effects-and-animation-presets/list-of-effects/simulation-effects.html"
  - title: "After Effects 效果列表"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/apply-effects-and-animation-presets/effects-and-animation-presets/effect-list.html"
  - title: "我要自学网 • AE2020 影视特效进阶教程，CC 粒子世界案例"
    url: "https://www.51zxw.net/List.aspx?cid=989"
---

# CC Particle World：粒子发射、运动与寿命

CC Particle World 随 After Effects 提供，许多中文版安装环境也显示英文参数名。

1. 按 **Cmd+Y**（Windows **Ctrl+Y**）新建合成大小的纯色层，添加 `效果 > 模拟 > CC Particle World`。图层时长需覆盖最后一批粒子的生命周期。

2. 在 **Producer** 中用 **Position X/Y/Z** 移动发射器，**Radius X/Y/Z** 控制各轴的发射范围。半径接近 **0** 时近似点源，单独增大一个轴的半径可形成线源。

![出生率、第 0 帧、第 1–3 帧、第 4 帧起](./assets/diagram.svg)

3. 将 **Birth Rate** 从 **0** 调到正值再回到 **0**，限定发射区间。**Longevity (sec)** 控制单个粒子的存活秒数。停发后已有粒子仍会继续运动。

4. 在 **Physics** 用 **Animation** 选择运动模型。**Explosive** 模式下，**Velocity** 控制向外初速度，**Gravity** 改变垂直加速度，**Resistance** 让粒子减速。

5. 在 **Particle** 中选择 **Particle Type**。使用从出生到消亡的颜色映射时，**Birth Color** 和 **Death Color** 定义两端颜色。相加混合时若叠加区域高光溢出，可降低 **Birth Rate**。
