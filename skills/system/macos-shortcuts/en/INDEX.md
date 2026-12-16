# Apple Shortcuts Skills Index (English)

Build Mac workflows with actions, variables and scripts, then run them from Finder, Spotlight or an automation.

## Editor & Launch

- **[Action library, inspector and run controls](./action-editor/SKILL.md)**
  - Arrange actions, switch sidebars and stop a test run from the keyboard.
  - `Action Library` · `Shortcut Details` · `Pin` · `⌘R`
- **[Action connections and intermediate previews](./action-connections/SKILL.md)**
  - Trace implicit input and inspect a value before another action converts it.
  - `Show Info` · `Quick Look` · `Input` · `Output`
- **[Custom folders and smart collections](./folders-collections/SKILL.md)**
  - Reorganize shortcuts while preserving their menu bar and Quick Action assignments.
  - `New Folder` · `All Shortcuts` · `Menu Bar`
- **[Finder Quick Actions and the Services menu](./quick-actions/SKILL.md)**
  - Expose a shortcut to selected files, folders or text in other apps.
  - `Use as Quick Action` · `Finder` · `Services Menu` · `Shortcut Input`
- **[Share Sheet and Receive What’s On Screen](./share-screen/SKILL.md)**
  - Choose explicit sharing or retrieve the current item from a supported app.
  - `Show in Share Sheet` · `Receive What’s On Screen` · `Input types`
- **[Shortcut Input and the no-input fallback](./input-fallback/SKILL.md)**
  - Configure the receive action for both selection-based and standalone runs.
  - `Shortcut Input` · `Stop and Respond` · `Ask For` · `Get Clipboard`
- **[Global keyboard shortcuts and Spotlight actions](./keyboard-spotlight/SKILL.md)**
  - Assign or remove a system-wide key combination and launch by name.
  - `Add Keyboard Shortcut` · `Run with` · `Spotlight`
- **[Menu bar, Dock wrappers and widgets](./menu-bar-dock/SKILL.md)**
  - Choose a persistent launcher for a shortcut or an ordered collection.
  - `Pin in Menu Bar` · `Add to Dock` · `Edit Shortcuts`
- **[Time, app and device triggers in macOS Tahoe](./automation-triggers/SKILL.md)**
  - Pair an event with an existing shortcut and choose when it needs confirmation.
  - `Automation` · `Time of Day` · `App` · `Run Immediately`

## Variables & Collections

- **[Magic Variables and their source actions](./magic-variables/SKILL.md)**
  - Bind a field to an earlier result, trace the token and clear a binding.
  - `Magic Variable` · `Insert Variable` · `Select Variable` · `Reveal`
- **[Type conversion and property extraction](./type-properties/SKILL.md)**
  - Use the variable editor to extract different properties from one content object.
  - `Type` · `Content Graph` · `File` · `Image` · `Date`
- **[Set Variable and Add to Variable across loops](./manual-variables/SKILL.md)**
  - Decide when to overwrite one value, accumulate items or reuse a Magic Variable.
  - `Set Variable` · `Add to Variable` · `Magic Variable`
- **[Clipboard input, Local Only and expiration](./clipboard/SKILL.md)**
  - Read the current clipboard once and control the lifetime of a new copy.
  - `Get Clipboard` · `Copy to Clipboard` · `Local Only` · `Expiration`
- **[List construction, one-based indices and ranges](./list-index/SKILL.md)**
  - Preserve mixed objects and extract one item or an inclusive slice automatically.
  - `List` · `Get Item from List` · `Item at Index` · `Items in Range`
- **[Build typed dictionaries and parse JSON](./dictionary-json/SKILL.md)**
  - Preserve numbers, booleans, arrays and nested objects through JSON conversion.
  - `Dictionary` · `JSON` · `Get Dictionary from Input` · `Array`
- **[Nested keys and Set Dictionary Value](./dictionary-paths/SKILL.md)**
  - Read a dotted key path and propagate a modified child dictionary back to its parent.
  - `Get Dictionary Value` · `Set Dictionary Value` · `Dot notation`

## Prompts & Flow

- **[Ask Each Time and typed input prompts](./runtime-input/SKILL.md)**
  - Prompt for one action parameter or capture one answer for repeated use.
  - `Ask Each Time` · `Ask for Input` · `Magic Variable`
- **[Choose from List with multiple selection](./choose-list/SKILL.md)**
  - Start with everything checked and return the selected objects or dictionary values.
  - `Choose from List` · `Select Multiple` · `Select All Initially`
- **[Choose from Menu and branch results](./menu-branches/SKILL.md)**
  - Route one choice to its own actions and merge results at End Menu.
  - `Choose from Menu` · `End Menu` · `Menu Result`
