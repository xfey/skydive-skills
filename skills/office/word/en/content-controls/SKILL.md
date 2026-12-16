---
name: word-content-controls
title: "Developer controls, placeholders and list choices"
description: "Configure content control properties and distinguish modern Windows controls from Mac form fields."
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: ["Developer", "Content Controls", "Design Mode", "Combo Box"]
sources:
  - title: "Create a form in Word that users can complete or print | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/create-a-form-in-word-that-users-can-complete-or-print"
  - title: "Save a Word document as a template | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/save-a-word-document-as-a-template"
---

# Developer controls, placeholders and list choices

A **content control** defines a region for structured input. Word for Mac exposes a smaller form-authoring toolset than Windows.

1. Enable **Developer** under `Word > Settings > Ribbon & Toolbar` (Windows `File > Options > Customize Ribbon > Main Tabs`). Mac offers **Text Box**, **Check Box** and **Combo Box** form fields with **Options**.

2. In Windows `Developer > Controls` choose **Rich Text** for mixed formatting or **Plain Text** for simpler input. **Drop-Down List** limits entries to choices. **Combo Box** also accepts typed values.

![Input rules for Windows content controls](./assets/content-controls.svg)

3. Open **Properties** to set title, tag, date display or **Add** list entries. Use **Design Mode** to replace placeholder text, then turn it off for normal input.

4. **Content control cannot be deleted** preserves the container. **Contents cannot be edited** freezes its value. For full control authoring and list maintenance use Windows, then save a reusable `.dotx`.
