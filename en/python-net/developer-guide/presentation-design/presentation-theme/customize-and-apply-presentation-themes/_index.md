---
title: Customize and Apply PowerPoint Themes in Python
linktitle: Customize and Apply Themes
type: docs
weight: 20
url: /python-net/customize-and-apply-presentation-themes/
keywords:
- PowerPoint theme
- presentation theme
- change theme
- apply theme
- external theme
- THMX
- additional palette
- theme font
- background style
- shape style
- theme effect
- Python
- Python via .NET
- Aspose.Slides
description: "Customize PowerPoint colors, fonts, backgrounds, and effects in Python. Copy themes, apply THMX files, and select shape styles with Aspose.Slides for Python via .NET."
---

## **Overview**

Change a shared theme to update all objects that reference its colors, fonts, or styles. To limit a change to one group of slides, choose their master or layout. For a single slide, override just the schemes you want to change. Direct formatting and [local overrides](/slides/python-net/inspect-presentation-themes/#check-for-theme-overrides) can take precedence over shared settings.

## **Change Theme Colors**

Theme-aware fills, lines, and text can refer to a logical color from the [SchemeColor](https://reference.aspose.com/slides/python-net/aspose.slides/schemecolor/) enumeration. When you change the corresponding entry in the theme's [ColorScheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/colorscheme/), all objects that still reference that theme color are resolved against the new value. Objects that use a direct RGB color are not changed by a theme-color update.

The following end-to-end example creates a shape that uses `ACCENT4`, changes the theme's `accent4` color to red, saves the presentation, reopens it, and prints the effective fill color:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 10, 10, 100, 100)
    shape.fill_format.fill_type = slides.FillType.SOLID
    shape.fill_format.solid_fill_color.scheme_color = slides.SchemeColor.ACCENT4

    presentation.master_theme.color_scheme.accent4.color = (255, 0, 0)

    presentation.save("theme-color.pptx", slides.export.SaveFormat.PPTX)

with slides.Presentation("theme-color.pptx") as saved_presentation:
    saved_slide = saved_presentation.slides[0]
    saved_shape = saved_slide.shapes[0]
    effective_fill = saved_shape.fill_format.get_effective()
    print(f"Effective fill color: {effective_fill.solid_fill_color}")
```

Because the rectangle remains linked to `ACCENT4`, its visible color becomes red after the theme is changed. If you replace the scheme color with a direct color on the shape, later changes to `accent4` will no longer affect that fill.

### **Use Colors from the Additional Palette**

PowerPoint derives lighter and darker variants from a theme color by applying color transformations. Aspose.Slides exposes these transformations through [ColorTransformOperation](https://reference.aspose.com/slides/python-net/aspose.slides/colortransformoperation/).

![Main theme colors and lighter and darker colors generated from the additional palette](additional-palette-colors.png)

**1** - Main theme colors.

**2** - Lighter and darker variants produced from the main theme colors.

The following example creates six rectangles based on `ACCENT4`, applies luminance transformations to five of them, and saves the result:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape1 = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 10, 10, 50, 50)
    shape1.fill_format.fill_type = slides.FillType.SOLID
    shape1.fill_format.solid_fill_color.scheme_color = slides.SchemeColor.ACCENT4

    shape2 = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 10, 70, 50, 50)
    shape2.fill_format.fill_type = slides.FillType.SOLID
    shape2.fill_format.solid_fill_color.scheme_color = slides.SchemeColor.ACCENT4
    shape2.fill_format.solid_fill_color.color_transform.add(slides.ColorTransformOperation.MULTIPLY_LUMINANCE, 0.2)
    shape2.fill_format.solid_fill_color.color_transform.add(slides.ColorTransformOperation.ADD_LUMINANCE, 0.8)

    shape3 = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 10, 130, 50, 50)
    shape3.fill_format.fill_type = slides.FillType.SOLID
    shape3.fill_format.solid_fill_color.scheme_color = slides.SchemeColor.ACCENT4
    shape3.fill_format.solid_fill_color.color_transform.add(slides.ColorTransformOperation.MULTIPLY_LUMINANCE, 0.4)
    shape3.fill_format.solid_fill_color.color_transform.add(slides.ColorTransformOperation.ADD_LUMINANCE, 0.6)

    shape4 = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 10, 190, 50, 50)
    shape4.fill_format.fill_type = slides.FillType.SOLID
    shape4.fill_format.solid_fill_color.scheme_color = slides.SchemeColor.ACCENT4
    shape4.fill_format.solid_fill_color.color_transform.add(slides.ColorTransformOperation.MULTIPLY_LUMINANCE, 0.6)
    shape4.fill_format.solid_fill_color.color_transform.add(slides.ColorTransformOperation.ADD_LUMINANCE, 0.4)

    shape5 = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 10, 250, 50, 50)
    shape5.fill_format.fill_type = slides.FillType.SOLID
    shape5.fill_format.solid_fill_color.scheme_color = slides.SchemeColor.ACCENT4
    shape5.fill_format.solid_fill_color.color_transform.add(slides.ColorTransformOperation.MULTIPLY_LUMINANCE, 0.75)

    shape6 = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 10, 310, 50, 50)
    shape6.fill_format.fill_type = slides.FillType.SOLID
    shape6.fill_format.solid_fill_color.scheme_color = slides.SchemeColor.ACCENT4
    shape6.fill_format.solid_fill_color.color_transform.add(slides.ColorTransformOperation.MULTIPLY_LUMINANCE, 0.5)

    presentation.save("theme-color-palette.pptx", slides.export.SaveFormat.PPTX)
```

These variants remain based on the theme color. If `accent4` changes later, the transformed colors are recalculated from the new `accent4` value.

### **Map `SchemeColor` Values to `ColorScheme` Slots**

The [SchemeColor](https://reference.aspose.com/slides/python-net/aspose.slides/schemecolor/) enumeration uses `TEXT1`, `BACKGROUND1`, `TEXT2`, and `BACKGROUND2`, while [ColorScheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/colorscheme/) exposes the same theme slots as `dark1`, `light1`, `dark2`, and `light2`. The mapping is fixed:

* `TEXT1` = `dark1`
* `BACKGROUND1` = `light1`
* `TEXT2` = `dark2`
* `BACKGROUND2` = `light2`

These are alternate names for the same theme slots; they are not values that are dynamically converted from one form to another.

## **Change Theme Fonts**

A theme font scheme contains a major font set for headings and a minor font set for body text. The [FontScheme.major](https://reference.aspose.com/slides/python-net/aspose.slides.theme/fontscheme/major/) and [FontScheme.minor](https://reference.aspose.com/slides/python-net/aspose.slides.theme/fontscheme/minor/) properties expose those sets.

PowerPoint-compatible theme font identifiers can be used in text formatting:

* `+mn-lt` - Body Font Latin (Minor Latin Font)
* `+mj-lt` - Heading Font Latin (Major Latin Font)
* `+mn-ea` - Body Font East Asian (Minor East Asian Font)
* `+mj-ea` - Heading Font East Asian (Major East Asian Font)
* `+mn-cs` - Body Font Complex Script (Minor Complex Script Font)
* `+mj-cs` - Heading Font Complex Script (Major Complex Script Font)

The following example creates one heading that uses the major Latin theme font and one body line that uses the minor Latin theme font. It then changes the theme fonts and saves the result:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    heading = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 40, 40, 500, 60)
    heading.text_frame.text = "Theme heading"
    heading.text_frame.paragraphs[0].portions[0].portion_format.latin_font = slides.FontData("+mj-lt")

    body = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 40, 120, 500, 60)
    body.text_frame.text = "Theme body text"
    body.text_frame.paragraphs[0].portions[0].portion_format.latin_font = slides.FontData("+mn-lt")

    presentation.master_theme.font_scheme.major.latin_font = slides.FontData("Aptos Display")
    presentation.master_theme.font_scheme.minor.latin_font = slides.FontData("Arial")

    presentation.save("theme-fonts.pptx", slides.export.SaveFormat.PPTX)
```

The heading follows the major font and the body text follows the minor font. Text that has an explicit font name instead of a theme identifier will not automatically switch when the theme font scheme changes.

The major and minor font collections can also contain font mappings for individual writing systems, such as Cyrillic, Arabic, Japanese, Georgian, and Thaana. To inspect, add, replace, or remove these mappings, see [Script-Specific Theme Fonts](/slides/python-net/script-specific-font-mappings/).

{{% alert color="success" title="Tip" %}}

For more information about presentation fonts, see [PowerPoint Fonts](/slides/python-net/powerpoint-fonts/).

{{% /alert %}}

### **Select a Theme Font Collection for a Shape**

Set [font_collection_index](https://reference.aspose.com/slides/python-net/aspose.slides/shapestyle/font_collection_index/) on the shape's [ShapeStyle](https://reference.aspose.com/slides/python-net/aspose.slides/shapestyle/) object to [MAJOR or MINOR](https://reference.aspose.com/slides/python-net/aspose.slides/fontcollectionindex/). This selects a font collection for the shape without assigning a font by name or changing the theme's font definitions. An explicit font name on a paragraph or text portion can override the shape's selection.

The example creates two shapes with Latin text and leaves the typeface unspecified in both paragraphs and portions. It reads each shape's effective Latin font with [get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/portionformat/get_effective/), changes the theme fonts, and saves the presentation. It then reopens the file to read the updated fonts. Other writing systems can use different fonts from the same collections.

```python
import aspose.slides as slides


def get_latin_font(shape):
    portion = shape.text_frame.paragraphs[0].portions[0]
    return portion.portion_format.get_effective().latin_font.font_name


with slides.Presentation() as presentation:

    fonts = presentation.master_theme.font_scheme
    fonts.major.latin_font = slides.FontData("Times New Roman")
    fonts.minor.latin_font = slides.FontData("Courier New")

    shapes = presentation.slides[0].shapes

    heading = shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 60, 100, 600, 80)
    heading.add_text_frame("Major theme font")
    heading.shape_style.font_collection_index = slides.FontCollectionIndex.MAJOR

    body = shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 60, 200, 600, 80)
    body.add_text_frame("Minor theme font")
    body.shape_style.font_collection_index = slides.FontCollectionIndex.MINOR

    print(get_latin_font(heading))
    print(get_latin_font(body))

    fonts.major.latin_font = slides.FontData("Arial Black")
    fonts.minor.latin_font = slides.FontData("Georgia")

    presentation.save("ThemeFontCollections.pptx", slides.export.SaveFormat.PPTX)

