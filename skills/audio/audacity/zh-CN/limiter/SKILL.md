---
name: audacity-limiter
title: "限幅器阈值与补偿目标"
description: "分别控制限幅介入点与输出上限，调整峰值平滑方式。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["限幅器", "补偿目标(dB)", "传统限制器"]
sources:
  - title: "Audacity Manual · Limiter"
    url: "https://manual.audacityteam.org/man/limiter.html"
  - title: "Audacity Manual · Legacy Limiter"
    url: "https://manual.audacityteam.org/man/legacy_limiter.html"
  - title: "Audacity Manual · Compressor"
    url: "https://manual.audacityteam.org/man/compressor.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# 限幅器阈值与补偿目标

3.6 起的限幅器将阈值映射到补偿目标。固定目标并降低阈值会抬升较弱的声音。

1. 打开 `效果器 > 音量与压缩 > 限幅器`。用 `补偿目标(dB)` 设最大采样电平，例如 −1 dB。

2. `阙值 (dB)` 为 −5、目标为 −1 时，拐点以下有 4 dB 增益。两者设成相同值可避免这部分提升。

3. `拐点宽度 (dB)` 为零时转折明显。加宽拐点可让阈值附近的增益逐渐减小。

![输入 阈值 −5 dB，硬拐点 目标 −1 dB，软拐点 逐渐衰减](./assets/diagram.svg)

4. 增加 `超前(毫秒)` 可在尖峰前开始降低增益。较长的 `释放(毫秒)` 会延缓恢复，也可能压低下一次瞬态。

5. 拐点与平滑时间全为零时效果接近削波。旧版软硬模式在 `效果器 > 传统 > 传统限制器`。编码交付时另测真峰值。
