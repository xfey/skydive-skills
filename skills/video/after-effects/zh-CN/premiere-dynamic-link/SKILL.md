---
name: after-effects-premiere-dynamic-link
title: "Premiere 动态链接：合成替换、返修与渲染替换"
description: "把 Premiere 剪辑链接到合成，在实时更新与渲染文件回放之间切换。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["动态链接", "Premiere", "编辑原片", "渲染并替换"]
sources:
  - title: "结合使用 Dynamic Link 与 After Effects"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/work-with-other-applications/work-with-dynamic-link/dynamic-link-effects.html"
---

# Premiere 动态链接：合成替换、返修与渲染替换

使用主版本匹配的 After Effects 和 Premiere，保持链接工程路径稳定。

1. 在 Premiere 时间轴选择一个或多个相邻剪辑。按住 **Control** 单击所选剪辑（Windows **右击**），选 **使用 After Effects 合成替换**。

2. 在 After Effects 把 AEP 存到剪辑工程旁。新合成沿用序列设置。对好首尾帧再安排合成动画。

![动态链接镜头、Premiere 剪辑、AE 合成、渲染片段](./assets/diagram.svg)

3. 在该合成内添加各层。按 **Cmd+S**（Windows **Ctrl+S**）保存，切回 Premiere，时间轴上的链接片段会更新。

4. 返修时在 Premiere 选链接片段，选 `编辑 > 编辑原片`。修改同一合成，让所有引用它的剪辑同步更新。

5. 复杂镜头在 Premiere 用 `剪辑 > 渲染并替换` 加快播放。下次联动修改前选 `剪辑 > 恢复未渲染` 回到链接状态。
