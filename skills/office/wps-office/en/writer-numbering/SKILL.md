---
name: wps-office-writer-numbering
title: "Multilevel numbering and chapter restarts"
description: "Assign a number format to each list level and reset subordinate counters at chapter boundaries."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS Writer", "Multi-level Numbering", "Level 1", "Restart", "Continue"]
sources:
  - title: "Guide to Using Bullets and Numbering in WPS Docs for Mac"
    url: "https://help.wps.com/c/wps-docs-editing-collaboration/2103063667528028161-guide-to-using-bullets-and-numbering-in-wps-docs-for-mac"
  - title: "Guide to Using Bullets and Numbering in WPS Docs"
    url: "https://help.wps.com/c/wps-docs-editing-collaboration/2104742037475151873-guide-to-using-bullets-and-numbering-in-wps-docs"
  - title: "How to set up multilevel numbering in WPS Writer"
    url: "https://www.wps.com/academy/how-to-set-up-multilevel-numbering-in-wps-writer/1862100/"
  - title: "如何自定义文档多级编号？-WPS学堂"
    url: "https://www.wps.cn/learning/question/detail/id/1460.html"
  - title: "如何设置多级编号根据章节排序？-WPS学堂"
    url: "https://www.wps.cn/learning/question/detail/id/330222.html"
---

# Multilevel numbering and chapter restarts

In Writer open `Home > Numbering > More Numbering`. Choose **Outline Numbered** or **Multi-level Numbering**, select a pattern and click **Customize**. On Mac the basic **Custom** dialog also edits single levels.

1. Select **Level** 2. Keep the parent and child number placeholders in **Number format**. Type punctuation between them. A literal 1 stays fixed when the chapter changes.

2. In the expanded options use **Link level to style** to associate this level with Heading 2. Match level 1 with Heading 1 so the same style hierarchy drives the sequence.

![Level 1 · Restart · Continue](./assets/writer-numbering.svg)

3. Set **Start at** to 1. Under **Restart numbering after**, choose level 1. The first item in chapter 2 becomes 2.1. Clear the restart option to keep counting across chapters.

4. Adjust **Number position** and **Text Position** separately to allow for two-digit numbers. At the start of a list item use `Tab` to demote or `Shift+Tab` to promote.
