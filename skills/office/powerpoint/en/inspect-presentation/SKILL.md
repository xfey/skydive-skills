---
name: powerpoint-inspect-presentation
title: "Inspect Presentation and remove hidden information"
description: "Identify personal metadata and nonvisible slide content and remove selected categories from a distribution copy."
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: en
os: [macos, windows]
tags: [Document Inspector, Inspect Document, Properties, Notes, Comments]
sources:
  - title: "Remove hidden data and personal information by inspecting documents, presentations, or workbooks | Microsoft Support"
    url: "https://support.microsoft.com/en-us/office/collab-files/remove-hidden-data-and-personal-information-by-inspecting-documents-presentations-or-workbooks"
---

# Inspect Presentation and remove hidden information

On Windows save a separate copy and choose `File > Info > Check for Issues > Inspect Document`. In **Document Inspector**, choose the categories to scan and select **Inspect**.

1. Review **Document Properties and Personal Information**, **Comments and Annotations** and **Presentation Notes** separately. **Remove All** applies to a whole result category across slides.

2. **Invisible On-Slide Content** misses objects covered by other objects. **Off-Slide Content** excludes off-slide objects with animation effects. Review these separately in the **Selection Pane**.

![Document Inspector (3 categories) · Remove All (Notes) · Reinspect (2 categories)](./assets/inspect-presentation.svg)

3. Use **Reinspect** after changes. An embedded Excel workbook may contain more data than its displayed chart. Inspect the workbook separately or replace the chart with a picture for a static copy.

4. Mac lacks the Windows Document Inspector. Use `File > Properties`, `Review > Comments`, the **Notes** pane and **Selection Pane** for manual review. A hidden slide remains in the PPTX.

5. **Hide Slide** only changes playback. In Slide Sorter select any slides to omit from the copy and press Delete.
