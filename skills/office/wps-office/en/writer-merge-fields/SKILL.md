---
name: wps-office-writer-merge-fields
title: "Mail merge data, field mapping and Next"
description: "Connect worksheet records and advance only at repeated block boundaries."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS Writer", "Field Mapping", "Source row", "Next field", "Merge fields"]
sources:
  - title: "Guide to Using the Mail Merge Feature in WPS Docs for Mac"
    url: "https://help.wps.com/c/wps-docs-references-toc/2103063672275980289-guide-to-using-the-mail-merge-feature-in-wps-docs-for-mac"
  - title: "WPS Docs Data Source Feature User Guide"
    url: "https://help.wps.com/c/wps-docs-mail-merge/2104476764729888770-wps-docs-data-source-feature-user-guide"
  - title: "Guide to Inserting Merge Fields in WPS Docs"
    url: "https://help.wps.com/c/wps-docs-mail-merge/2104476764021051394-guide-to-inserting-merge-fields-in-wps-docs"
  - title: "User Guide for WPS Docs Field Mapping Feature"
    url: "https://help.wps.com/c/wps-docs-mail-merge/2104476763404488706-user-guide-for-wps-docs-field-mapping-feature"
  - title: "Guide to Using the Insert Next Field Feature in WPS Docs"
    url: "https://help.wps.com/c/wps-docs-mail-merge/2104476763710672898-guide-to-using-the-insert-next-field-feature-in-wps-docs"
  - title: "如何进行邮件合并"
    url: "https://help.wps.cn/c/docs-cjwt/2114920582486679554"
---

# Mail merge data, field mapping and Next

In Writer choose `References > Mail Merge` to expose the commands grouped under Mailings in Microsoft Word. Open `Mail Merge > Open Data Source`. Choose a workbook and the sheet containing the records.

1. Use one header row with distinct field names. Store codes with significant leading zeros as text in the source.

2. Position the cursor and choose **Insert Merge Field** for each value. Typing the displayed delimiters cannot create a merge field.

![Source row · Next field · Merge fields](./assets/writer-merge-fields.svg)

3. Open **Field Mapping** to pair template fields on the left with renamed columns on the right. One record supplies all fields until the record advances.

4. For multiple records on one page insert a **Next** field before each repeated block except the first. Putting it between two fields splits a record.