with slides.Presentation("ThemeFontCollections.pptx") as saved:
    saved_shapes = saved.slides[0].shapes
    print(get_latin_font(saved_shapes[0]))
    print(get_latin_font(saved_shapes[1]))
```

The first two lines show the major and minor Latin fonts before the change. The last two show the updated fonts.

```text
Times New Roman
Courier New
Arial Black
Georgia
```

The same shapes appear in PowerPoint as shown below.

| Before changing the theme fonts | After changing the theme fonts |
| --- | --- |
| ![Major text in Times New Roman and minor text in Courier New](theme-fonts-before.png) | ![Major text in Arial Black and minor text in Georgia](theme-fonts-after.png) |

## **Copy or Apply a Theme**

To apply an external design, use a PowerPoint theme file (`.thmx`). To reuse a design from another presentation, open `source-theme.pptx` and `target.pptx`. Clone the source master and slide to preserve their design, or copy the source schemes to an existing slide or layout in the target.

### **Apply an External Theme to a Master's Dependent Slides**

Use [MasterSlide.apply_external_theme_to_depending_slides](https://reference.aspose.com/slides/python-net/aspose.slides/masterslide/apply_external_theme_to_depending_slides/) when you have a PowerPoint theme file (`.thmx`) and want to restyle every slide that depends on a particular master. Select the master from the [Presentation.masters](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/masters/) collection ([MasterSlideCollection](https://reference.aspose.com/slides/python-net/aspose.slides/masterslidecollection/)), and pass the theme file path to the method.

The method performs the following operations:

1. Creates a new master slide based on the selected master.
1. Applies the external theme to the new master.
1. Assigns the new master to all slides that previously depended on the selected master.
1. Returns the newly created [MasterSlide](https://reference.aspose.com/slides/python-net/aspose.slides/masterslide/).

This example applies `corporate-theme.thmx` to the slides that use the first master in `presentation.pptx`. It prints the new master's name and saves the presentation.

```python
import aspose.slides as slides

