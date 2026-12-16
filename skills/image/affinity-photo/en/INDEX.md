# Affinity Photo 2 Skills Index (English)

Desktop RAW development, layered compositing, live filters, retouching, image stacking and slice export.

## Personas & Studio

- **[Five Personas and Studio presets](./personas-studio/SKILL.md)**
  - Switch toolsets and recall panel layouts independently in each Photo 2 Persona.
  - `Personas` · `Studio Presets` · `Photo` · `Liquify` · `Develop` · `Tone Mapping`
- **[Per-Persona shortcuts and tool cycles](./custom-shortcuts/SKILL.md)**
  - Assign commands by Persona, distinguish shared tool keys from conflicts and move shortcut sets between installations.
  - `Shortcuts` · `Tool cycle` · `Persona` · `UI Element` · `W`
- **[Resize Document, Resize Canvas and resampling](./document-canvas-resize/SKILL.md)**
  - Separate pixel scaling from print DPI and border changes, then choose a resampling kernel.
  - `DPI` · `Lanczos 3` · `Resample` · `Resize Document` · `Resize Canvas` · `Resample off`
- **[Crop ratios, Straighten and recoverable borders](./crop-straighten/SKILL.md)**
  - Recompose without resampling, reveal cropped content or explicitly trim pixels to the canvas.
  - `Crop Tool` · `Straighten` · `Unconstrained` · `Reveal` · `Rasterize & Trim`
- **[Isometric grids and planar selection bounds](./isometric-grid-planes/SKILL.md)**
  - Cycle drawing planes, snap to axes and align transform handles to a chosen plane.
  - `Isometric` · `Grid and Axis` · `Snapping` · `Front` · `Side` · `Top`
- **[Snapshots and alternate futures in History](./snapshots-history/SKILL.md)**
  - Revisit a redo branch, restore a named document state or recover part of it with a brush.
  - `Alternate futures` · `Undo Brush` · `History` · `Cycle future` · `Snapshots`
- **[Embedded files and linked resource updates](./resource-manager/SKILL.md)**
  - Control placement policy, repair missing links and collect external files with Resource Manager.
  - `Linked resources` · `Embed` · `Relink` · `File` · `Resource Manager` · `Update`

## RAW & HDR

- **[Linked and embedded RAW round-trips](./raw-output-round-trip/SKILL.md)**
  - Choose an output on first development and reopen sensor data beneath existing Photo adjustments.
  - `RAW` · `Develop Persona` · `Serif Labs` · `RAW layer (Linked)` · `RAW layer (Embedded)` · `Pixel`
- **[Develop lens corrections, tones and detail](./develop-lens-detail/SKILL.md)**
  - Coordinate lens profiles, clipping warnings, tonal recovery and edge refinement before rendering.
  - `Develop Persona` · `Lens Correction` · `Lens` · `Tones` · `Details`
- **[Develop brush and gradient overlays](./develop-overlays/SKILL.md)**
  - Apply local Basic adjustments with editable painted or graduated coverage.
  - `Develop Persona` · `Overlays` · `Brush` · `Gradient` · `Erase`
- **[32-bit HDR Merge and deghosting](./hdr-merge-deghost/SKILL.md)**
  - Align exposure brackets, compare deghosted and original merges and retain a linear HDR output.
  - `Tone Mapping` · `Deghosting` · `Exposure bracket` · `New HDR Merge` · `Sources`
- **[Tone Mapping compression and local contrast](./tone-mapping/SKILL.md)**
  - Fit extended values into a display range while controlling midtones, local detail and SDR clipping.
  - `Tone Mapping` · `SDR` · `HDR input` · `Tone Compression` · `Local Contrast`
- **[32-bit HDR preview and OpenColorIO transforms](./hdr-ocio-preview/SKILL.md)**
  - Separate display exposure and view transforms from color-space conversions in a floating-point layer stack.
  - `OpenColorIO` · `32-bit Preview` · `HDR` · `Scene linear` · `Display Transform` · `Monitor`

## Selections & Masks

- **[Selection Brush and Flood Select boundaries](./selection-brush-flood/SKILL.md)**
  - Control edge snapping, color tolerance and connectivity when building pixel selections.
  - `Flood Select` · `Tolerance` · `Selection Brush` · `Contiguous` · `Contiguous off`
- **[Object Selection and Select Subject in 2.6](./object-subject-selection/SKILL.md)**
  - Choose the local model for a whole subject or a component and control which disconnected parts join the selection.
  - `Machine Learning` · `Segmentation` · `Saliency` · `Select Subject` · `Object Selection` · `Component`
