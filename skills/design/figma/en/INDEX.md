# Figma Skills Index (English)

Design responsive interfaces, build shared component libraries, and prototype interactions for developer handoff in Figma.

## Vector Design

- **[Vector networks, Bend handles and regional fills](./vector-junctions/SKILL.md)**
  - Join multiple segments at shared vertices, adjust Bézier continuity and fill enclosed regions independently.
  - `vector networks` · `Pen` · `Bend` · `Paint`
- **[Ellipse Arc controls and segment geometry](./arc-donut/SKILL.md)**
  - Use Start, Sweep and Ratio to calculate arc coverage, ring thickness and adjacent segment offsets.
  - `Arc` · `ellipse` · `sweep` · `ratio`
- **[Boolean operations, Outline stroke and Flatten](./boolean-search-icon/SKILL.md)**
  - Control how overlapping geometry combines and decide when to convert editable operands into vector paths.
  - `Boolean operations` · `Subtract selection` · `Outline stroke` · `Flatten` · `SVG` · `vector editing`
- **[Shape builder region extraction, subtraction and merging](./shape-builder/SKILL.md)**
  - Operate directly on intersection regions with click, modifier-click and drag gestures.
  - `Shape builder` · `extract region` · `vector editing`
- **[Simplify vector, Delete and heal, and Offset vector](./offset-sticker/SKILL.md)**
  - Reduce point count locally or globally and expand or contract a contour by a constant distance.
  - `Simplify vector` · `offset vector` · `delete and heal` · `join`
- **[Dashed strokes, caps and Variable width](./route-strokes/SKILL.md)**
  - Set dash rhythm, adjust cap geometry and taper a solid stroke with width points.
  - `dashed stroke` · `variable width` · `taper` · `caps`
- **[Radial repeat and editable transform groups](./radial-repeat/SKILL.md)**
  - Adjust repetition count and spacing in Figma Draw and expand a live transform into independent layers.
  - `Figma Draw` · `radial repeat` · `transforms` · `gap`
- **[Text on a path and baseline placement](./curved-label/SKILL.md)**
  - Attach editable text to a vector contour and control its position and distance from the original shape.
  - `text on a path` · `circular type` · `baseline` · `Figma Draw`

## Type & Effects

- **[Variable font axes and text style reuse](./variable-type/SKILL.md)**
  - Adjust width, weight and optical size through the font’s supported axes and reuse the settings in a text style.
  - `variable fonts` · `width axis` · `weight` · `typography`
- **[OpenType tabular figures and reusable text styles](./tabular-prices/SKILL.md)**
  - Set figure width and alignment, then save typography settings without tying them to a text box size.
  - `OpenType` · `tabular numbers` · `text styles` · `lining figures`
- **[Text truncation, Max lines and resizing](./truncate-titles/SKILL.md)**
  - Combine Truncate text with constrained width and automatic height to control multiline overflow.
  - `truncation` · `max lines` · `ellipsis` · `Auto Layout`
- **[Pattern fills and shared source layers](./pattern-source/SKILL.md)**
  - Reference one source from multiple fills or strokes while controlling tiling and scale per layer.
  - `pattern fill` · `tile` · `source` · `Figma Draw`
- **[Mask types, layer order and alpha gradients](./alpha-mask/SKILL.md)**
  - Control mask boundaries and opacity falloff while editing the image crop independently.
  - `alpha mask` · `gradient` · `image crop` · `mask group`
- **[Blend modes and group isolation](./blend-isolation/SKILL.md)**
  - Choose the compositing scope for layers, individual paints and effects through the parent blend mode.
  - `blend modes` · `Multiply` · `Pass through` · `isolation`
- **[Background blur, Layer blur and Glass effects](./glass-panel/SKILL.md)**
  - Separate foreground and background blur, adjust frosted transparency and control edge refraction.
  - `glassmorphism` · `Background blur` · `glass` · `refraction`
- **[3D transform, depth and parent perspective](./perspective-cards/SKILL.md)**
  - Rotate editable layers in a shared 3D space and control perspective distance independently of layer depth.
  - `3D transform` · `perspective` · `depth` · `backface`
- **[Figma Motion path trim and stroke keyframes](./motion-stroke/SKILL.md)**
  - Animate the visible interval of a stroke with independent start and end keyframes and export its timeline.
  - `Figma Motion` · `path trim` · `keyframes` · `animated GIF`

## Auto Layout

- **[Distribute horizontal spacing and pixel snapping](./pixel-distribution/SKILL.md)**
  - Calculate fractional gaps, control pixel snapping and preserve outer bounds during distribution.
  - `snap to pixel grid` · `distribute spacing` · `fractional pixels` · `alignment`
- **[Layout guide columns and resize constraints](./responsive-columns/SKILL.md)**
  - Calculate column spans from margins and gutters and anchor child edges to stretch columns.
  - `layout guide` · `layout grid` · `constraints` · `breakpoints` · `Stretch`
