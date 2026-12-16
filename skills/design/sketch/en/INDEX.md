# Sketch Skills Index (English)

Design adaptive interfaces on macOS, share Sketch components and styles, preview interactions and hand off assets in the browser.

## Canvas

- **[Square grids and column layouts](./grid-layout/SKILL.md)**
  - Set grid intervals, compute column spans and switch snapping references on top-level frames.
  - `Grid Settings` · `Layout Settings` · `gutter` · `snapping`
- **[Ruler guides and distance measurements](./measure-guides/SKILL.md)**
  - Measure layer gaps and type baselines relative to the nearest frame and clear guides by axis.
  - `rulers` · `guides` · `measure` · `baseline`
- **[Pixel preview, grid and rounding](./pixel-grid/SKILL.md)**
  - Distinguish raster preview from the pixel grid and choose whole, half or quarter pixel snapping.
  - `Pixel Grid` · `Pixel Fitting` · `Round to Pixel` · `vector snapping`
- **[Tidy spacing and Smart Distribute handles](./smart-distribute/SKILL.md)**
  - Regularize uneven selections, adjust gaps and swap grid positions without rebuilding rows.
  - `Smart Distribute` · `Tidy` · `Make Grid` · `reorder`
- **[Command Bar and plugin management](./command-plugins/SKILL.md)**
  - Find commands, customize the launcher, update plugins and isolate failures in Safe Mode.
  - `Command Bar` · `plugins` · `Safe Mode` · `shortcuts`

## Layout

- **[Frames, legacy Artboards and clipping](./frames-artboards/SKILL.md)**
  - Choose drawn or wrapped frames, control overflow and resize a viewport independently of its children.
  - `Frames` · `Artboards` · `Clip contents` · `Size to Fit`
- **[Edge pins and fixed or relative sizing](./frame-pins/SKILL.md)**
  - Anchor children, assign automatic pins and isolate position changes from width and height changes.
  - `pinning` · `Auto Pin` · `Fix Size` · `relative sizing`
- **[Stack direction, padding and spacing](./stack-spacing/SKILL.md)**
  - Control Stack Layout flow, overlap and automatic gaps with paired or independent padding.
  - `Stack Layout` · `padding` · `gap` · `Space Between`
- **[Stack sizing, wrap and minimums](./stack-sizing/SKILL.md)**
  - Allocate spare space with Fit, Fill, Fixed and Relative sizing and control when rows wrap.
  - `Hug` · `Fit` · `Fill` · `Fixed` · `Wrap` · `min size`
- **[Legacy Smart Layout in Symbols](./smart-layout/SKILL.md)**
  - Set directional growth, preserve padding across overrides and repair stale instance sizes.
  - `Smart Layout` · `Symbols` · `overrides` · `minimum width`

## Vectors

- **[Vector point types and corner radii](./vector-points/SKILL.md)**
  - Control Bézier handle symmetry, split tangents and round individual straight points.
  - `Mirrored` · `Asymmetric` · `Disconnected` · `Bézier` · `corner radius`
- **[Open paths, Scissors and Join](./path-surgery/SKILL.md)**
  - Remove individual segments, reconnect endpoints and reverse path direction for arrows.
  - `Scissors` · `Open Path` · `Close Path` · `Join` · `Reverse Order`
- **[Editable Boolean shapes and Flatten](./boolean-shapes/SKILL.md)**
  - Choose overlap regions, change operand order and commit combined geometry to paths.
  - `Union` · `Subtract` · `Intersect` · `Difference` · `Flatten`
- **[Outline and alpha mask boundaries](./mask-modes/SKILL.md)**
  - Control hard clipping, gradient fades and which siblings escape a mask.
  - `Outline Mask` · `Alpha Mask` · `Ignore Underlying Mask` · `gradient`
- **[Scale, resize and outline strokes](./scale-outlines/SKILL.md)**
  - Scale borders, corners and shadows with geometry or turn a stroke into an editable filled path.
  - `Scale` · `Outline Stroke` · `Convert to Outlines` · `radius` · `resize`
- **[Transform handles and Rotate Copies](./transform-copies/SKILL.md)**
  - Skew paired corners, isolate one vertex and arrange editable copies around a movable pivot.
  - `Transform` · `skew` · `Rotate Copies` · `rotation`

## Components & Data

- **[Symbol sources, instances and detach scope](./symbol-source/SKILL.md)**
  - Edit one source, nest linked instances and choose which links survive detaching.
  - `Symbols` · `Master` · `Source` · `Instance` · `Detach from Symbol`
- **[Instance overrides and source permissions](./symbol-overrides/SKILL.md)**
  - Swap nested components, text, images and styles and limit which override fields appear.
  - `overrides` · `Text Style` · `Layer Style` · `nested Symbol` · `Data`
- **[Variant properties and conflicts](./component-variants/SKILL.md)**
  - Combine existing sources without losing instances and identify duplicate property combinations.
  - `variants` · `properties` · `conflicts` · `matching layers`
- **[Data feeds, random order and refresh](./data-refresh/SKILL.md)**
  - Populate text and image layers from built-in or local feeds and refresh individual overrides.
  - `Data` · `Refresh Data` · `randomize` · `images` · `TXT`
- **[Linked JSON and nested layer names](./linked-json/SKILL.md)**
  - Bind complete records to groups or instances so related text and images refresh together.
  - `Linked Data` · `JSON` · `layer names` · `Data`

## Libraries

