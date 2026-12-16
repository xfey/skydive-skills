---
name: word-document-inspector
title: "Document Inspector and hidden revision data"
description: "Identify hidden content and metadata, remove selected categories and distinguish removal from markup display."
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: ["Document Inspector", "Document Properties", "Hidden Text", "Remove All"]
sources:
  - title: "Remove hidden data and personal information by inspecting documents, presentations, or workbooks | Microsoft Support"
    url: "https://support.microsoft.com/en-us/office/collab-files/remove-hidden-data-and-personal-information-by-inspecting-documents-presentations-or-workbooks"
  - title: "Track changes in Word | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/training/track-changes-in-word"
---

# Document Inspector and hidden revision data

**No Markup** leaves revision history in the file. Windows **Document Inspector** reports stored changes, comments, personal properties and hidden content by category.

1. On Mac use `Review > Protect > Protect Document` and look for **Remove personal information from this file on save** under Privacy. This setting has narrower scope than the Windows inspector.

2. For selective revision decisions use `Review > All Markup`, then **Accept** or **Reject** and delete unwanted comment threads separately. Resolving a comment keeps it stored.

![Visibility and stored content](./assets/document-inspector.svg)

3. In a Windows distribution copy choose `File > Info > Check for Issues > Inspect Document`. Select inspection categories and click **Inspect**. Review **Document Properties and Personal Information** separately from revisions.

4. Use **Remove All** only beside the intended result. The headers, footers and watermarks category also removes visible layout objects. Choose **Reinspect** to see remaining findings.