- **[Refine Edges brushes and output modes](./refine-selection/SKILL.md)**
  - Separate mixed edge pixels, control the transition and choose between a selection, a mask and new-layer outputs.
  - `Refine Edges` · `Feather` · `Mask` · `Foreground` · `Matte` · `Background`
- **[Quick Mask, pixel opacity and vector paths](./quick-vector-masks/SKILL.md)**
  - Paint a temporary selection, retain partial coverage in a mask or use an editable vector silhouette.
  - `Alpha` · `Selection` · `Quick Mask` · `Pixel mask` · `Vector mask`
- **[Composite channels, spare channels and alpha](./channels-spare-alpha/SKILL.md)**
  - Store grayscale coverage, combine it with a pixel selection and route the result into an editable mask.
  - `Alpha` · `Pixel Selection` · `Channels` · `Spare channel` · `New Mask Layer`
- **[Compound masks and live Boolean operations](./compound-masks/SKILL.md)**
  - Combine editable masks with Add, Subtract, Intersect or Xor while retaining each component.
  - `Compound Mask` · `Boolean` · `Add` · `Subtract` · `Intersect` · `Xor`
- **[Live masks for hue, luminosity and frequency](./live-range-masks/SKILL.md)**
  - Isolate a hue interval, a tonal band or a scale of detail with a mask that responds to image changes.
  - `Live masks` · `Frequency` · `Hue Range Mask` · `Luminosity Range Mask` · `Band-pass Mask`

## Layers & Blending

- **[Image layers, pixel layers and off-canvas trimming](./image-rasterize-trim/SKILL.md)**
  - Choose when to convert placed image data into editable pixels and when to discard overflow.
  - `Pixel layer` · `Image layer` · `Image` · `Rasterize` · `Rasterize & Trim`
- **[Clipping and masking drop zones in Layers](./layer-drop-zones/SKILL.md)**
  - Distinguish a child clipped to its parent, a mask controlling the parent and an ordinary reorder.
  - `Clipping` · `Masking` · `Layers` · `Thumbnail` · `Name` · `Gap`
- **[Linked layers and independent attributes](./linked-layer-attributes/SKILL.md)**
  - Share pixel content, transforms or effect parameters selectively across layers.
  - `Links` · `Duplicate Linked` · `Pixel content` · `Transform` · `Layer effect parameters`
- **[Layer states and rule-based queries](./layer-states-queries/SKILL.md)**
  - Recall visibility and effects or evaluate layer names, tags, types and lock status on demand.
  - `States` · `Query` · `Regular expressions` · `Scope` · `Layer name` · `Show`
- **[Blend modes, neutral values and Fill Opacity](./blend-modes-fill-opacity/SKILL.md)**
  - Predict Multiply, Screen and Difference from channel values and adjust the special eight modes with Fill Opacity.
  - `Blend Mode` · `Fill Opacity` · `Hard Mix` · `Multiply` · `Screen` · `Difference`
- **[Blend Ranges and edge coverage](./blend-ranges/SKILL.md)**
  - Control layer visibility using source or underlying tones and control antialiasing separately with Coverage Map.
  - `Blend Ranges` · `Blend Options` · `Source Layer Ranges` · `Underlying Composition Ranges` · `Coverage Map`
- **[Quick FX and multiple layer effect instances](./layer-effects-instances/SKILL.md)**
  - Stack, reorder and independently tune outlines, shadows and overlays on a single layer.
  - `Quick FX` · `Duplicate effect` · `Outline` · `Layer Effects`
- **[Apply Image source and destination equations](./apply-image-equations/SKILL.md)**
  - Blend an external image or another layer onto a pixel target with explicit channel arithmetic.
  - `Apply Image` · `Equations` · `Channels` · `Load Image` · `Destination` · `Red output`

## Adjustments

- **[Scope traces, histogram and fixed samplers](./scopes-info/SKILL.md)**
  - Compare lightness by position, channel balance, hue distribution and numerical readings at fixed points.
  - `Scope` · `Histogram` · `Info` · `Intensity Waveform` · `RGB Parade` · `Vectorscope`
- **[Adjustment presets and built-in masks](./adjustment-masks-presets/SKILL.md)**
  - Separate reusable adjustment settings from the layer position and mask that control their local effect.
  - `Adjustment layers` · `Add Preset` · `Adjustment` · `Mask` · `Opacity`