with slides.Presentation("presentation.pptx") as presentation:
    selected_master = presentation.masters[0]

    themed_master = selected_master.apply_external_theme_to_depending_slides("corporate-theme.thmx")
    print(f"Created master: {themed_master.name}")

    presentation.save("presentation-with-external-theme.pptx", slides.export.SaveFormat.PPTX)
```

An invalid, corrupted, or unsupported theme can cause [PptxException](https://reference.aspose.com/slides/python-net/aspose.slides/pptxexception/) or one of its format-related subclasses. Validate paths supplied by users, handle file-system access failures, and save the presentation only after the theme has been applied successfully.

Only the slides that depended on the selected master are reassigned. Slides associated with other masters retain their existing masters and themes. Theme-aware colors, fonts, fills, lines, backgrounds, and effects are resolved against the external theme. Directly assigned colors, fonts, fills, and other explicit formatting may remain unchanged. Layout-level and slide-level overrides can also take precedence over values inherited from the new master.

The theme can reference fonts that are not available in the runtime environment. For consistent rendering and export, install the required fonts, provide them through [custom font sources](/slides/python-net/custom-font/), or configure [font substitution](/slides/python-net/font-substitution/).

This is a direct master-level workflow: the method accepts a file path to a `.thmx` file and does not require manually creating slide-level or layout-level theme overrides.

### **Apply Different External Themes in a Multi-Master Presentation**

When the relevant master is not known in advance, obtain it from a representative slide through [Slide.layout_slide](https://reference.aspose.com/slides/python-net/aspose.slides/slide/layout_slide/) and [LayoutSlide.master_slide](https://reference.aspose.com/slides/python-net/aspose.slides/layoutslide/master_slide/). Store the original master references before applying any themes because each call creates another master in the presentation.

Use a file in which slides 1 and 5 have different masters. The example applies `blue-theme.thmx` to the first group and `green-theme.thmx` to the second.

```python
import aspose.slides as slides

