# Notion Skills Index (English)

Organize pages and blocks, connect databases, build formulas and automations, and publish shared knowledge.

## Pages & Blocks

- **[Slash commands and the block action menu](./block-actions/SKILL.md)**
  - Insert a block, convert existing content or apply one action to a selection.
  - `Slash commands` · `Turn into` · `Block selection` · `Color`
- **[Markdown triggers and keyboard block editing](./markdown-shortcuts/SKILL.md)**
  - The start of a block accepts structural prefixes. Paired markers format text within it.
  - `Markdown` · `Toggle list` · `Indentation` · `Keyboard shortcuts`
- **[Toggle headings, callouts and table of contents](./headings-and-callouts/SKILL.md)**
  - Heading level controls outline depth. Block indentation controls which content folds.
  - `Toggle heading 2` · `Callout` · `Table of contents`
- **[Column drop guides and nested layouts](./column-layouts/SKILL.md)**
  - The length and orientation of the blue guide determine where a dragged block lands.
  - `Columns` · `Nested columns` · `Drag and drop`
- **[Page appearance, page lock and database lock](./page-style-lock/SKILL.md)**
  - Page styling affects the current document. The two lock switches protect different kinds of edits.
  - `Appearance & layout` · `Lock page` · `Lock database`
- **[Simple table sizing, merges and database conversion](./simple-tables/SKILL.md)**
  - Use a table block for a fixed grid and convert it when rows need their own pages.
  - `Table` · `Merge cells` · `Turn into database`
- **[Inline and block equations with KaTeX](./equations/SKILL.md)**
  - Use inline math inside prose or a separate block for a display equation.
  - `KaTeX` · `Inline equation` · `Block equation`
- **[Mermaid diagrams in code blocks](./mermaid-diagrams/SKILL.md)**
  - The code block’s language determines whether Mermaid source can render as a diagram.
  - `Mermaid` · `Code block` · `Flowchart`
- **[Page and person mentions, backlinks and reminders](./mentions-backlinks/SKILL.md)**
  - An @ mention can link to a page, notify a person or carry a scheduled reminder.
  - `@ Page` · `Backlinks` · `@remind`
- **[Synced blocks, originals and detached copies](./synced-blocks/SKILL.md)**
  - Every linked instance edits the same content. Access follows the page holding the original.
  - `Synced block` · `Original` · `Unsync all`

## Databases

- **[Full-page databases, inline blocks and record opening](./database-placement/SKILL.md)**
  - Database placement and the way individual records open are separate settings.
  - `Full page` · `Inline` · `Open pages in`
- **[Table visibility, frozen columns and calculations](./table-columns/SKILL.md)**
  - A database column corresponds to a property. Each table view controls how it is shown and summarized.
  - `Table` · `Freeze up to column` · `Calculate`
- **[Database page layouts, pinned properties and tabs](./database-layouts/SKILL.md)**
  - One layout controls every existing and future page in a database across all views.
  - `Customize layout` · `Pinned properties` · `Tabbed` · `Property group`
- **[Automatic IDs, prefixes and direct links](./unique-id/SKILL.md)**
  - IDs identify pages independently of the current sort order and visible row number.
  - `ID` · `Prefix` · `Auto-numbering`
- **[Status groups and conditional colors](./status-and-color/SKILL.md)**
  - Status labels belong to three fixed groups. Conditional colors add a separate display rule per view.
  - `Status` · `Conditional color` · `Page background`
- **[Sub-item nesting, filtering and parent operations](./sub-items/SKILL.md)**
  - Sub-items are database pages with their own properties and a parent link.
  - `Nested in toggle` · `Flattened list` · `Card property`
- **[Database defaults and repeating templates](./database-templates/SKILL.md)**
  - Defaults choose the content of a new page. Repetition creates pages on a schedule.
  - `Database templates` · `Repeat` · `Default template`
- **[Self-referential filters in database templates](./template-linked-filters/SKILL.md)**
  - Bind an embedded view to each newly created parent through a relation filter.
  - `Database template` · `Linked view` · `Relation` · `Self-referential filter`
