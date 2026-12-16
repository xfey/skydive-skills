---
name: gws-compare-documents
title: "Compare documents as suggested edits"
description: "Use two independent files to create a third document that displays their differences."
app: google-workspace
app_name: "Google Workspace"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Docs", "Compare documents", "Suggestions"]
sources:
  - title: "Compare documents in Google Docs"
    url: "https://support.google.com/docs/answer/18512262?hl=en"
  - title: "Suggest edits in Google Docs"
    url: "https://support.google.com/docs/answer/6033474?hl=en"
---

# Compare documents as suggested edits

**Docs → open the baseline → Tools → Compare documents**

- Start with the version you want as the baseline. Reversing the two files reverses the meaning of insertions and deletions.

- Use the file picker to select the second Google document from Drive. For two revisions of a single file, **File → Version history** can show earlier states directly.

- In **Attribute differences to**, enter the name to display on the generated changes. This label cannot reconstruct each original author.

![Baseline → File A · Compare with → File B · Suggestions → New file C](./assets/diagram.svg)

- Choose whether to include comments from the selected document. Click **Compare**, then **Open** when the comparison is ready.

- Review the suggested differences in the newly created document. Accepting them there leaves both input files unchanged.

- Use individual **Accept** or **Reject** controls, or **Tools → Review suggested edits** to preview all changes before keeping the result.
