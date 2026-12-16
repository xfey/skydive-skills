---
name: autocad-block-definitions
title: "块定义、插入与写块"
description: "选取可复用的基点，区分图内定义和独立 DWG 文件。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["写块", "BLOCK", "B", "I", "W", "WBLOCK", "INSERT"]
sources:
  - title: "AutoCAD · BLOCK（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-B03434BE-0F68-4E31-BA8D-640EEC1D7FC9.htm"
  - title: "AutoCAD · WBLOCK（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-297ED4C5-DADC-4C3B-B4FA-94C56A04721B.htm"
  - title: "AutoCAD · INSERT（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-B840AB4A-91E2-4FEC-900A-33E40D1E1925.htm"
  - title: "AutoCAD · 关于块单位和插入比例"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-6C46049D-8636-442D-8BAC-CF4FD515FDC0.htm"
  - title: "AutoCAD for Mac · BLOCK (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-C638FC08-E63A-41DE-A204-558CC2E58DE5.htm"
---

# 块定义、插入与写块

`BLOCK`（`B`）通过**常用 → 块 → 创建**打开**块定义**（Mac **Draw → Block → Make**）。定义保存在当前 DWG 中。

- **拾取点**设置插入锚点。**选择对象**收集构件及属性定义。跨图复用前设置块单位。

- **保留**留下独立源对象，**转换为块**在原位放置参照，**删除**仅保留定义。

![图内定义 / B · 块参照 / I · 独立文件 / W](./assets/controls.svg)

- `INSERT`（`I`）使用块选项板（Mac **⌘2**）。指定插入点、比例和角度。各参照共享几何定义，保留独立变换。

- `WBLOCK`（`W`）将**块**、**整个图形**或选定**对象**写入 DWG。选择对象时指定输出基点和单位。

- 插入该 DWG 会将定义复制到主图。文件后续变化需要重定义才能体现。如需重载链接可用外部参照。
