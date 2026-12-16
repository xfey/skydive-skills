---
name: acrobat-bates-numbering
title: "Continuous Bates numbering across files"
description: "Assign fixed-width identifiers with a shared prefix, start number and suffix in file order."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Bates numbering", "Prefix", "Suffix", "Output Options"]
sources:
  - title: "Add Bates numbering in Acrobat Pro"
    url: "https://helpx.adobe.com/acrobat/desktop/edit-documents/apply-bates-numbering/add-bates.html"
  - title: "Add Bates numbering to existing file names in Acrobat Pro"
    url: "https://helpx.adobe.com/acrobat/desktop/edit-documents/apply-bates-numbering/bates-to-filenames.html"
  - title: "Remove Bates numbering in Acrobat Pro"
    url: "https://helpx.adobe.com/acrobat/desktop/edit-documents/apply-bates-numbering/remove-bates.html"
---

# Continuous Bates numbering across files

Assign fixed-width identifiers with a shared prefix, start number and suffix in file order.

1. Choose `Edit > More > Bates numbering > Add`. Use **Add files** for PDFs, folders or open documents. Arrange with **Move Up** and **Move Down** before numbering. The sequence crosses file boundaries.

2. Set destination and file naming in **Output Options**. Click **OK**, then place the caret in one of the six **Add Header and Footer** boxes and choose **Insert Bates Number**.

![Start 98 · 4 digits → AB-0098-X · File A · page 2 → AB-0099-X · File B · page 1 → AB-0100-X](./assets/bates-numbering.svg)

3. **Number of Digits** accepts 3–15, default 6. Set **Start Number**, then **Prefix** and **Suffix** including punctuation. Avoid `#` in either. For another batch start one above the previous last ID.

4. Check the longest label against page margins. To include the range in filenames, use **Output Options > Add to original file names** and enter `%BATES_NUMBER_KEY%` in **Insert Before** or **Insert After**. To remove the numbering, use `Edit > More > Bates numbering > Remove`.