with slides.Presentation("multi-master-presentation.pptx") as presentation:
    if len(presentation.slides) < 5:
        print("The presentation does not contain the expected representative slides.")
    else:
        first_group_master = presentation.slides[0].layout_slide.master_slide
        second_group_master = presentation.slides[4].layout_slide.master_slide

        if first_group_master.slide_id == second_group_master.slide_id:
            print("The representative slides use the same master.")
        else:
            first_themed_master = first_group_master.apply_external_theme_to_depending_slides("blue-theme.thmx")
            second_themed_master = second_group_master.apply_external_theme_to_depending_slides("green-theme.thmx")

            print(f"First themed master: {first_themed_master.name}")
            print(f"Second themed master: {second_themed_master.name}")

            presentation.save("multi-master-with-external-themes.pptx", slides.export.SaveFormat.PPTX)
```

The first call affects only slides that depended on `first_group_master`, and the second call affects only slides that depended on `second_group_master`. Slides belonging to any other master are not restyled.

### **Preserve a Source Theme When Moving Slides**

If you want to move a slide to another presentation and preserve its original design, clone the source master into the target presentation with [MasterSlideCollection.add_clone](https://reference.aspose.com/slides/python-net/aspose.slides/masterslidecollection/add_clone/), then clone the slide with [SlideCollection.add_clone](https://reference.aspose.com/slides/python-net/aspose.slides/slidecollection/add_clone/) and the cloned master. This carries the master, its layouts, and the associated theme together.

```python
import aspose.slides as slides