- **[If, Otherwise and multiple conditions](./if-conditions/SKILL.md)**
  - Combine typed comparisons with Any or All and retrieve the executed branch’s output.
  - `If` · `Otherwise` · `Any` · `All` · `If Result`
- **[Repeat counts, Repeat Item and collected results](./repeat-results/SKILL.md)**
  - Track an item and its index independently and return one result per iteration.
  - `Repeat` · `Repeat with Each` · `Repeat Item` · `Repeat Index` · `Repeat Results`
- **[Run Shortcut with structured input and output](./run-shortcut/SKILL.md)**
  - Call a reusable shortcut with named arguments and return a dictionary to its caller.
  - `Dictionary` · `Run Shortcut` · `Stop and Output`
- **[Stop and Output, Stop Shortcut and Nothing](./stop-nothing/SKILL.md)**
  - Return early or break an implicit connection while keeping the next action runnable.
  - `Stop Shortcut` · `Stop and Output` · `Nothing`
- **[Wait, Wait to Return and nonblocking feedback](./wait-comment/SKILL.md)**
  - Choose a timed delay, a return to Shortcuts or a confirmation dialog.
  - `Wait` · `Wait to Return` · `Comment` · `Show Alert` · `Show Notification`

## Text & Dates

- **[Split Text and Combine Text separators](./split-combine/SKILL.md)**
  - Turn a string into list items and join them with a different delimiter.
  - `Text` · `Split Text` · `Combine Text`
- **[Match Text and numbered capture groups](./regex-groups/SKILL.md)**
  - Keep match objects intact until Get Group from Matched Text extracts a capture.
  - `Match Text` · `Get Group from Matched Text` · `Regex`
- **[Replace Text with regular expressions](./regex-replace/SKILL.md)**
  - Reorder captures, constrain matches to line boundaries and preserve unmatched text.
  - `Replace Text` · `Regular Expression` · `Capture groups`
- **[Make Rich Text from Markdown or HTML](./rich-text/SKILL.md)**
  - Render markup and keep formatting when passing the result to another app.
  - `Markdown` · `HTML` · `Rich Text`
- **[Format Date with custom ICU patterns](./date-format/SKILL.md)**
  - Distinguish month and minute fields, calendar years and literal separators.
  - `Format Date` · `Custom` · `Format String` · `ICU`
- **[Adjust Date and Get Time Between Dates](./date-arithmetic/SKILL.md)**
  - Apply calendar offsets, measure intervals and convert Unix timestamps before formatting.
  - `Adjust Date` · `Get Time Between Dates` · `Unix time`
- **[Use Model input, Follow Up and typed output](./use-model/SKILL.md)**
  - Feed an earlier result to Apple Intelligence and choose how its response enters the workflow.
  - `Use Model` · `Follow Up` · `Output`

## Files & PDF

- **[File references and recursive folder contents](./folder-contents/SKILL.md)**
  - Select a fixed file or enumerate the contents of a supplied folder at runtime.
  - `File` · `Get Contents of Folder` · `Recursive`
- **[Filter Files by metadata, sort order and limit](./filter-files/SKILL.md)**
  - Narrow an existing file list and keep the newest or largest matches.
  - `Filter Files` · `Add Filter` · `Sort by` · `Limit`
- **[Save File destinations, overwrites and Rename File](./save-rename/SKILL.md)**
  - Name a generated result or rename an existing file in place.
  - `Save File` · `Subpath` · `Overwrite If File Exists` · `Rename File`
- **[Make Archive and Extract Archive](./archives/SKILL.md)**
  - Control archive membership and choose where expanded items are saved.
  - `File list` · `Make Archive` · `Extract Archive`
- **[Make PDF, split pages and reassemble selections](./pdf-pages/SKILL.md)**
  - Control page order by manipulating a list of single-page PDFs.
  - `Split PDF into Pages` · `Get Item from List` · `Make PDF`
- **[PDF text extraction and image compression](./pdf-text-size/SKILL.md)**
  - Read the document’s text layer separately from reducing the size of embedded images.
  - `Get Text from PDF` · `Extract Text from Image` · `Optimize File Size of PDF`

## Media & Desktop

- **[Resize Image and Convert Image settings](./resize-convert/SKILL.md)**
  - Control pixel dimensions separately from output format, quality and metadata.
  - `Resize Image` · `Convert Image` · `Preserve Metadata`
- **[Crop Image anchors and Overlay Image placement](./crop-overlay/SKILL.md)**
  - Set the crop rectangle, then control the foreground and background independently.
  - `Crop Image` · `Overlay Image` · `Position`
- **[Combine Images direction, grid and spacing](./combine-images/SKILL.md)**
  - Arrange an ordered image list on one canvas and predict the output dimensions.
  - `Combine Images` · `Grid` · `Spacing`