- **[Curves, Levels and channel endpoints](./curves-levels/SKILL.md)**
  - Set clipping thresholds, remap output limits and place curve nodes directly from sampled pixels.
  - `Picker` · `LAB` · `Levels` · `Curves` · `Alpha`
- **[Haze Removal and Shadows / Highlights ranges](./haze-shadow-recovery/SKILL.md)**
  - Control atmospheric depth separately from tonal recovery and exposure compensation.
  - `Exposure Correction` · `Range` · `Haze Removal` · `Shadows` · `Highlights`
- **[White Balance sampling and Vibrance](./white-balance-vibrance/SKILL.md)**
  - Neutralize a color cast and distinguish selective saturation gain from a uniform increase.
  - `Picker` · `Saturation` · `White Balance` · `Tint` · `Vibrance`
- **[HSL color wheels and HSV response](./hsl-color-wheels/SKILL.md)**
  - Tune several hue families independently and adjust the falloff between adjacent colors.
  - `HSL` · `HSV` · `Color Wheel` · `Master` · `Hue Picker` · `Outer handles`
- **[Selective Color and tonal Color Balance](./selective-color-balance/SKILL.md)**
  - Target a color family by its component amounts or shift opposing colors within a tonal range.
  - `Tonal Range` · `Preserve luminosity` · `Selective Color` · `Relative` · `Color Balance`
- **[Channel Mixer output weights and swaps](./channel-mixer/SKILL.md)**
  - Remix source components into individual outputs, swap red and blue or drive alpha from color.
  - `Channel Mixer` · `RGB` · `Alpha` · `Red output` · `Green output` · `Blue output`
- **[Gradient Map, Split Toning and Recolor](./gradient-map-toning/SKILL.md)**
  - Map brightness to multiple stops, balance two tonal tints or impose one hue across an image.
  - `Color grading` · `Gradient Map` · `Split Toning` · `Recolor`
- **[LUT loading, inference and .cube export](./lut-adjustment-export/SKILL.md)**
  - Apply a color transform, infer it from aligned before and after images or export an adjustment stack as a LUT.
  - `LUT` · `.cube` · `Infer LUT` · `Adjustments` · `Export LUT` · `Load LUT`

## Retouching

- **[Brush spacing, flow and pressure ramps](./brush-dynamics/SKILL.md)**
  - Tune nozzle spacing and pressure response while separating stroke overrides from saved brush settings.
  - `Brushes` · `Jitter` · `Spacing` · `Flow` · `Pressure`
- **[Inpainting, Healing, Patch and Blemish Removal](./inpainting-healing-patch/SKILL.md)**
  - Choose automatic reconstruction, a sampled brush or a transformed patch according to the source control required.
  - `Blemish Removal` · `Retouching` · `Inpainting` · `Healing` · `Patch`
- **[Clone offsets and cross-document Sources](./clone-global-sources/SKILL.md)**
  - Keep a sample aligned, transform its orientation and reuse a global pixel source across documents.
  - `Sources` · `Aligned` · `Scale` · `Clone Brush` · `Add Global Source` · `Global`
- **[Frequency Separation methods and retouch layers](./frequency-separation/SKILL.md)**
  - Split texture from tone using Gaussian, Median or Bilateral filtering and edit each band independently.
  - `Frequency Separation` · `Bilateral` · `Gaussian` · `Low Frequency` · `High Frequency` · `Combined`
- **[Dodge, Burn, Sponge and neutral-gray Soft Light](./dodge-burn-sponge/SKILL.md)**
  - Paint tonal or saturation changes directly or isolate light and shade on a 50% gray layer.
  - `Sponge` · `50% gray` · `Burn` · `Soft Light` · `Dodge`
- **[Liquify meshes, freeze masks and reconstruction](./liquify-mesh/SKILL.md)**
  - Choose a live or applied deformation, protect fixed regions and reuse a saved mesh.
  - `Liquify Persona` · `Live Filters` · `Freeze` · `Push Forward` · `Reconstruct Mesh`
- **[Gaussian Blur, Bilateral Blur and Denoise](./blur-denoise/SKILL.md)**
  - Balance sampling radius, tonal tolerance and independent luminance and color noise reduction.
  - `Denoise` · `Live Filters` · `Input` · `Gaussian Blur` · `Bilateral Blur`
- **[Clarity, Unsharp Mask and High Pass sharpening](./sharpen-high-pass/SKILL.md)**
  - Choose local contrast, thresholded edge sharpening or a neutral-gray detail layer.
  - `Sharpen` · `Threshold` · `Clarity` · `Unsharp Mask` · `High Pass`

