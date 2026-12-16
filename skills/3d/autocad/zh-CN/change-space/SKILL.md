---
name: autocad-change-space
title: "通过视口转换对象空间"
description: "在两个空间之间迁移对象并保持其图纸位置与大小。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["转换空间", "CHSPACE", "PS", "MSPACE", "PSPACE"]
sources:
  - title: "AutoCAD · CHSPACE（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-343F7917-6CED-4823-8E38-90895FF740EB.htm"
  - title: "AutoCAD · MSPACE（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-4FFCC0F6-ACA4-4C14-90BA-15A04E5ECA80.htm"
  - title: "AutoCAD · PSPACE（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-38E17265-2CF0-4A9F-8DF5-BC6A317C3683.htm"
  - title: "AutoCAD for Mac · CHSPACE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-F231A958-B4EF-4B75-9AF6-887DE828106F.htm"
---

# 通过视口转换对象空间

两个桌面版都可在布局中用 `CHSPACE`。选择对象前先确定起始空间。所选视口提供坐标与比例变换。

- 图纸转模型时先 `PSPACE`（`PS`），启动 `CHSPACE`，选图纸对象并按 **Enter**。按提示激活**目标**视口并确认。

- 模型转图纸时双击**源**视口内部，执行 `CHSPACE`，选可见模型对象并确认源视口。

![图纸 / 5 · 视口 / 1:50 · 模型 / 250](./assets/controls.svg)

- 同单位、1:50 视口下，5 个图纸单位变成 250 个模型单位。反向转换除以 50。扭转视图还会改变方向。

- 命令移动原对象。转入模型空间的对象可在其他视口出现，转入图纸空间的对象仅属于当前布局。