- **[Take Screenshot and Live Text recognition](./screenshot-ocr/SKILL.md)**
  - Choose a full screen, region or window and extract text from the captured image.
  - `Take Screenshot` · `Window` · `Extract Text from Image`
- **[Encode Media audio, video and speed settings](./encode-media/SKILL.md)**
  - Extract an audio track or choose video size and playback speed before saving.
  - `Encode Media` · `Audio Only` · `HEVC` · `Speed`
- **[Find, move and resize windows across displays](./window-layout/SKILL.md)**
  - Target the intended window before applying display, position and size controls.
  - `Find Windows` · `Move Window` · `Resize Window`
- **[Split Screen and app visibility controls](./app-layout/SKILL.md)**
  - Pair two apps and distinguish hiding a workspace from quitting its apps.
  - `Split Screen` · `Hide App` · `Quit App`
- **[Set Focus, display, sound and Wi-Fi controls](./focus-display/SKILL.md)**
  - Specify a target state, a duration or a toggle and restore numeric levels.
  - `Set Focus` · `Set Brightness` · `Set Appearance` · `Set Volume` · `Set Wi-Fi`

## Web & Scripting

- **[Get Contents of URL methods, headers and request bodies](./url-requests/SKILL.md)**
  - Configure GET queries or send typed JSON, form fields and binary files.
  - `Get Contents of URL` · `Headers` · `Request Body` · `JSON`
- **[URL Encode, Expand URL and Open URLs](./url-encoding/SKILL.md)**
  - Escape individual query values, resolve redirects and choose the receiving app.
  - `URL Encode` · `Expand URL` · `Open URLs`
- **[Shortcuts URL schemes and x-callback-url](./url-schemes/SKILL.md)**
  - Open an editor, run a named shortcut with input or return text to the calling app.
  - `Open URLs` · `run-shortcut` · `x-callback-url`
- **[Base64 encoding, decoding and file hashes](./base64-hash/SKILL.md)**
  - Keep the original bytes distinct from their text representation when calculating a digest.
  - `Base64 Encode` · `Decode` · `Hash` · `SHA-256`
- **[Run Shell Script through stdin or arguments](./shell-input/SKILL.md)**
  - Select a shell, preserve argument boundaries and capture standard output.
  - `Run Shell Script` · `stdin` · `Arguments` · `Run as Administrator`
- **[Run AppleScript with input lists and records](./applescript/SKILL.md)**
  - Read the action’s input list and expose an AppleScript record as a dictionary.
  - `Run AppleScript` · `Records` · `Dictionary` · `Automation`
- **[Run JavaScript for Mac Automation (JXA)](./jxa/SKILL.md)**
  - Use the run handler to transform a list or query a scriptable Mac app.
  - `Run JavaScript for Mac Automation` · `JXA` · `Automation`
- **[Run JavaScript on an active Safari webpage](./safari-javascript/SKILL.md)**
  - Pass a live page through Services and return a value with completion().
  - `Run JavaScript on Webpage` · `Safari` · `completion()`
- **[Run shortcuts from Terminal with typed input and output](./command-line/SKILL.md)**
  - List, inspect and invoke a shortcut while preserving file input and selecting an output format.
  - `shortcuts run` · `shortcuts view` · `--input-path` · `--output-type`

## Library & Sharing

- **[Duplicate a shortcut and control iCloud Sync](./sync-duplicates/SKILL.md)**
  - Keep an editable variant and understand which library changes reach other devices.
  - `Duplicate` · `Rename` · `iCloud Sync`
- **[Import and inspect Automator workflows](./automator-import/SKILL.md)**
  - Convert a .workflow file and locate actions that need a native replacement.
  - `Automator` · `Open With` · `Show Info`
- **[Per-shortcut privacy and advanced permissions](./privacy-permissions/SKILL.md)**
  - Revoke a saved grant and distinguish app-wide script and data-sharing controls.
  - `Reset Privacy` · `Allow Running Scripts` · `Allow Sharing Large Amounts of Data`
- **[Setup and import questions for shared shortcuts](./import-questions/SKILL.md)**
  - Replace personal parameters with recipient-supplied values during setup.
  - `Setup` · `Question Text` · `Default Answer`
- **[iCloud links and .shortcut export audiences](./share-export/SKILL.md)**
  - Choose a link or file, specify who can import it and locate private sharing settings.
  - `Copy iCloud Link` · `Anyone` · `People Who Know Me`
- **[Sign exported .shortcut files in Terminal](./sign-shortcut/SKILL.md)**
  - Choose a signing mode and write a separate signed file for import.
  - `File > Export` · `shortcuts sign` · `.shortcut`
