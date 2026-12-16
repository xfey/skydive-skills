---
name: indesign-cjk-composition
title: "避头尾、文字组版与直排纵中横"
description: "限制标点出现在行首行尾的位置，调整中日韩文字的间距和直排数字方向。"
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["避头尾", "文字组版", "直排文字", "纵中横"]
sources:
  - title: "使用避头尾设置"
    url: "https://helpx.adobe.com/cn/indesign/desktop/language-and-proofing/chinese-japanese-and-korean/use-kinsoku-settings.html"
  - title: "自定义文字组版间距集"
    url: "https://helpx.adobe.com/cn/indesign/desktop/language-and-proofing/chinese-japanese-and-korean/customize-mojikumi-spacing-sets.html"
  - title: "在垂直文本中应用纵中横"
    url: "https://helpx.adobe.com/cn/indesign/desktop/language-and-proofing/chinese-japanese-and-korean/apply-tate-chu-yoko-in-vertical-text.html"
  - title: "设置 CJK 文字格式"
    url: "https://helpx.adobe.com/cn/indesign/desktop/language-and-proofing/chinese-japanese-and-korean/format-cjk-text.html"
---

# 避头尾、文字组版与直排纵中横

在提供东亚排版控件的版本中，避头尾限制断行位置，文字组版控制字符类别之间的间距。

1. **断行**　在 `文字 > 段落` 选择与语言匹配的**避头尾集**。在 `文字 > 避头尾设置` 派生新集合，将右括号等加入行首禁用字符，将左括号等加入行尾禁用字符。

2. **调整**　在段落面板菜单选择**避头尾换行类型**。**先推入**优先让禁排字符留在当前行，**先推出**优先将文字移至下一行。

![避头尾 · 右括号跟随前面的文字 · 纵中横 · 两位数字在一个竖排字格内横排](./assets/cjk-composition.svg)

3. **文字组版**　在 `文字 > 文字组版设置` 基于已有集合新建，按字符组合分别指定最小、期望和最大间距，如标点与汉字之间的空隙。在段落面板选用新集合。

4. **直排文字**　用直排文字工具绘制框架。选中短数字串，在字符面板菜单启用**纵中横**，用 X 和 Y 偏移量将横排数字置于竖行中央。
