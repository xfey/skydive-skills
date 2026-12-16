---
name: indesign-paragraph-styles
title: "段落样式的继承、下一样式与优先选项"
description: "建立有继承关系的样式，将一组连续样式套用到已有段落。"
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["段落样式", "基于", "下一样式", "清除优先选项"]
sources:
  - title: "创建和编辑文本样式"
    url: "https://helpx.adobe.com/cn/indesign/desktop/format-and-style-text/text-styles/create-and-edit-text-styles.html"
  - title: "覆盖文本样式"
    url: "https://helpx.adobe.com/cn/indesign/desktop/format-and-style-text/text-styles/override-text-styles.html"
  - title: "将连续文本样式应用于多个段落"
    url: "https://helpx.adobe.com/cn/indesign/desktop/format-and-style-text/text-styles/apply-sequential-text-styles.html"
  - title: "键盘快捷键"
    url: "https://helpx.adobe.com/cn/indesign/using/default-keyboard-shortcuts.html"
---

# 段落样式的继承、下一样式与优先选项

**基于**指定格式的来源。**下一样式**决定段落回车后使用哪种样式。

1. **基准**　打开 `窗口 > 样式 > 段落样式`。在**新建段落样式 > 常规**指定基准，只修改差异属性。若派生样式未另设字号，基准字号的改动就会传递下来。

2. **顺序**　将 A 的下一样式设为 B，B 设为 C，C 设为同一样式。A 后按 Return（Enter）进入 B。强制换行仍在 A 段内。

![基于 · B 和 C 继承 A · 下一样式 · A → B → C → C](./assets/paragraph-styles.svg)

3. **依次应用**　选中多段，右键单击面板中的 A，选择应用“A”然后应用下一样式。第一段用 A，第二段用 B，其余段落用 C。

4. **清除优先选项**　加号表示局部差异，可开启样式优先选项高亮工具定位。按住 `⌥`（`Alt`）单击段落样式可清除优先选项并保留字符样式，加按 Shift 同时清除字符样式。**重新定义样式**会影响所有使用该样式的段落。