## Filters & Merging

- **[Live filter scope, order and masking](./live-filter-scope/SKILL.md)**
  - Restrict a filter to a layer, group or selection and control which earlier effects feed it.
  - `Live Filters` · `Mask` · `Layers` · `Top level` · `Nested` · `Selection`
- **[Lighting sources, bump maps and Vignette](./lighting-vignette/SKILL.md)**
  - Position independent lights, tune reflected highlights and shape edge exposure with live filters.
  - `Lighting` · `Bump map` · `Spot` · `Point` · `Vignette`
- **[Displace map sources and offset methods](./displace-maps/SKILL.md)**
  - Load displacement from a file or lower layers and control its scale, direction and tonal limits.
  - `Displace` · `Distort` · `Sobel` · `Map` · `Negative` · `Positive`
- **[Live Perspective and Mesh Warp control points](./perspective-mesh-warp/SKILL.md)**
  - Rectify a plane, project a layer into a quadrilateral or deform only selected mesh patches.
  - `Distort` · `Live Filters` · `Perspective` · `Destination` · `Mesh Warp`
- **[Perspective planes and 360° live projections](./live-projections/SKILL.md)**
  - Edit a converging surface in a flat view or retouch an equirectangular panorama in projected space.
  - `Live Projection` · `360°` · `Perspective Projection` · `Flat view` · `Equirectangular`
- **[Procedural Texture channels and Equations coordinates](./procedural-texture-equations/SKILL.md)**
  - Write a live channel expression or remap pixel coordinates with a parameterized distortion.
  - `Custom Inputs` · `Cartesian` · `Procedural Texture` · `Equations` · `Wrap`
- **[Symmetry axes and repeating pattern layers](./symmetry-patterns/SKILL.md)**
  - Rotate repeated strokes about a center or transform the source tile of a seamless bitmap repeat.
  - `Paint Brush` · `Tile` · `Symmetry` · `Mirror` · `Pattern layer`
- **[Live Stack Group alignment and operators](./live-stack-operators/SKILL.md)**
  - Reject transient objects, average noise or isolate change across an aligned sequence.
  - `New Stack` · `Live Alignment` · `Outlier` · `Median` · `Mean` · `Range`
- **[Focus Merge and aligned source repair](./focus-merge-sources/SKILL.md)**
  - Combine depth slices and replace focus-transition artifacts from a specific aligned exposure.
  - `Sources` · `Clone Brush` · `Near` · `Far` · `Focus Merge`
- **[Panorama alignment, seam masks and edge fill](./panorama-stitch/SKILL.md)**
  - Correct the source mesh and overlap contributions before cropping or reconstructing transparent borders.
  - `Inpaint Missing Areas` · `Panorama` · `Stitch Panorama` · `Source image mask` · `Crop to Opaque`
- **[Astrophotography frame calibration and background removal](./astrophotography-stack/SKILL.md)**
  - Group light and calibration frames by session, reject outliers and subtract a sampled sky gradient.
  - `Astrophotography` · `Calibration frames` · `Files` · `Sigma clipping` · `Remove Background`

## Macros & Export

- **[Macro recording and interactive parameters](./macro-parameters/SKILL.md)**
  - Resume a recording, expose selected controls at playback and store reusable macro sets.
  - `Macro` · `Library` · `Playback` · `Start recording` · `Settings` · `Add to Library`
- **[Batch Job sizing, formats and applied macros](./batch-job/SKILL.md)**
  - Combine a macro sequence with format-specific dimensions and parallel image processing.
  - `Batch Job` · `Parallel processing` · `Aspect` · `Sources` · `Applied Macros` · `Output`
- **[ICC conversion and CMYK soft proofing](./icc-soft-proof/SKILL.md)**
  - Simulate a print profile, identify out-of-gamut colors and keep the proof simulation out of the final file.
  - `ICC` · `CMYK` · `Rendering Intent` · `Soft Proof` · `Gamut check` · `Export`
- **[PSD Smart Object import and export fidelity](./psd-smart-objects/SKILL.md)**
  - Import supported Smart Objects as embedded documents and choose which PSD properties remain editable.
  - `PSD` · `Compatibility mode` · `Smart Object` · `Preserve accuracy` · `Preserve editability`
- **[Export Persona slices, scales and path components](./export-slices/SKILL.md)**
  - Export layers or visible regions at several scales and keep changed slices synchronized with a folder.
  - `Export Persona` · `Create Slice` · `Continuous` · `Layers` · `Slices` · `Scale suffix`
