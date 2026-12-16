---
name: powertoys-paste-plain
title: "从剪贴板或选区粘贴纯文本"
description: "直接去掉富文本样式，或在高级粘贴中选择较早复制的内容。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["高级粘贴", "粘贴为纯文本", "剪贴板历史记录"]
sources:
  - title: "高级粘贴 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/advanced-paste"
---

# 从剪贴板或选区粘贴纯文本

直接去掉富文本样式，或在高级粘贴中选择较早复制的内容。

1. 进入 **PowerToys 设置 > 高级粘贴 > 操作 > 直接粘贴为纯文本**，默认快捷键为 **Win+Ctrl+Alt+V**。

2. 复制带格式文本，在目标输入框按该组合。字体、颜色和超链接格式会去除，显示样式由目标位置决定。

3. 按 **Win+Shift+V** 打开选择窗口。启用显示当前剪贴板内容预览，可在操作列表上方看到来源。

![来源 — 富文本 → 直接粘贴 — Win+Ctrl+Alt+V → 结果 — 纯文本](./assets/diagram.svg)

4. 打开**访问剪贴板历史记录**，选择先前项目并使用**粘贴为纯文本**。必要时按 **Win+V** 启用 Windows 剪贴板历史记录。

5. **对所有热键使用所选文本**会先尝试复制选区，未选中文本时使用剪贴板。要用已复制内容覆盖选区时，请关闭此项。