- **[CSV import, column mapping and merge behavior](./csv-merge/SKILL.md)**
  - CSV rows become pages and columns become properties. Both import paths append records.
  - `UTF-8 CSV` · `New database` · `Merge with CSV`

## Views & Charts

- **[Linked database views and source switching](./linked-views/SKILL.md)**
  - Views keep their own filters, sorts and groups. Linked pages and property definitions still belong to the source.
  - `Linked view` · `Data sources` · `Filter` · `Sort`
- **[Advanced filter groups and sort precedence](./filters-sorts/SKILL.md)**
  - Filters decide membership. Sort precedence resolves ties among matching rows.
  - `Advanced filter` · `AND` · `OR` · `Sort`
- **[List rows, gallery previews and feed cards](./list-gallery-feed/SKILL.md)**
  - Choose among compact metadata, visual previews and a scrollable discussion surface for the same pages.
  - `List` · `Gallery` · `Feed`
- **[Board groups, sub-groups and empty columns](./board-groups/SKILL.md)**
  - A board uses one property for columns and another for horizontal lanes.
  - `Group` · `Sub-groups` · `Hide empty groups`
- **[Calendar dates and timeline ranges](./calendar-timeline/SKILL.md)**
  - Calendar cards occupy days. Timeline bars encode the start and end of an interval.
  - `Calendar` · `Timeline` · `Edge handle`
- **[Timeline dependencies and automatic date shifts](./timeline-dependencies/SKILL.md)**
  - A dependency orders two pages in time. The shift policy determines whether moving the predecessor also moves the successor.
  - `Timeline` · `Dependencies` · `Date shifting` · `Avoid weekends`
- **[Map pins and place property selection](./map-view/SKILL.md)**
  - A map plots one place property per view and displays up to 100 items at once.
  - `Place` · `Map by` · `Filter`
- **[Bar and line charts, grouping and cumulative totals](./chart-axes/SKILL.md)**
  - The X axis defines buckets and their order. The Y axis measures each bucket or its running total.
  - `Bar chart` · `Line chart` · `Cumulative`
- **[Donut slices, legends and chart drill-down](./donut-charts/SKILL.md)**
  - Donuts partition a measure by category and let you inspect the records behind a segment.
  - `Donut chart` · `Legend` · `Segment`
- **[Dashboard widgets and filters across sources](./dashboard-views/SKILL.md)**
  - Business and Enterprise dashboards combine views from multiple databases in one layout.
  - `Dashboard` · `Widgets` · `Global filters`

## Relations & Formulas

- **[Relation direction, page limits and display modes](./relations/SKILL.md)**
  - A relation stores page references. Direction determines where those links can be edited.
  - `Relation` · `Two-way relation` · `Property visibility`
- **[Rollup inputs, counts, percentages and ranges](./rollups/SKILL.md)**
  - Each rollup follows one relation, reads one property and applies a calculation per source page.
  - `Rollup` · `Relation` · `Calculate` · `Sum`
- **[Formula editor, property tokens and local variables](./formula-editor/SKILL.md)**
  - Formulas 2.0 evaluates one expression per row and preserves numbers, dates, lists and page references.
  - `Formulas 2.0` · `let()` · `lets()`
- **[Date arithmetic, range endpoints and formatted output](./formula-dates/SKILL.md)**
  - Date functions return different types. Choose a date for scheduling, a number for elapsed time or text for a label.
  - `Formulas 2.0` · `dateAdd()` · `dateBetween()` · `formatDate()`
- **[Clamped progress bars and styled status badges](./formula-progress/SKILL.md)**
  - Keep a numeric ratio for sorting and derive text for display in a second formula.
  - `Formulas 2.0` · `progress` · `style()`
- **[Formula lists across relations with filter, map and sum](./formula-relation-lists/SKILL.md)**
  - A relation returns a list of pages even when limited to one page. Formulas 2.0 can read each page’s properties directly.
  - `Formulas 2.0` · `map()` · `filter()` · `sum()`

## Forms & Automations

- **[Form questions, property mapping and conditional logic](./form-builder/SKILL.md)**
  - Each form question writes to a database property. Each submission creates one page.
  - `Form` · `Question type` · `Conditional logic`
