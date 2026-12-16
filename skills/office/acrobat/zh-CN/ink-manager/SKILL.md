---
name: acrobat-ink-manager
title: "油墨管理器中的别名与印刷色分色"
description: "合并重复专色版或模拟转印刷色，分清输出映射和已保存的颜色修改。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["油墨管理器", "油墨别名", "专色", "分色"]
sources:
  - title: "预览输出 (Acrobat Pro)"
    url: "https://helpx.adobe.com/cn/acrobat/using/previewing-output-acrobat-pro.html"
  - title: "在 Acrobat Pro 中打印分色"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/print-documents/color-print-quality/print-color-separations.html"
---

# 油墨管理器中的别名与印刷色分色

合并重复专色版或模拟转印刷色，分清输出映射和已保存的颜色修改。

1. 打开`所有工具 > 使用印刷生产 > 输出预览 > 油墨管理器`。检查四色印刷油墨之后的专色列表。外观相似而名称不同的油墨可能各出一版。

2. 要合并两个名称，选多余油墨，把**油墨别名**指向要保留的油墨。在**输出预览**切换该分色版，检查两组对象是否随同一印版显隐。

![专色 A → 印版 A · 专色 A2 → 别名 → A · 专色 B → 印刷色 → CMYK](./assets/ink-manager.svg)

3. 点专色的油墨类型图标可单独转印刷色，纯四色作业可用**所有专色转换为印刷色**。光油、白墨、刀线另有工序时保留独立印版。

4. 预览映射仅在对话框打开时有效。分色打印按 `⌘P`（Windows `Ctrl+P`），选**高级 > 输出 > 油墨管理器**。取消印版勾选会抑制输出，设别名则把内容转给另一版。