- **[Assets view and component groups](./assets-view/SKILL.md)**
  - Jump between canvas sources and the former Components View, filter by type and group reusable assets.
  - `Components View` · `Assets` · `groups` · `templates`
- **[Local, Workspace and document Libraries](./library-scope/SKILL.md)**
  - Enable shared assets globally or per document and distinguish source editing from unlinking.
  - `Libraries` · `Workspace` · `Document Libraries` · `Unlink`
- **[Selective Library updates and replacements](./library-updates/SKILL.md)**
  - Review incoming changes, defer individual components and swap matching assets across libraries.
  - `Update Components` · `Replace Library` · `swap` · `starred version`
- **[Text and Layer Style synchronization](./shared-styles/SKILL.md)**
  - Publish local edits, discard overrides or keep a layer’s appearance while breaking its style link.
  - `Text Styles` · `Layer Styles` · `Update` · `Reset Overrides` · `Detach`
- **[Color Variables, presets and Tints](./color-tints/SKILL.md)**
  - Link swatches, preserve opacity during replacement and recolor nested components with a solid Tint.
  - `Color Variables` · `global swatches` · `document presets` · `Tint`

## Style & Type

- **[Multiple fills and gradient stops](./fill-stack/SKILL.md)**
  - Layer translucent gradients over image fills and position stops with keyboard increments.
  - `fills` · `gradient` · `image fill` · `opacity`
- **[Border placement, dashes and arrowheads](./border-settings/SKILL.md)**
  - Control stroke extents, custom sides, corner joins and the direction of line endpoints.
  - `Borders` · `Dash` · `Gap` · `Points` · `caps`
- **[Drop shadows, inner shadows and spread](./shadow-layers/SKILL.md)**
  - Separate offset, blur and spread and convert stacked shadows between inner and outer edges.
  - `Shadows` · `Inner Shadows` · `Blur` · `Spread`
- **[Layer, background and progressive blur](./progressive-blur/SKILL.md)**
  - Choose the blurred surface and shape the falloff with linear or radial stops.
  - `Layer Blur` · `Background Blur` · `Progressive Blur` · `Saturation`
- **[Glass optics and surface controls](./glass-effect/SKILL.md)**
  - Tune blur, distortion, edge depth and color fringing independently of glass brightness.
  - `Glass` · `Distortion` · `Depth` · `Chromatic aberration`
- **[Text sizing, baselines and OpenType](./text-sizing/SKILL.md)**
  - Map auto width and height to Fit or Fixed axes and control line metrics and font features.
  - `Auto Width` · `Auto Height` · `Fixed Size` · `OpenType` · `baseline`
- **[Text on Path and glyph outlines](./text-path/SKILL.md)**
  - Snap live type to a shape, release it or edit individual letters as vectors.
  - `Text on Path` · `Convert to Outlines` · `glyphs`

## Prototyping

- **[Links, Hotspots and back navigation](./links-hotspots/SKILL.md)**
  - Choose a visible trigger or invisible hit area and distinguish history from frame order.
  - `Links` · `Hotspots` · `Previous Frame` · `Back` · `Target Artboard`
- **[Smart Animate and layer visibility](./smart-animate/SKILL.md)**
  - Match layers across frames, diagnose dissolves and trigger local visibility changes.
  - `Smart Animate` · `Dissolve` · `Slide` · `Visibility` · `Hover`
- **[Overlay anchors, triggers and dismissal](./overlay-options/SKILL.md)**
  - Position overlays against a screen or trigger and control outside clicks and stacking.
  - `Overlay` · `Backdrop` · `Origin` · `Offset` · `Trigger`
- **[Scroll areas and fixed elements](./scroll-areas/SKILL.md)**
  - Define viewport overflow, nest independent scroll directions and pin layers or Hotspots.
  - `Scroll Area` · `viewport` · `Fix position when scrolling` · `pins`
- **[Start Points and prototype preview](./prototype-preview/SKILL.md)**
  - Launch multiple flows, pin a preview while editing and share a browser player with optional hints.
  - `Start Point` · `Preview` · `Follow Selection` · `sharing`

## Export & Handoff

- **[Export presets, scales and filenames](./export-presets/SKILL.md)**
  - Combine density and target-size exports with prefixes, suffixes and reusable preset sets.
  - `Make Exportable` · `PNG` · `JPG` · `WebP` · `SVG` · `PDF`
- **[Slice bounds, trimming and isolation](./slice-bounds/SKILL.md)**
  - Export a fixed rectangle, exclude unrelated overlaps and preserve or trim transparent margins.
  - `Slice` · `Trim Transparent Pixels` · `Export Group Contents Only` · `Background Color`
- **[Workspace links and handoff access](./workspace-sharing/SKILL.md)**
  - Link to a document, frame or exact canvas position and scope browser review and downloads.
  - `Workspace` · `Share` · `permissions` · `Copy Link`
- **[Comment pins and resolved threads](./comment-threads/SKILL.md)**
  - Anchor feedback to a frame, return to a thread and reopen resolved comments on Mac or web.
  - `comments` · `pins` · `resolve` · `threads`
- **[Version history and starred releases](./version-history/SKILL.md)**
  - Create named checkpoints, retrieve earlier copies and control which versions reach viewers and libraries.
  - `Versions` · `starred version` · `history` · `download`
- **[Web Inspect, assets and design tokens](./inspect-assets/SKILL.md)**
  - Measure nested layers in the browser, copy CSS and download individual assets, ZIP bundles or tokens.
  - `Inspect` · `developer handoff` · `CSS` · `JSON` · `tokens`
