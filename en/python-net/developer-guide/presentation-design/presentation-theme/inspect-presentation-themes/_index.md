---
title: Inspect PowerPoint Themes and Overrides in Python
linktitle: Inspect Themes and Overrides
type: docs
weight: 10
url: /python-net/inspect-presentation-themes/
keywords:
- PowerPoint theme
- presentation theme
- theme override
- effective theme
- theme font
- scheme color
- solid fill
- slide master
- Python
- Python via .NET
- Aspose.Slides
description: "Inspect PowerPoint themes in Python with Aspose.Slides for Python via .NET. Detect overrides, resolve effective fonts and styles, and identify theme-based solid fills."
---

## **Overview**

To explain why a slide looks different from the rest of a presentation, start with the base theme. Check the slide and its layout for overrides, then read the effective values.

![Theme components: colors, fonts, background styles, and effects](theme-constituents.png)

A theme groups these settings into three schemes.

- The **color scheme** defines the colors for text, backgrounds, accents, and hyperlinks.
- The **font scheme** supplies major fonts for headings and minor fonts for body text.
- The **format scheme** defines fill, line, effect, and background styles.

## **How Slides Inherit a Theme**

The [Presentation.master_theme](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/master_theme/) property provides the base theme. Each slide uses a layout associated with a [slide master](/slides/python-net/customize-slide-masters/). A master can [override the base theme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/masterthememanager/override_theme/), and a layout or slide can [override individual schemes](https://reference.aspose.com/slides/python-net/aspose.slides.theme/baseoverridethememanager/override_theme/).

For example, a slide can define its own color scheme while inheriting fonts and styles from its layout. The combination of inherited and local schemes is the slide's **effective theme**. Direct formatting on a shape can still change its appearance.

To make changes after inspecting the theme, see [Customize and Apply PowerPoint Themes in Python](/slides/python-net/customize-and-apply-presentation-themes/).

## **Inspect a Theme**

The [MasterTheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/mastertheme/) object exposes the theme's [color_scheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/mastertheme/color_scheme/), [font_scheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/mastertheme/font_scheme/), and [format_scheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/mastertheme/format_scheme/) properties. Inspecting these collections before changing them is especially useful when a presentation comes from an external source because the number and content of style entries can vary.

The following example reads the main theme properties and reports how many background, fill, line, and effect styles are stored in the theme:

```python
import aspose.slides as slides

with slides.Presentation("input.pptx") as presentation:
    theme = presentation.master_theme

    print(f"Theme name: {theme.name}")
    print(f"Accent 1: {theme.color_scheme.accent1.color}")
    print(f"Major Latin font: {theme.font_scheme.major.latin_font.font_name}")
    print(f"Minor Latin font: {theme.font_scheme.minor.latin_font.font_name}")
    print(f"Background fill styles: {len(theme.format_scheme.background_fill_styles)}")
    print(f"Fill styles: {len(theme.format_scheme.fill_styles)}")
    print(f"Line styles: {len(theme.format_scheme.line_styles)}")
    print(f"Effect styles: {len(theme.format_scheme.effect_styles)}")
```

If a file uses multiple masters, do not assume that every slide has the same effective theme. Inspect the master associated with the slide, and use the effective-theme workflow shown later in this article when layout or slide overrides may be present.

## **Check for Theme Overrides**

Use [BaseOverrideThemeManager.is_override_theme_enabled](https://reference.aspose.com/slides/python-net/aspose.slides.theme/baseoverridethememanager/is_override_theme_enabled/) to check whether a slide or layout has an active local override. Inspect [BaseOverrideThemeManager.override_theme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/baseoverridethememanager/override_theme/) to see which components it defines.

The following example reports each slide and its layout separately without modifying the presentation. For each scheme, `True` means the component is defined locally.

```python
import aspose.slides as slides


def print_override(level, manager):
    theme = manager.override_theme

    print(f"  {level}:")
    print(f"    is_override_theme_enabled: {manager.is_override_theme_enabled}")
    print(f"    is_empty: {theme.is_empty}")
    print(f"    color_scheme: {theme.color_scheme is not None}")
    print(f"    font_scheme: {theme.font_scheme is not None}")
    print(f"    format_scheme: {theme.format_scheme is not None}")


with slides.Presentation("presentation.pptx") as presentation:
    for slide in presentation.slides:
        print(f"Slide {slide.slide_number}")
        print_override("Slide", slide.theme_manager)
        print_override("Layout", slide.layout_slide.theme_manager)
```

When [OverrideTheme.is_empty](https://reference.aspose.com/slides/python-net/aspose.slides.theme/overridetheme/is_empty/) returns `True`, the override defines no local theme components. The slide or layout still uses the inherited theme.

An active override can define just one component, such as the font scheme. It may have no visible effect if the local values match the inherited values.

This report shows where theme components are defined. To read the effective theme after Aspose.Slides resolves inheritance and applies overrides, use [BaseOverrideThemeManager.create_theme_effective](https://reference.aspose.com/slides/python-net/aspose.slides.theme/baseoverridethememanager/create_theme_effective/).

## **Read Effective Theme Values**

Raw theme objects tell you what is defined at a particular level. Effective values tell you what a slide or shape actually uses after inheritance and local overrides are resolved. For a slide, call [BaseOverrideThemeManager.create_theme_effective](https://reference.aspose.com/slides/python-net/aspose.slides.theme/baseoverridethememanager/create_theme_effective/). For a background, use [Background.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/background/get_effective/), and for a fill, use [FillFormat.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/fillformat/get_effective/).

The following example reads the effective theme, background, and first shape fill from a slide:

```python
import aspose.slides as slides

with slides.Presentation("input.pptx") as presentation:
    slide = presentation.slides[0]

    effective_theme = slide.theme_manager.create_theme_effective()
    effective_background = slide.background.get_effective()

    print(f"Effective major Latin font: {effective_theme.font_scheme.major.latin_font.font_name}")
    print(f"Effective minor Latin font: {effective_theme.font_scheme.minor.latin_font.font_name}")
    print(f"Effective background fill type: {effective_background.fill_format.fill_type}")

    if len(slide.shapes) > 0:
        effective_fill = slide.shapes[0].fill_format.get_effective()
        print(f"First shape effective fill type: {effective_fill.fill_type}")
        if effective_fill.fill_type == slides.FillType.SOLID:
            print(f"First shape effective fill color: {effective_fill.solid_fill_color}")
```

Use effective data for rendering diagnostics, validation, and comparisons. If you inspect only [Presentation.master_theme](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/master_theme/), you can miss a master, layout, slide, or shape override that changes the final appearance.

### **Get Effective Fill and Line Styles for a Specific Color**

To compare theme styles without applying them to shapes, call [create_theme_effective](https://reference.aspose.com/slides/python-net/aspose.slides.theme/baseoverridethememanager/create_theme_effective/) on the slide's theme manager. Use the resulting theme's [format_scheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/ithemeeffectivedata/format_scheme/) to call [get_fill_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/iformatschemeeffectivedata/get_fill_styles/) and [get_line_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/iformatschemeeffectivedata/get_line_styles/).

Both methods use `style_color` to resolve colors that depend on the supplied value. The theme can apply transformations to produce lighter or darker shades. Fixed colors can remain unchanged.

The following example compares the fill and line styles of a new presentation's default theme using red and blue.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    theme = slide.theme_manager.create_theme_effective()
    scheme = theme.format_scheme

    color_type = type(presentation.master_theme.color_scheme.accent1.color)
    for style_color in (color_type.red, color_type.blue):
        print(f"Style color: {style_color.name}")

        for fill in scheme.get_fill_styles(style_color):
            print(f"Fill type: {fill.fill_type}")

            if fill.fill_type == slides.FillType.SOLID:
                print(f"  Color: {fill.solid_fill_color}")
            elif fill.fill_type == slides.FillType.GRADIENT:
                for stop in fill.gradient_format.gradient_stops:
                    print(f"  Gradient stop color: {stop.color}")

        for line in scheme.get_line_styles(style_color):
            fill = line.fill_format
            print(f"Line width: {line.width} pt, fill type: {fill.fill_type}")

            if fill.fill_type == slides.FillType.SOLID:
                print(f"  Color: {fill.solid_fill_color}")
            elif fill.fill_type == slides.FillType.GRADIENT:
                for stop in fill.gradient_format.gradient_stops:
                    print(f"  Gradient stop color: {stop.color}")
```

In the default theme, switching from red to blue changes the solid fill colors, gradient stop colors, and line colors. The line widths stay the same at 0.75, 2, and 3 points. Other themes may produce different results.

These methods inspect effective theme styles without changing the theme or assigning styles to shapes. Local formatting can override those styles. To inspect a shape's final appearance, see [Shape Effective Properties](/slides/python-net/shape-effective-properties/).

## **Resolve Theme Font References**

When inspecting text, [FontData.font_name](https://reference.aspose.com/slides/python-net/aspose.slides/fontdata/font_name/) can contain a theme reference such as `+mn-lt` instead of a font family name. Call [FontData.get_font_name](https://reference.aspose.com/slides/python-net/aspose.slides/fontdata/get_font_name/) with the appropriate [IThemeEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides.theme/ithemeeffectivedata/) to resolve that reference. The `+mj` and `+mn` prefixes select the major and minor font sets; the `-lt`, `-ea`, and `-cs` suffixes select their Latin, East Asian, and Complex Script fonts, respectively.

Obtain the effective theme through [Slide.create_theme_effective](https://reference.aspose.com/slides/python-net/aspose.slides/slide/create_theme_effective/) on the object whose theme applies to the inspected text. For ordinary text on a slide, use `slide.create_theme_effective` so the context includes that slide's inherited theme and local overrides. When inspecting a layout or master itself, use its own effective theme. Do not assume that the first master's theme applies to every slide.

The following example creates a text portion that explicitly references the minor Latin font. It initializes a slide font scheme through [OverrideTheme.init_font_scheme_from_inherited](https://reference.aspose.com/slides/python-net/aspose.slides.theme/overridetheme/init_font_scheme_from_inherited/) and sets the major and minor Latin families to `Arial` and `Calibri`, making the result reproducible without an input file.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    theme = slide.theme_manager.override_theme
    theme.init_font_scheme_from_inherited()
    theme.font_scheme.major.latin_font = slides.FontData("Arial")
    theme.font_scheme.minor.latin_font = slides.FontData("Calibri")

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 400, 60)
    shape.text_frame.text = "Text using the minor theme font"

    portion = shape.text_frame.paragraphs[0].portions[0]
    portion.portion_format.latin_font = slides.FontData("+mn-lt")

    font = portion.portion_format.latin_font
    effective_theme = slide.create_theme_effective()
    print(f"{font.font_name} -> {font.get_font_name(effective_theme)}")

    explicit_font = slides.FontData("Verdana")
    print(f"{explicit_font.font_name} -> {explicit_font.get_font_name(effective_theme)}")
```

The output is `+mn-lt -> Calibri` followed by `Verdana -> Verdana`. The stored reference remains unchanged, while an explicit family name is returned as-is. If the portion used `+mj-lt`, it would resolve to `Arial` in this theme.

Resolving a theme reference identifies the font family specified by the theme. It does not check font availability or determine the font file ultimately used after substitution or glyph fallback during rendering. See [Font Selection Sequence](/slides/python-net/font-selection-sequence/) and [Font Substitution](/slides/python-net/font-substitution/) for those separate steps.

## **Determine Whether an Effective Solid Fill Uses a Theme Color**

A fill can be stored directly on an object or inherited from a paragraph, layout, master, theme style, or another formatting level. Call [FillFormat.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/fillformat/get_effective/) to resolve that hierarchy into immutable [IFillFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ifillformateffectivedata/). First check [IFillFormatEffectiveData.fill_type](https://reference.aspose.com/slides/python-net/aspose.slides/ifillformateffectivedata/fill_type/). Only when it is `FillType.SOLID` should you read the solid-fill properties.

For a solid fill, [IFillFormatEffectiveData.solid_fill_color](https://reference.aspose.com/slides/python-net/aspose.slides/ifillformateffectivedata/solid_fill_color/) returns the final rendered RGB value after inheritance, theme lookup, and color transformations are applied. [IFillFormatEffectiveData.solid_fill_scheme_color](https://reference.aspose.com/slides/python-net/aspose.slides/ifillformateffectivedata/solid_fill_scheme_color/) returns the corresponding logical [SchemeColor](https://reference.aspose.com/slides/python-net/aspose.slides/schemecolor/) slot, such as `TEXT1` or `ACCENT6`. A value of `SchemeColor.NOT_DEFINED` means that the effective solid fill is not based on a scheme color. In a workflow where fills are either theme colors or direct RGB colors, this value identifies a direct RGB fill.

Do not use the local [ColorFormat.scheme_color](https://reference.aspose.com/slides/python-net/aspose.slides/colorformat/scheme_color/) value alone to classify a fill. For example, a text portion can have no locally defined scheme color, so its local value is `NOT_DEFINED`, while its effective fill inherits a theme color and resolves to `TEXT1` or `ACCENT6`. Conversely, `solid_fill_scheme_color` tells you which logical theme slot produced the effective color, but it does not tell you whether that slot came from the object, paragraph, layout, master, or another level of the formatting hierarchy.

The following example loads a presentation, audits both shape fills and text-portion fills, prints each final RGB value and associated scheme color, and flags solid fills that will not track theme color changes:

```python
import aspose.slides as slides


def audit_fill(object_name, local_fill):
    effective_fill = local_fill.get_effective()

    if effective_fill.fill_type != slides.FillType.SOLID:
        print(f"{object_name}: fill type = {effective_fill.fill_type}; not a solid fill.")
        return

    rgb = effective_fill.solid_fill_color
    effective_scheme_color = effective_fill.solid_fill_scheme_color
    local_scheme_color = local_fill.solid_fill_color.scheme_color

    print(f"{object_name}: RGB = #{rgb.r:02X}{rgb.g:02X}{rgb.b:02X}")
    print(f"{object_name}: local scheme = {local_scheme_color}, effective scheme = {effective_scheme_color}")

    if effective_scheme_color == slides.SchemeColor.NOT_DEFINED:
        print(f"{object_name}: direct RGB or another non-scheme fill; audit as theme-independent.")
    else:
        print(f"{object_name}: theme-dependent through {effective_scheme_color}.")


with slides.Presentation("input.pptx") as presentation:
    for slide_index, slide in enumerate(presentation.slides):
        for shape_index, shape in enumerate(slide.shapes):
            shape_name = f"Slide {slide_index + 1}, shape {shape_index + 1}"
            audit_fill(shape_name, shape.fill_format)

            if isinstance(shape, slides.AutoShape):
                for paragraph_index, paragraph in enumerate(shape.text_frame.paragraphs):
                    for portion_index, portion in enumerate(paragraph.portions):
                        portion_name = f"{shape_name}, paragraph {paragraph_index + 1}, portion {portion_index + 1}"
                        audit_fill(portion_name, portion.portion_format.fill_format)
```

The `NOT_DEFINED` branch provides an audit list of solid fills that will not respond to changes in theme color slots. Review those objects when a presentation must follow a new brand palette. The reported RGB value still shows the current appearance, while the scheme value explains whether that appearance is connected to the theme.

Effective-format objects are snapshots. After changing the presentation theme, a theme override, or any inherited formatting, call `get_effective` again and read a new `IFillFormatEffectiveData` object before comparing or reporting colors.

## **FAQ**

**How can I see the effective values after inheritance and overrides?**

Use [BaseOverrideThemeManager.create_theme_effective](https://reference.aspose.com/slides/python-net/aspose.slides.theme/baseoverridethememanager/create_theme_effective/) for a slide or layout theme and the corresponding effective-data methods for format objects such as [Background.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/background/get_effective/) and [FillFormat.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/fillformat/get_effective/). These APIs return the resolved values after inheritance and overrides are applied.
