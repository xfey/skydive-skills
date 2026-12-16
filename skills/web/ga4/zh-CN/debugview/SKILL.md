---
name: ga4-debugview
title: "调试视图时间轴与参数检查"
description: "锁定一台调试设备，检查事件、关键事件与当前用户属性。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["诊断与管理", "DebugView（调试视图）", "debug_mode"]
sources:
  - title: "监控 DebugView 中的事件"
    url: "https://support.google.com/analytics/answer/7201382?hl=zh-Hans"
---

# 调试视图时间轴与参数检查

**管理 → 数据显示 → DebugView（调试视图）**

1. 在浏览器启动 Tag Assistant 或跟踪代码管理器的**预览**。也可在测试代码或单个事件上发送 `debug_mode=true`。应用需启用 SDK 调试模式。

2. 选择**调试设备**。中间的秒级数据流覆盖 60 秒。点击左侧分钟数据流的圆点，可回看最近 30 分钟中的任一分钟。

3. 蓝色表示事件，绿色表示关键事件，橙色提示用户属性变化。点事件展开参数，核对名称、值和时间戳。

![蓝色 → 事件 → page_view · 绿色 → 关键事件 → purchase · 橙色 → 用户属性 → member_tier](./assets/debugview.svg)

4. **当前用户属性**显示设备最新状态。单次事件附带的参数可能与持续保留的属性不同。缺失事件时检查用户同意情况及隐私控制。

5. 结束预览或移除 `debug_mode` 字段。仅设为 `false` 无法停用调试。长期测试可在管理中查看开发者流量过滤器。
