---
name: acrobat-tags-tree
title: "修复辅助工具标签树"
description: "定位所选文字的标签，修改标题级别、父子关系与内容引用。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["辅助工具标签", "标签树", "标题", "粘贴子元素"]
sources:
  - title: "使用“内容”和“标签”面板编辑文档结构 (Acrobat Pro)"
    url: "https://helpx.adobe.com/cn/acrobat/using/editing-document-structure-content-tags.html"
  - title: "创建和验证 PDF 辅助工具 (Acrobat Pro)"
    url: "https://helpx.adobe.com/cn/acrobat/using/create-verify-pdf-accessibility.html"
---

# 修复辅助工具标签树

定位所选文字的标签，修改标题级别、父子关系与内容引用。

1. 未加标签的 PDF 选`所有工具 > 为辅助功能做好准备 > 自动标记 PDF`。已有修订的文件从**视图 > 显示/隐藏 > 侧面板 > 辅助工具标签**进入。重新生成标签树可能覆盖手工修订。

2. 选中页面文字，点**选项 > 从所选项目查找标签**。启用**用高亮标记内容**并展开标签。内容引用将逻辑结构与页面文字关联。

![Document → 根元素 · H1 → 标题 · P → 段落内容](./assets/tags-tree.svg)

3. 打开**属性**将元素类型改为 H1、H2 或 P。仅修改标签标题不会改变语义类型。用**新建标签**补容器，再移入子元素。

4. 剪切错位标签后选目标。**粘贴**插在其后同级，**粘贴子元素**放入目标内部。展开移动后的分支，检查内容引用和朗读次序。