with slides.Presentation("source-theme.pptx") as source:
    with slides.Presentation("target.pptx") as target:
        source_slide = source.slides[0]

        source_master = source_slide.layout_slide.master_slide
        cloned_master = target.masters.add_clone(source_master)
        target.slides.add_clone(source_slide, cloned_master, True)

        target.save("theme-preserved.pptx", slides.export.SaveFormat.PPTX)
```

This is the preferred workflow when the source slide must look the same in the destination. Simply cloning content onto an unrelated destination master can change theme-driven colors, fonts, backgrounds, and effects.

### **Apply Theme Values to an Existing Slide**

If the target slide must stay on its current master and layout, initialize a slide-level override from the source theme. The [OverrideTheme.init_color_scheme_from](https://reference.aspose.com/slides/python-net/aspose.slides.theme/overridetheme/init_color_scheme_from/), [OverrideTheme.init_font_scheme_from](https://reference.aspose.com/slides/python-net/aspose.slides.theme/overridetheme/init_font_scheme_from/), and [OverrideTheme.init_format_scheme_from](https://reference.aspose.com/slides/python-net/aspose.slides.theme/overridetheme/init_format_scheme_from/) methods initialize the three schemes. The example explicitly copies the major and minor fonts and their [script-specific mappings](/slides/python-net/script-specific-font-mappings/) so that the saved override retains the source typefaces.

```python
import aspose.slides as slides

def copy_fonts(source_fonts, target_fonts):
    target_fonts.latin_font = source_fonts.latin_font
    target_fonts.east_asian_font = source_fonts.east_asian_font
    target_fonts.complex_script_font = source_fonts.complex_script_font
    for mapping in source_fonts.get_script_font_map():
        target_fonts.set_script_font(mapping.key, mapping.value)


with slides.Presentation("source-theme.pptx") as source:
    with slides.Presentation("target.pptx") as target:
        target_slide = target.slides[0]

        override_theme = target_slide.theme_manager.override_theme
        override_theme.init_color_scheme_from(source.master_theme.color_scheme)
        override_theme.init_font_scheme_from(source.master_theme.font_scheme)
        override_theme.init_format_scheme_from(source.master_theme.format_scheme)
        copy_fonts(source.master_theme.font_scheme.major, override_theme.font_scheme.major)
        copy_fonts(source.master_theme.font_scheme.minor, override_theme.font_scheme.minor)

        target.save("theme-applied-to-slide.pptx", slides.export.SaveFormat.PPTX)
```

This changes the theme used by that slide without changing the theme inherited by other slides. To remove the local override and return to inherited values, call [OverrideTheme.clear](https://reference.aspose.com/slides/python-net/aspose.slides.theme/overridetheme/clear/).

### **Apply an Additional Color Scheme**

If a template includes alternative palettes, you can reuse one on a single slide. Read [MasterTheme.extra_color_schemes](https://reference.aspose.com/slides/python-net/aspose.slides.theme/mastertheme/extra_color_schemes/) from the slide's master and select a scheme by its [name](https://reference.aspose.com/slides/python-net/aspose.slides.theme/extracolorscheme/name/).

Download [additional_color_schemes.pptx](additional_color_schemes.pptx) and place it in the working directory. Both slides share a master with two additional schemes, `Ocean` and `Sunset`. The example lists the available schemes and applies `Ocean` to the first slide only if exactly one name matches.

```python
import aspose.slides as slides

with slides.Presentation("additional_color_schemes.pptx") as presentation:
    slide = presentation.slides[0]
    schemes = slide.layout_slide.master_slide.theme_manager.override_theme.extra_color_schemes

    if len(schemes) == 0:
        print("The slide master has no additional color schemes.")
    else:
        for scheme in schemes:
            print(scheme.name)

        scheme_name = "Ocean"
        matches = [scheme for scheme in schemes if scheme.name == scheme_name]
        if len(matches) != 1:
            print(f"Expected one scheme named '{scheme_name}', found {len(matches)}.")
        else:
            slide.theme_manager.apply_color_scheme(matches[0])
            presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

