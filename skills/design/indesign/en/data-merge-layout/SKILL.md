---
name: indesign-data-merge-layout
title: "Single and multiple record pagination"
description: "Separate record selection from records per page and control repeats, gutters and overflow reports."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["Create Merged Document", "Multiple Record Layout", "Rows First"]
sources:
  - title: "Merge records"
    url: "https://helpx.adobe.com/indesign/desktop/automation-and-scripting/merge-data/merge-records.html"
  - title: "Preview records in the target document"
    url: "https://helpx.adobe.com/indesign/desktop/automation-and-scripting/merge-data/preview-records-in-the-target-document.html"
  - title: "Set content placement options"
    url: "https://helpx.adobe.com/indesign/desktop/automation-and-scripting/merge-data/set-content-placement-options.html"
---

# Single and multiple record pagination

A merge can output a new editable INDD or export directly to PDF. Both use the record arrangement in the target layout.

1. **Range.** From `Window > Utilities > Data Merge` choose **Create Merged Document**. In Records choose All Records, Single Record or Range. This selects rows from the source.

2. **Density.** Under Records Per Document Page choose Single Record for one record per page or Multiple Records to repeat one designed block. Use a one-page target with one block. Fields on document pages of a multipage target or on multiple parents prevent multiple-record output.

![Single Record · Four records · four pages · Multiple Records · Rows first · one page](./assets/data-merge-layout.svg)

3. **Arrange.** In Multiple Record Layout set margins and row and column gaps. Rows First fills across, Columns First fills down. The full bounds of the repeated block determine how many copies fit.

4. **Output.** Enable Preview Multiple Record Layout to inspect page breaks. Enable the overset text report and missing-image alert. Click OK for a new document or use Export To PDF from the panel for direct output.
