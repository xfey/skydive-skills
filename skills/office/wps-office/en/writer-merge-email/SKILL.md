---
name: wps-office-writer-merge-email
title: "Mail merge email fields and message formats"
description: "Bind the recipient column, preview the record set and select HTML or plain text."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS Writer", "Recipients", "Message format", "Merge and Send"]
sources:
  - title: "WPS Docs Recipients Feature User Guide"
    url: "https://help.wps.com/c/wps-docs-mail-merge/2104476764335624194-wps-docs-recipients-feature-user-guide"
  - title: "Guide to Using the View Merged Data Feature in WPS Docs"
    url: "https://help.wps.com/c/wps-docs-mail-merge/2104476765027684354-guide-to-using-the-view-merged-data-feature-in-wps-docs"
  - title: "Guide to Using the Email Configuration Feature in WPS Docs"
    url: "https://help.wps.com/c/wps-docs-mail-merge/2104476765321285634-guide-to-using-the-email-configuration-feature-in-wps-docs"
  - title: "Guide to Using the Merge and Send Feature in WPS Docs"
    url: "https://help.wps.com/c/wps-docs-mail-merge/2104476762771148801-guide-to-using-the-merge-and-send-feature-in-wps-docs"
---

# Mail merge email fields and message formats

With a data source open in Writer choose `Mail Merge > Email Configuration` where available. Use the sending account and SMTP settings supplied by its mail provider.

1. Use **Recipients** to filter and deselect excluded records. Duplicate email addresses in different rows can produce multiple messages.

2. Choose **View Merged Data** and move through records. Check that the address field and the body fields refer to the same recipient.

![Recipients · Message format · Merge and Send](./assets/writer-merge-email.svg)

3. Open **Merge and Send**. Select the column containing email addresses as the recipient field and enter the subject separately. Choose HTML to keep formatting or plain text for unformatted content.

4. Confirming this dialog initiates delivery for the selected records. To inspect merged output without sending, use **Merge to New Document** instead.