[SlideThemeManager.apply_color_scheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/slidethememanager/apply_color_scheme/) creates or updates the slide's color scheme override. The shared master palette, the slide's font and format schemes, and the theme settings of other slides stay unchanged.

In PowerPoint, the first three rectangles change color because their fills reference `ACCENT1`, `ACCENT2`, and `ACCENT3`. The fourth keeps its [explicit RGB fill](/slides/python-net/shape-fills-and-transparency/#copy-colors-while-preserving-theme-references). The second slide still looks like the first slide did before the change.

![First slide before and after applying Ocean. The three theme colors change while the gray RGB fill stays the same.](additional-color-scheme.png)

### **Apply a Theme Override to a Layout**

A slide inherits each theme component from its layout unless the slide overrides that component. To change the layout used by the first slide in `target.pptx`, copy the source schemes and font mappings through the layout's [LayoutSlideThemeManager](https://reference.aspose.com/slides/python-net/aspose.slides.theme/layoutslidethememanager/).

```python
import aspose.slides as slides

def copy_fonts(source_fonts, target_fonts):
    target_fonts.latin_font = source_fonts.latin_font
    target_fonts.east_asian_font = source_fonts.east_asian_font
    target_fonts.complex_script_font = source_fonts.complex_script_font
    for mapping in source_fonts.get_script_font_map():
        target_fonts.set_script_font(mapping.key, mapping.value)


with slides.Presentation("source-theme.pptx") as source:
    with slides.Presentation("target.pptx") as target:
        target_slide = target.slides[0]

        override_theme = target_slide.layout_slide.theme_manager.override_theme
        override_theme.init_color_scheme_from(source.master_theme.color_scheme)
        override_theme.init_font_scheme_from(source.master_theme.font_scheme)
        override_theme.init_format_scheme_from(source.master_theme.format_scheme)
        copy_fonts(source.master_theme.font_scheme.major, override_theme.font_scheme.major)
        copy_fonts(source.master_theme.font_scheme.minor, override_theme.font_scheme.minor)

        target.save("theme-applied-to-layout.pptx", slides.export.SaveFormat.PPTX)
```

Use a master or presentation-level theme when many layouts and slides should share the same base design, a layout override when one layout family needs different styling, and a slide override only for true exceptions. Excessive slide-level overrides make later global theme changes harder to predict.

## **Update Theme Background Styles**

The theme's background fills are stored in [FormatScheme.background_fill_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/formatscheme/background_fill_styles/). PowerPoint can present more background choices in its UI than the number of fill definitions physically stored in this collection because the UI can combine theme fills with theme colors and other style references.

![PowerPoint background style gallery for a presentation theme](presentation-design_8.png)

Before using a background style, inspect the stored collection and the current [Background.style_index](https://reference.aspose.com/slides/python-net/aspose.slides/background/style_index/). `style_index` uses `0` for no themed fill; positive values are theme background-style references. This is different from indexing a Python collection directly, where `[0]` means the first stored item. Do not assume that every presentation contains the same number of background fill styles.

The following example reports the available background fill count, assigns a themed background reference to the first master, and saves the presentation:

```python
import aspose.slides as slides

with slides.Presentation("input.pptx") as presentation:

    background_styles = presentation.master_theme.format_scheme.background_fill_styles
    print(f"Background fill styles: {len(background_styles)}")

    if len(background_styles) == 0:
        raise RuntimeError("The presentation theme does not contain background fill styles.")

    master_slide = presentation.masters[0]
    master_slide.background.type = slides.BackgroundType.THEMED
    master_slide.background.style_index = 1

    presentation.save("theme-background.pptx", slides.export.SaveFormat.PPTX)
```

The visible result depends on the theme entry referenced by the master and on any background overrides at the layout or slide level. If a slide uses its own background, changing only the master background may not change that slide. Use [Background.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/background/get_effective/) when you need to know the final background after inheritance has been applied.

{{% alert color="warning" title="Warning" %}}

Do not treat `style_index` as a zero-based collection index. Also avoid hard-coding a style number from one file and assuming it has the same appearance in another file; theme style definitions are presentation-specific.

{{% /alert %}}

{{% alert color="success" title="Tip" %}}

For direct background formatting and background inheritance, see [Presentation Background](/slides/python-net/presentation-background/).

{{% /alert %}}

## **Update Theme Effects**

A theme format scheme contains separate [FormatScheme.fill_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/formatscheme/fill_styles/), [FormatScheme.line_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/formatscheme/line_styles/), and [FormatScheme.effect_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/formatscheme/effect_styles/) collections. Typical Office themes often contain three principal style entries that correspond visually to subtle, moderate, and intense formatting, but code should inspect each collection instead of assuming a fixed count.

![Subtle, moderate, and intense theme effects applied to the same shape](presentation-design_10.png)

When you access these collections in Python, the collection index is zero-based: `[0]` is the first stored style and `[2]` is the third. A shape's style-reference indexes are a separate concept, exposed through [ShapeStyle](https://reference.aspose.com/slides/python-net/aspose.slides/shapestyle/). Modifying a theme style affects shapes that reference that theme style; shapes with direct formatting may remain unchanged.

Use a presentation named `Subtle_Moderate_Intense.pptx` with shapes that reference the styles shown above. The example checks that the required style entries exist, changes the first line style, changes the third fill style, enables an outer shadow in the third effect style, and saves the result:

```python
import aspose.slides as slides

with slides.Presentation("Subtle_Moderate_Intense.pptx") as presentation:
    format_scheme = presentation.master_theme.format_scheme
    if len(format_scheme.line_styles) < 1 or len(format_scheme.fill_styles) < 3 or len(format_scheme.effect_styles) < 3:
        raise RuntimeError("The theme does not contain the style entries required by this example.")

    format_scheme.line_styles[0].fill_format.fill_type = slides.FillType.SOLID
    format_scheme.line_styles[0].fill_format.solid_fill_color.color = (255, 0, 0)
    format_scheme.fill_styles[2].fill_type = slides.FillType.SOLID
    format_scheme.fill_styles[2].solid_fill_color.color = (34, 139, 34)
    format_scheme.effect_styles[2].effect_format.enable_outer_shadow_effect()
    format_scheme.effect_styles[2].effect_format.outer_shadow_effect.distance = 10

    presentation.save("theme-effects.pptx", slides.export.SaveFormat.PPTX)
```

For shapes that reference these slots, the first theme line style becomes red, the third theme fill style becomes solid forest green, and the third effect style gains an outer shadow with a distance of 10 points. The exact visual result still depends on which style slots each shape references and whether direct formatting overrides the theme.

![Theme effect styles after changing line, fill, and shadow settings](presentation-design_11.png)

## **Select Theme Fill, Line, and Effect Styles for a Shape**

A shape can select its fill, outline, and effects independently through [ShapeStyle.fill_style_index](https://reference.aspose.com/slides/python-net/aspose.slides/shapestyle/fill_style_index/), [ShapeStyle.line_style_index](https://reference.aspose.com/slides/python-net/aspose.slides/shapestyle/line_style_index/), and [ShapeStyle.effect_style_index](https://reference.aspose.com/slides/python-net/aspose.slides/shapestyle/effect_style_index/). Positive style references are one-based, while collection indices are zero-based. For example, `effect_style_index = 2` selects `effect_styles[1]`.

The following example sets up two fill styles (gold and sky blue) and two line styles (dark blue at 6 pt and dark red at 12 pt) in the default theme of a new presentation. The number and content of effect styles vary by theme. The example uses the first two effect styles in the default theme and sets the outer shadow distance in the second style to 20 pt.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    styles = presentation.master_theme.format_scheme
    effects = styles.effect_styles

    gold_fill = styles.fill_styles[0]
    gold_fill.fill_type = slides.FillType.SOLID
    gold_fill.solid_fill_color.preset_color = slides.PresetColor.GOLD
    blue_fill = styles.fill_styles[1]
    blue_fill.fill_type = slides.FillType.SOLID
    blue_fill.solid_fill_color.preset_color = slides.PresetColor.SKY_BLUE

    thin_line = styles.line_styles[0]
    thin_line.fill_format.fill_type = slides.FillType.SOLID
    thin_line.fill_format.solid_fill_color.preset_color = slides.PresetColor.DARK_BLUE
    thin_line.width = 6
    thick_line = styles.line_styles[1]
    thick_line.fill_format.fill_type = slides.FillType.SOLID
    thick_line.fill_format.solid_fill_color.preset_color = slides.PresetColor.DARK_RED
    thick_line.width = 12

    shapes = presentation.slides[0].shapes
    left = shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 205, 200, 130)
    right = shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 420, 205, 200, 130)
    left.shape_style.fill_style_index = 1
    right.shape_style.fill_style_index = 2
    left.shape_style.line_style_index = 1
    right.shape_style.line_style_index = 1
    presentation.save("01-initial.pptx", slides.export.SaveFormat.PPTX)

    right.shape_style.line_style_index = 2
    presentation.save("02-line-changed.pptx", slides.export.SaveFormat.PPTX)

    gold_fill.solid_fill_color.preset_color = slides.PresetColor.SEA_GREEN
    presentation.save("03-theme-changed.pptx", slides.export.SaveFormat.PPTX)

    effects[1].effect_format.enable_outer_shadow_effect()
    effects[1].effect_format.outer_shadow_effect.distance = 20
    left.shape_style.effect_style_index = 1
    right.shape_style.effect_style_index = 2
    presentation.save("04-effects.pptx", slides.export.SaveFormat.PPTX)
```

| Initial styles | Change the right outline | Edit the first theme fill | Apply different effect styles |
|:---:|:---:|:---:|:---:|
| ![Gold and sky-blue rectangles with matching thin dark blue outlines](theme-style-initial.png) | ![The sky-blue rectangle now has a thick dark red outline](theme-style-line-changed.png) | ![The left rectangle is now green and both outlines are unchanged](theme-style-fill-changed.png) | ![PowerPoint shows a short shadow under the left rectangle and a longer shadow under the right rectangle](theme-style-effects.png) |

Selecting a different line style changes only the right rectangle's outline. Editing the first theme fill updates every shape that uses it. Here, only the left rectangle turns green.

On an existing shape, a local fill color, line color, or line width can override that part of the theme style. If changing a style index has no visible effect, check the shape's [fill color](/slides/python-net/shape-fills-and-transparency/#solid-color-fill) and [local line settings](/slides/python-net/format-shape-outlines/#check-whether-line-formatting-is-defined-locally).

Changing the shadow distance in [FormatScheme.effect_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/formatscheme/effect_styles/) changes the theme definition for all shapes that use it. Assigning `effect_style_index` only selects a style for that shape.

Local effects can override theme effects. Setting `effect_style_index` to `0` removes the theme effect reference and leaves locally assigned effects in place. See [Check Effective Shape Effects](/slides/python-net/shape-effect#check-effective-shape-effects).

## **FAQ**

**Does applying an external theme affect every slide in the presentation?**

No. [MasterSlide.apply_external_theme_to_depending_slides](https://reference.aspose.com/slides/python-net/aspose.slides/masterslide/apply_external_theme_to_depending_slides/) reassigns only the slides that depend on the selected master. Slides that use other masters retain their existing themes.

**Can I apply a theme to a single slide without changing the master?**

Yes. Use the slide's [SlideThemeManager](https://reference.aspose.com/slides/python-net/aspose.slides.theme/slidethememanager/) and initialize its override theme. The change remains local to that slide; other slides continue to inherit their existing themes.

**What is the safest way to carry a theme from one presentation to another?**

When moving a slide and preserving its source appearance, clone the source master into the destination and clone the slide with that master using [MasterSlideCollection.add_clone](https://reference.aspose.com/slides/python-net/aspose.slides/masterslidecollection/add_clone/) and [SlideCollection.add_clone](https://reference.aspose.com/slides/python-net/aspose.slides/slidecollection/add_clone/). This keeps the master, layouts, and theme together.
