---
name: word-excel-mail-merge
title: "Mail merge from Excel and recipient rules"
description: "Connect a worksheet, filter the recipient set, insert conditional text and produce individual merged records."
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: ["Mail Merge", "Select Recipients", "If Then Else", "Finish and Merge"]
sources:
  - title: "Mail merge using an Excel spreadsheet in Word | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/mail-merge-using-an-excel-spreadsheet"
  - title: "Use mail merge for bulk email, letters, labels, and envelopes in Word | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/use-mail-merge-for-bulk-email-letters-labels-and-envelopes"
  - title: "Set the rules for a mail merge | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/set-the-rules-for-a-mail-merge"
---

# Mail merge from Excel and recipient rules

A mail merge main document keeps the layout and field definitions. Each selected worksheet row supplies one record.

1. Use unique column headers in the first row and one record per row. Store identifiers with leading zeros as text in Excel. Save the workbook before connecting.

2. Choose `Mailings > Start Mail Merge > Letters`, then `Select Recipients > Use an Existing List`. Pick the workbook and worksheet. Use **Edit Recipient List** on Windows or **Filter Recipients** on Mac to limit rows.

![Two rules operate at different scopes](./assets/excel-mail-merge.svg)

3. Use **Insert Merge Field** for each value. At a conditional phrase choose `Rules > If...Then...Else`, select the field, comparison and the two possible outputs. **Skip Record If** omits an entire matching record.

4. Step through **Preview Results** with the arrows. Choose `Finish & Merge > Edit Individual Documents` for all, current or a record range. Edit the main document to change future runs.