- **[Suggest auto layout and nested frame correction](./suggest-layout/SKILL.md)**
  - Infer layout groups from freeform layers and correct flow, nesting and sizing at each level.
  - `Suggest auto layout` · `flow` · `freeform` · `nested frames`
- **[Nested Auto Layout sizing and Ignore auto layout](./responsive-card/SKILL.md)**
  - Resolve width and height across nested frames and position independent layers with constraints.
  - `Auto Layout` · `Fill container` · `Hug contents` · `Ignore auto layout` · `Fixed` · `absolute position`
- **[Negative gaps and Canvas stacking order](./avatar-stack/SKILL.md)**
  - Set an explicit overlap and choose which end of an Auto Layout stack draws on top.
  - `negative gap` · `canvas stacking` · `overlap` · `Auto Layout`
- **[Auto Layout Wrap and min/max sizing](./wrap-cards/SKILL.md)**
  - Control line breaks with Wrap and bound the width of flexible children with min and max values.
  - `Auto Layout` · `Wrap` · `min width` · `max width` · `Fill container`
- **[Grid Auto Layout tracks, fractions and spans](./grid-dashboard/SKILL.md)**
  - Combine fixed and fractional tracks and span a child across multiple rows or columns.
  - `Auto Layout` · `Grid` · `column span` · `row span` · `fr`

## Components & Libraries

- **[Component properties and variant sets](./button-properties/SKILL.md)**
  - Configure variant axes and bind text, layer visibility and nested instance swaps to independent controls.
  - `component properties` · `variants` · `Boolean` · `Instance swap` · `Text` · `design systems`
- **[Expose nested instance properties](./expose-nested/SKILL.md)**
  - Surface a child’s variant and text controls on the parent and coordinate them with Boolean visibility.
  - `nested instances` · `expose properties` · `Boolean` · `component properties`
- **[Slot properties and instance content limits](./component-slots/SKILL.md)**
  - Convert nested frames into slots and configure preferred instances, sizing and layer-count guidance.
  - `slots` · `component properties` · `preferred instances` · `slot limits`
- **[Batch renaming and Multi-edit variants](./batch-edit-variants/SKILL.md)**
  - Normalize layer paths, edit matching layers across variants and number independent selections.
  - `Rename layers` · `multi-edit variants` · `matching layers` · `batch rename` · `component maintenance`
- **[Library publishing and selective asset updates](./library-handoff/SKILL.md)**
  - Publish style changes, enable a library in another file and inspect the values accepted by that file.
  - `library` · `text styles` · `publish` · `Dev Mode` · `Ready for dev` · `handoff`
- **[Moving published components between libraries](./move-library-components/SKILL.md)**
  - Preserve instance connections with Move to this file and distinguish a move from publishing a copy.
  - `libraries` · `move components` · `dependencies` · `publish`
- **[Swap library matching and style overrides](./swap-libraries/SKILL.md)**
  - Match assets across published libraries, handle missing references and control overrides during replacement.
  - `swap library` · `overrides` · `asset matching` · `team libraries`

## Variables

- **[Color variable aliases and mode inheritance](./variable-themes/SKILL.md)**
  - Reference base colors from semantic variables and resolve explicit and inherited modes through the layer hierarchy.
  - `variables` · `design tokens` · `aliases` · `dark mode` · `color system`
- **[Selection colors and bulk variable binding](./selection-recolor/SKILL.md)**
  - Isolate layers by paint, replace raw fills and strokes and distinguish style and variable references.
  - `Selection colors` · `color variables` · `migration` · `styles`
- **[Number variables for spacing, radius and responsive typography](./breakpoint-modes/SKILL.md)**
  - Bind layout and typography fields to number variables and switch their values through a parent frame’s mode.
  - `variable modes` · `breakpoints` · `spacing` · `radius` · `typography`
- **[Mixed variable types and local mode overrides](./validation-modes/SKILL.md)**
  - Synchronize color, text and visibility with one collection mode while keeping sibling instances independent.
  - `form validation` · `Boolean variables` · `string variables` · `error state`
- **[Variable scope and platform code syntax](./variable-code-syntax/SKILL.md)**
  - Filter eligible properties with Scope and expose platform-specific variable references in Dev Mode.
  - `variable scope` · `code syntax` · `CSS` · `Dev Mode`
- **[Tokens Studio variable import and JSON view](./token-json/SKILL.md)**
  - Map Figma collections and modes to plugin token sets and extract their JSON with aliases intact.
  - `Tokens Studio` · `design tokens` · `JSON` · `variables`

## Prototyping

- **[Prototype flow starting points and keyboard triggers](./prototype-flows/SKILL.md)**
  - Define separate entry frames, record Keyboard/Gamepad triggers and copy flow-specific links.
  - `flow starting point` · `prototype testing` · `Keyboard/Gamepad` · `presentation`