- **[Form access, anonymity and response permissions](./form-access/SKILL.md)**
  - Who can fill out a form, whose name is recorded and who can reopen a response are separate controls.
  - `Share form` · `Workspace link` · `Web link`
- **[Page buttons, block placement and action order](./button-blocks/SKILL.md)**
  - A page button runs a reusable sequence at its location. A database button runs in the context of a row.
  - `Button` · `Show confirmation` · `Insert blocks`
- **[Database button properties and current-page variables](./database-buttons/SKILL.md)**
  - One button definition is shared by all rows. Each click supplies its own page context.
  - `Button` · `This page` · `Edit automation` · `Define variables`
- **[Database automation triggers and action scope](./database-automations/SKILL.md)**
  - An automation evaluates database events and applies one or more actions to the trigger page or other records.
  - `Page added` · `Edit property` · `Send notification to`
- **[Webhook actions, property selection and headers](./webhook-actions/SKILL.md)**
  - Paid plans can send an HTTP POST from a button or database automation to a receiving URL.
  - `Trigger` · `Send webhook` · `URL`

## Teamspaces

- **[Teamspace membership and inherited permissions](./teamspaces/SKILL.md)**
  - Teamspace type controls discovery and joining. Page permissions determine what members can do inside.
  - `Teamspace` · `Membership` · `Inherited permissions`
- **[Guest invitations, general access and permission levels](./sharing-guests/SKILL.md)**
  - A guest receives access to specific pages. General access can extend the same content to a larger audience.
  - `Share` · `Invite` · `General access`
- **[Database page rules and property access](./database-access/SKILL.md)**
  - On Business and Enterprise, page rules grant access to records and property rules control individual columns.
  - `Page-level access` · `Property access` · `Preview`
- **[Inline comments, page threads and reopening discussions](./comment-threads/SKILL.md)**
  - An inline thread follows selected content. Page discussions remain attached to the whole document.
  - `Comments` · `Resolved` · `Reopen`
- **[Wiki ownership, verification badges and expiry](./wiki-verification/SKILL.md)**
  - Verification marks reviewed pages in search and mentions and assigns responsibility for renewal.
  - `Wiki` · `Owner` · `Verification`
- **[Version history and database restore scope](./version-history/SKILL.md)**
  - Restore an entire snapshot or copy selected content from an earlier revision.
  - `Version history` · `Preview` · `Restore`

## Workspace & Sites

- **[Desktop tabs, windows and Command Search](./desktop-navigation/SKILL.md)**
  - A Notion desktop window holds one workspace. In the web app the browser manages tabs and windows.
  - `Desktop app` · `Tabs` · `Windows` · `Command Search`
- **[Quick Find, search filters and keyboard focus](./quick-find/SKILL.md)**
  - Choose a search scope according to where the matching text lives.
  - `Search` · `Title only` · `Database search` · `Keyboard shortcuts`
- **[Desktop offline pages, database limits and sync](./offline-pages/SKILL.md)**
  - Offline downloads belong to a device. The desktop and mobile apps support them, while the web browser requires a connection.
  - `Available offline` · `First view` · `Reconnect`
- **[Markdown, HTML and folder imports](./document-import/SKILL.md)**
  - Document import converts markup to editable blocks. A ZIP can preserve a directory hierarchy and local assets.
  - `Text & Markdown` · `HTML` · `ZIP`
- **[Markdown and CSV, HTML and scaled PDF exports](./page-export/SKILL.md)**
  - Choose structured files for reuse, HTML for browsing or a paginated PDF for fixed output.
  - `Markdown & CSV` · `HTML` · `PDF`
- **[Site publishing, indexing and template duplication](./site-publishing/SKILL.md)**
  - Publishing creates a public site with separate controls for discovery and duplication.
  - `Publish` · `Indexing` · `Duplicate as template`
- **[Site headers, navigation and custom domains](./site-customization/SKILL.md)**
  - Site customization controls the public header. Domain mapping connects a hostname you already own.
  - `Header` · `Navigation` · `Custom domain`
