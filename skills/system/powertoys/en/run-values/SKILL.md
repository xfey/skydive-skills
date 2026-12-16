---
name: powertoys-run-values
title: "Generate identifiers and format dates in Run"
description: "Choose random or name-based UUIDs, transform text and query a specific timestamp."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["PowerToys Run", "Value Generator", "Time and date"]
sources:
  - title: "PowerToys Run · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/run"
---

# Generate identifiers and format dates in Run

Choose random or name-based UUIDs, transform text and query a specific timestamp.

1. In **PowerToys Settings > PowerToys Run > Plugins**, enable **Value Generator** and **Time and date**. Press **Alt+Space**.

2. Use `# guid` for a random identifier or `# uuid7` for a time-ordered one. `# guidv3 ns:DNS example.org` repeats for the same namespace and name.

3. Use `# base64 abc` to encode and `# base64d YWJj` to decode. With `# url`, supply only the query fragment if the address delimiters must stay intact.

![Random — # guid → Encode — # base64 abc → Calendar — ) calendar week](./assets/diagram.svg)

4. Type `)` to browse date formats. Follow a format with `::` and a local date, as in `) calendar week::3/27/2022` on a US system.

5. Use `) unix epoch` for the current timestamp. Expand the date plugin to add one custom format per line.
