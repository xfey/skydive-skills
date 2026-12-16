---
name: audacity-reverb
title: "混响尾音与纯湿声返回轨"
description: "调节空间衰减，保留干声起音，用独立轨道混入混响。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["混响", "仅湿", "预延迟 (ms)"]
sources:
  - title: "Audacity Manual · Reverb"
    url: "https://manual.audacityteam.org/man/reverb.html"
  - title: "Audacity Manual · Edit Menu"
    url: "https://manual.audacityteam.org/man/edit_menu.html"
  - title: "Audacity Manual · Commands and Keyboard Shortcut Reference"
    url: "https://manual.audacityteam.org/man/keyboard_shortcut_reference.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# 混响尾音与纯湿声返回轨

渲染混响止于选区末端。要听到尾音，选区应包含源声结束后的静音。

1. 选中源声与后续静音，打开 `效果器 > 延迟与混响 > 混响`。必要时先用 `生成 > 使静音` 在末尾补静音。

2. `房间大小(%)` 改变空间感。`预延迟 (ms)` 让反射声晚于原始起音，最长 200 ms。

3. 增大 `混响感(%)` 延长尾音。提高 `消声(%)` 缩短高频衰减，让反射声更暗。

![干声起音 直达声，预延迟 反射声推迟，仅湿 尾音延入静音](./assets/diagram.svg)

4. 平衡 `干增益(分贝)` 和 `湿增益(分贝)`。两路单独都低于满刻度，叠加时仍可能削波。

5. 要独立控制，用 **⌘D**（**Ctrl+D**）复制素材，只给副本应用 `仅湿`，再通过副本音量与原干声混合。