- **[Section navigation and scroll state in prototypes](./section-returns/SKILL.md)**
  - Target a section to resume its last visited frame and control scroll restoration separately.
  - `sections` · `prototype navigation` · `preserve scroll` · `state`
- **[Nested horizontal and vertical scroll overflow](./carousel-overflow/SKILL.md)**
  - Configure independent scroll axes, clipped viewports and programmatic scrolling to child layers.
  - `carousel` · `horizontal scroll` · `nested overflow` · `Scroll to`
- **[Sticky and Fixed positioning with Scroll to](./sticky-anchors/SKILL.md)**
  - Choose scroll behavior, control sticky stacking and reserve space above anchor targets.
  - `sticky` · `Scroll to` · `anchors` · `prototype`
- **[Open overlay, Swap overlay and Close overlay](./overlay-dialogs/SKILL.md)**
  - Control overlay transitions, backdrop opacity and dismissal without replacing the underlying frame.
  - `modal` · `drawer` · `overlay` · `swap overlay`
- **[Manual overlay positioning and popover bounds](./popover-menu/SKILL.md)**
  - Align a popover to its trigger, preserve offsets on swaps and control the area that receives outside clicks.
  - `popover` · `manual position` · `submenu` · `overlay`
- **[Interactive variants, Change to and state retention](./interactive-switch/SKILL.md)**
  - Connect variants inside a component set and control when navigation preserves or resets instance state.
  - `interactive components` · `Change to` · `Smart animate` · `prototype` · `state management`
- **[Smart animate layer matching and On drag interactions](./swipe-reveal/SKILL.md)**
  - Match nested layers across frames, interpolate position and control the end of a drag transition.
  - `Smart animate` · `On drag` · `drag transition` · `Clip content` · `micro-interactions`
- **[Prototype variables, Set variable and If/Else expressions](./cart-conditionals/SKILL.md)**
  - Bind a variable to multiple layers, calculate new values and route actions through Conditional branches.
  - `prototype variables` · `Set variable` · `Conditional` · `expressions` · `If Else`
- **[String bindings and Set variable mode in prototypes](./locale-prototype/SKILL.md)**
  - Use a language collection to switch multiple text bindings and resolve page-level overrides.
  - `localization` · `string variables` · `Set variable mode` · `prototype`
- **[Video fill interactions and playback state](./video-player/SKILL.md)**
  - Control autoplay, looping, seeking and playback continuity across prototype frames.
  - `video` · `playback` · `Smart animate` · `media controls`
- **[Prototype accessibility and screen reader order](./screen-reader/SKILL.md)**
  - Map layer names and actions to accessible roles and control the order of keyboard navigation.
  - `accessibility` · `screen reader` · `reading order` · `prototype`

## Collaboration & Handoff

- **[FigJam Mermaid import and connector routing](./figjam-flow/SKILL.md)**
  - Convert Mermaid syntax into editable nodes and control connector bends, labels and endpoint snapping.
  - `FigJam` · `Mermaid` · `connectors` · `flowchart`
- **[FigJam CSV import, sticky conversion and voting](./figjam-voting/SKILL.md)**
  - Convert cell data into grouped stickies and control vote allocation, visibility and results.
  - `FigJam` · `CSV` · `stickies` · `voting` · `affinity mapping`
- **[Branch updates, conflict resolution and merge review](./branch-review/SKILL.md)**
  - Apply updates from main, resolve conflicting edits and distinguish review, merge and library publication.
  - `branching` · `merge` · `conflicts` · `review`
- **[Version history, duplication and selective recovery](./recover-layer/SKILL.md)**
  - Name a checkpoint, browse autosaves and recover selected layers without reverting the whole file.
  - `version history` · `duplicate` · `restore` · `autosave`
- **[Measurements, annotations and Dev resource links](./handoff-annotations/SKILL.md)**
  - Save measurements, reference live layer properties and attach implementation links at component or instance scope.
  - `annotations` · `measurement` · `Dev resources` · `Ready for dev`
- **[Dev Mode focus view and interactive inspection](./focus-inspection/SKILL.md)**
  - Preview frame dimensions and variable modes locally and trace resolved values in Inspect.
  - `focus view` · `Dev Mode` · `responsive inspection` · `variables`
- **[Dev Mode version comparison and code differences](./compare-changes/SKILL.md)**
  - Inspect added, edited and deleted layers with Compare changes, Overlay and Compare code.
  - `Compare changes` · `Dev Mode` · `overlay` · `version history`
- **[Color profile assignment, conversion and export overrides](./color-profiles/SKILL.md)**
  - Control sRGB and Display P3 output separately from file-wide changes to color values or appearance.
  - `color management` · `Display P3` · `sRGB` · `export settings`
- **[Batch export configurations for PNG, SVG and PDF](./export-presets/SKILL.md)**
  - Combine output scales, suffixes, vector options and frame bounds in reusable export settings.
  - `export presets` · `SVG` · `PNG` · `PDF` · `batch export`
