---
name: premiere-pro-paste-attributes
title: "粘贴属性：效果选择与关键帧时间"
description: "将指定固定效果或标准效果复制给多个剪辑，控制关键帧间距。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["粘贴属性", "复制效果", "关键帧", "运动"]
sources:
  - title: "在 Premiere 中复制和粘贴剪辑效果"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/apply-video-effects/copy-and-paste-clip-effects.html"
  - title: "Premiere 键盘快捷键"
    url: "https://helpx.adobe.com/cn/premiere/desktop/get-started/keyboard-shortcuts/default-keyboard-shortcuts.html"
---

# 粘贴属性：效果选择与关键帧时间

粘贴属性会复制所勾选属性的当前设置，之后修改原剪辑不会联动。

1. 选时间轴源剪辑，按 **Cmd+C**（Windows **Ctrl+C**）复制。按住 **Shift** 单击多个目标剪辑。

2. 按 **Option+Cmd+V**（Windows **Ctrl+Alt+V**）执行**编辑 > 粘贴属性**。展开视频与音频项，只勾需要传递的效果。

3. 勾选的**运动**、**不透明度**、**音量**等固定效果会替换目标值。标准效果追加到原有效果后，重复粘贴会叠加实例。

![较短目标剪辑上的关键帧时间](./assets/controls.svg)

4. 启用**缩放属性时间**按目标时长伸缩关键帧时间，关闭则保留原时间间隔。

5. 按 **Shift+5** 打开**效果控件**，从面板菜单取消**固定到剪辑**，显示短剪辑出点以外的关键帧，再拖回可见区间。
