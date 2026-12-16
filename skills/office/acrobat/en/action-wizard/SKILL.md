---
name: acrobat-action-wizard
title: "Action Wizard steps, prompts and folder output"
description: "Chain OCR, watermarking, optimization, Preflight and Save across a set of files."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Action Wizard", "Use guided actions", "Specify Settings", "Prompt User"]
sources:
  - title: "Use guided actions (Acrobat Pro)"
    url: "https://helpx.adobe.com/acrobat/using/action-wizard-acrobat-pro.html"
  - title: "Recognize text in scanned documents"
    url: "https://helpx.adobe.com/acrobat/desktop/create-documents/scan-documents-to-pdfs/recognize-text.html"
  - title: "Correcting problem areas with the Preflight tool (Acrobat Pro)"
    url: "https://helpx.adobe.com/acrobat/using/correcting-problem-areas-preflight-tool.html"
---

# Action Wizard steps, prompts and folder output

Chain OCR, watermarking, optimization, Preflight and Save across a set of files.

1. Choose `All tools > Use guided actions > Actions > New action` under **Add and manage** (classic `Tools > Action Wizard > New Action`). In **Create New Action** choose a folder or leave the input for selection at run time.

2. In **Choose tools to add** double-click tasks. In **Action steps to show**, move OCR above the watermark to avoid recognizing its lettering. Put optimization before a final Preflight profile so subsequent compression cannot undo its fixes.

![Input folder → OCR → Watermark · Processing → Optimize → Preflight · Save → Output folder](./assets/action-wizard.svg)

3. Use **Specify Settings** for recognition language, watermark placement and a Preflight profile containing the required fixups. **Prompt User** pauses for choices. Add a **Save** step with output folder and filename settings distinct from the input.

4. Save and name the action. Select it under the action list, check **Files to be processed > Add files**, then **Start**. **Stop** leaves completed outputs in place. **Resume** continues the batch. Read **Full report** for skipped files or failures before **Done**.
