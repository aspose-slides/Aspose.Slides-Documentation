---
title: Inspect PowerPoint Themes and Overrides in .NET
linktitle: Inspect Themes and Overrides
type: docs
weight: 10
url: /net/inspect-presentation-themes/
keywords:
- PowerPoint theme
- presentation theme
- theme override
- effective theme
- theme font
- scheme color
- solid fill
- slide master
- .NET
- C#
- Aspose.Slides
description: "Inspect PowerPoint themes in C# with Aspose.Slides for .NET. Detect overrides, resolve effective fonts and styles, and identify theme-based solid fills."
---

## **Overview**

To explain why a slide looks different from the rest of a presentation, start with the base theme. Check the slide and its layout for overrides, then read the effective values.

![Theme components: colors, fonts, background styles, and effects](theme-constituents.png)

A theme groups these settings into three schemes.

- The **color scheme** defines the colors for text, backgrounds, accents, and hyperlinks.
- The **font scheme** supplies major fonts for headings and minor fonts for body text.
- The **format scheme** defines fill, line, effect, and background styles.

## **How Slides Inherit a Theme**

The [Presentation.MasterTheme](https://reference.aspose.com/slides/net/aspose.slides/presentation/mastertheme/) property provides the base theme. Each slide uses a layout associated with a [slide master](/slides/net/customize-slide-masters/). A master can [override the base theme](https://reference.aspose.com/slides/net/aspose.slides.theme/masterthememanager/overridetheme/), and a layout or slide can [override individual schemes](https://reference.aspose.com/slides/net/aspose.slides.theme/baseoverridethememanager/overridetheme/).

For example, a slide can define its own color scheme while inheriting fonts and styles from its layout. The combination of inherited and local schemes is the slide's **effective theme**. Direct formatting on a shape can still change its appearance.

To make changes after inspecting the theme, see [Customize and Apply PowerPoint Themes in .NET](/slides/net/customize-and-apply-presentation-themes/).

## **Inspect a Theme**

The [MasterTheme](https://reference.aspose.com/slides/net/aspose.slides.theme/mastertheme/) object exposes the theme's [ColorScheme](https://reference.aspose.com/slides/net/aspose.slides.theme/mastertheme/colorscheme/), [FontScheme](https://reference.aspose.com/slides/net/aspose.slides.theme/mastertheme/fontscheme/), and [FormatScheme](https://reference.aspose.com/slides/net/aspose.slides.theme/mastertheme/formatscheme/). Inspecting these collections before changing them is especially useful when a presentation comes from an external source because the number and content of style entries can vary.

The following example reads the main theme properties and reports how many background, fill, line, and effect styles are stored in the theme:

```csharp
using System;
using Aspose.Slides;

using var presentation = new Presentation("input.pptx");
var theme = presentation.MasterTheme;

Console.WriteLine($"Theme name: {theme.Name}");
Console.WriteLine($"Accent 1: {theme.ColorScheme.Accent1.Color}");
Console.WriteLine($"Major Latin font: {theme.FontScheme.Major.LatinFont.FontName}");
Console.WriteLine($"Minor Latin font: {theme.FontScheme.Minor.LatinFont.FontName}");
Console.WriteLine($"Background fill styles: {theme.FormatScheme.BackgroundFillStyles.Count}");
Console.WriteLine($"Fill styles: {theme.FormatScheme.FillStyles.Count}");
Console.WriteLine($"Line styles: {theme.FormatScheme.LineStyles.Count}");
Console.WriteLine($"Effect styles: {theme.FormatScheme.EffectStyles.Count}");
```

If a file uses multiple masters, do not assume that every slide has the same effective theme. Inspect the master associated with the slide, and use the effective-theme workflow shown later in this article when layout or slide overrides may be present.

## **Check for Theme Overrides**

Use [IsOverrideThemeEnabled](https://reference.aspose.com/slides/net/aspose.slides.theme/ioverridethememanager/isoverridethemeenabled/) to check whether a slide or layout has an active local override. Inspect [OverrideTheme](https://reference.aspose.com/slides/net/aspose.slides.theme/ioverridethememanager/overridetheme/) to see which components it defines.

The following example reports each slide and its layout separately without modifying the presentation. For each scheme, `True` means the component is defined locally.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Theme;

using var presentation = new Presentation("input.pptx");

foreach (var slide in presentation.Slides)
{
    Console.WriteLine($"Slide {slide.SlideNumber}");
    PrintOverride("Slide", slide.ThemeManager);
    PrintOverride("Layout", slide.LayoutSlide.ThemeManager);
}

void PrintOverride(string level, IOverrideThemeManager manager)
{
    var theme = manager.OverrideTheme;

    Console.WriteLine($"  {level}:");
    Console.WriteLine($"    IsOverrideThemeEnabled: {manager.IsOverrideThemeEnabled}");
    Console.WriteLine($"    IsEmpty: {theme.IsEmpty}");
    Console.WriteLine($"    ColorScheme: {theme.ColorScheme != null}");
    Console.WriteLine($"    FontScheme: {theme.FontScheme != null}");
    Console.WriteLine($"    FormatScheme: {theme.FormatScheme != null}");
}
```

When [IsEmpty](https://reference.aspose.com/slides/net/aspose.slides.theme/ioverridetheme/isempty/) returns `true`, the override defines no local theme components. The slide or layout still uses the inherited theme.

An active override can define just one component, such as the font scheme. It may have no visible effect if the local values match the inherited values.

This report shows where theme components are defined. To read the effective theme after Aspose.Slides resolves inheritance and applies overrides, use [CreateThemeEffective](https://reference.aspose.com/slides/net/aspose.slides.theme/baseoverridethememanager/createthemeeffective/).

## **Read Effective Theme Values**

Raw theme objects tell you what is defined at a particular level. Effective values tell you what a slide or shape actually uses after inheritance and local overrides are resolved. For a slide, call [BaseOverrideThemeManager.CreateThemeEffective](https://reference.aspose.com/slides/net/aspose.slides.theme/baseoverridethememanager/createthemeeffective/). For a background, use [Background.GetEffective](https://reference.aspose.com/slides/net/aspose.slides/background/geteffective/), and for a fill, use [FillFormat.GetEffective](https://reference.aspose.com/slides/net/aspose.slides/fillformat/geteffective/).

The following example reads the effective theme, background, and first shape fill from a slide:

```csharp
using System;
using Aspose.Slides;

using var presentation = new Presentation("input.pptx");
var slide = presentation.Slides[0];

var effectiveTheme = slide.ThemeManager.CreateThemeEffective();
var effectiveBackground = slide.Background.GetEffective();

Console.WriteLine($"Effective major Latin font: {effectiveTheme.FontScheme.Major.LatinFont.FontName}");
Console.WriteLine($"Effective minor Latin font: {effectiveTheme.FontScheme.Minor.LatinFont.FontName}");
Console.WriteLine($"Effective background fill type: {effectiveBackground.FillFormat.FillType}");

if (slide.Shapes.Count > 0)
{
    var effectiveFill = slide.Shapes[0].FillFormat.GetEffective();
    Console.WriteLine($"First shape effective fill type: {effectiveFill.FillType}");
    if (effectiveFill.FillType == FillType.Solid)
    {
        Console.WriteLine($"First shape effective fill color: {effectiveFill.SolidFillColor}");
    }
}
```

Use effective data for rendering diagnostics, validation, and comparisons. If you inspect only [Presentation.MasterTheme](https://reference.aspose.com/slides/net/aspose.slides/presentation/mastertheme/), you can miss a master, layout, slide, or shape override that changes the final appearance.

### **Get Effective Fill and Line Styles for a Specific Color**

To compare theme styles without applying them to shapes, call [CreateThemeEffective](https://reference.aspose.com/slides/net/aspose.slides.theme/baseoverridethememanager/createthemeeffective/) on the slide's theme manager. Use the resulting theme's [FormatScheme](https://reference.aspose.com/slides/net/aspose.slides.theme/ithemeeffectivedata/formatscheme/) to call [GetFillStyles](https://reference.aspose.com/slides/net/aspose.slides.theme/iformatschemeeffectivedata/getfillstyles/) and [GetLineStyles](https://reference.aspose.com/slides/net/aspose.slides.theme/iformatschemeeffectivedata/getlinestyles/).

Both methods use `styleColor` to resolve colors that depend on the supplied value. The theme can apply transformations to produce lighter or darker shades. Fixed colors can remain unchanged.

The following example compares the fill and line styles of a new presentation's default theme using red and blue.

```csharp
using System;
using System.Drawing;
using Aspose.Slides;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var theme = slide.ThemeManager.CreateThemeEffective();
var scheme = theme.FormatScheme;

foreach (var styleColor in new[] { Color.Red, Color.Blue })
{
    Console.WriteLine($"Style color: {styleColor.Name}");

    foreach (var fill in scheme.GetFillStyles(styleColor))
    {
        Console.WriteLine($"Fill type: {fill.FillType}");

        if (fill.FillType == FillType.Solid)
            Console.WriteLine($"  Color: {fill.SolidFillColor}");
        else if (fill.FillType == FillType.Gradient)
        {
            foreach (var stop in fill.GradientFormat.GradientStops)
                Console.WriteLine($"  Gradient stop color: {stop.Color}");
        }
    }

    foreach (var line in scheme.GetLineStyles(styleColor))
    {
        var fill = line.FillFormat;
        Console.WriteLine($"Line width: {line.Width} pt, fill type: {fill.FillType}");

        if (fill.FillType == FillType.Solid)
            Console.WriteLine($"  Color: {fill.SolidFillColor}");
        else if (fill.FillType == FillType.Gradient)
        {
            foreach (var stop in fill.GradientFormat.GradientStops)
                Console.WriteLine($"  Gradient stop color: {stop.Color}");
        }
    }
}
```

In the default theme, switching from red to blue changes the solid fill colors, gradient stop colors, and line colors. The line widths stay the same at 0.75, 2, and 3 points. Other themes may produce different results.

These methods inspect effective theme styles without changing the theme or assigning styles to shapes. Local formatting can override those styles. To inspect a shape's final appearance, see [Shape Effective Properties](/slides/net/shape-effective-properties/).

## **Resolve Theme Font References**

When inspecting text, [IFontData.FontName](https://reference.aspose.com/slides/net/aspose.slides/ifontdata/fontname/) can contain a theme reference such as `+mn-lt` instead of a font family name. Call [IFontData.GetFontName](https://reference.aspose.com/slides/net/aspose.slides/ifontdata/getfontname/) with the appropriate [IThemeEffectiveData](https://reference.aspose.com/slides/net/aspose.slides.theme/ithemeeffectivedata/) to resolve that reference. The `+mj` and `+mn` prefixes select the major and minor font sets; the `-lt`, `-ea`, and `-cs` suffixes select their Latin, East Asian, and Complex Script fonts, respectively.

Obtain the effective theme through [IThemeable.CreateThemeEffective](https://reference.aspose.com/slides/net/aspose.slides.theme/ithemeable/createthemeeffective/) on the object whose theme applies to the inspected text. For ordinary text on a slide, use `slide.CreateThemeEffective()` so the context includes that slide's inherited theme and local overrides. When inspecting a layout or master itself, use its own effective theme. Do not assume that the first master's theme applies to every slide.

The following example creates a text portion that explicitly references the minor Latin font. It initializes a slide font scheme through [IOverrideTheme.InitFontSchemeFromInherited](https://reference.aspose.com/slides/net/aspose.slides.theme/ioverridetheme/initfontschemefrominherited/) and sets the major and minor Latin families to `Arial` and `Calibri`, making the result reproducible without an input file.

```csharp
using System;
using Aspose.Slides;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var theme = slide.ThemeManager.OverrideTheme;
theme.InitFontSchemeFromInherited();
theme.FontScheme.Major.LatinFont = new FontData("Arial");
theme.FontScheme.Minor.LatinFont = new FontData("Calibri");

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 400, 60);
shape.TextFrame.Text = "Text using the minor theme font";

var portion = shape.TextFrame.Paragraphs[0].Portions[0];
portion.PortionFormat.LatinFont = new FontData("+mn-lt");

var font = portion.PortionFormat.LatinFont;
var effectiveTheme = slide.CreateThemeEffective();
Console.WriteLine($"{font.FontName} -> {font.GetFontName(effectiveTheme)}");

var explicitFont = new FontData("Verdana");
Console.WriteLine($"{explicitFont.FontName} -> {explicitFont.GetFontName(effectiveTheme)}");
```

The output is `+mn-lt -> Calibri` followed by `Verdana -> Verdana`. The stored reference remains unchanged, while an explicit family name is returned as-is. If the portion used `+mj-lt`, it would resolve to `Arial` in this theme.

Resolving a theme reference identifies the font family specified by the theme. It does not check font availability or determine the font file ultimately used after substitution or glyph fallback during rendering. See [Font Selection Sequence](/slides/net/font-selection-sequence/) and [Font Substitution](/slides/net/font-substitution/) for those separate steps.

## **Determine Whether an Effective Solid Fill Uses a Theme Color**

A fill can be stored directly on an object or inherited from a paragraph, layout, master, theme style, or another formatting level. Call [IFillFormat.GetEffective](https://reference.aspose.com/slides/net/aspose.slides/ifillformat/geteffective/) to resolve that hierarchy into immutable [IFillFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ifillformateffectivedata/). First check [IFillFormatEffectiveData.FillType](https://reference.aspose.com/slides/net/aspose.slides/ifillformateffectivedata/filltype/). Only when it is `FillType.Solid` should you read the solid-fill properties.

For a solid fill, [IFillFormatEffectiveData.SolidFillColor](https://reference.aspose.com/slides/net/aspose.slides/ifillformateffectivedata/solidfillcolor/) returns the final rendered RGB value after inheritance, theme lookup, and color transformations are applied. [IFillFormatEffectiveData.SolidFillSchemeColor](https://reference.aspose.com/slides/net/aspose.slides/ifillformateffectivedata/solidfillschemecolor/) returns the corresponding logical [SchemeColor](https://reference.aspose.com/slides/net/aspose.slides/schemecolor/) slot, such as `Text1` or `Accent6`. A value of `SchemeColor.NotDefined` means that the effective solid fill is not based on a scheme color. In a workflow where fills are either theme colors or direct RGB colors, this value identifies a direct RGB fill.

Do not use the local [IColorFormat.SchemeColor](https://reference.aspose.com/slides/net/aspose.slides/icolorformat/schemecolor/) value alone to classify a fill. For example, a text portion can have no locally defined scheme color, so its local value is `NotDefined`, while its effective fill inherits a theme color and resolves to `Text1` or `Accent6`. Conversely, `SolidFillSchemeColor` tells you which logical theme slot produced the effective color, but it does not tell you whether that slot came from the object, paragraph, layout, master, or another level of the formatting hierarchy.

The following example loads a presentation, audits both shape fills and text-portion fills, prints each final RGB value and associated scheme color, and flags solid fills that will not track theme color changes:

```csharp
using System;
using Aspose.Slides;

using var presentation = new Presentation("input.pptx");

var slideCount = presentation.Slides.Count;
for (var slideIndex = 0; slideIndex < slideCount; slideIndex++)
{
    var slide = presentation.Slides[slideIndex];

    var shapeCount = slide.Shapes.Count;
    for (var shapeIndex = 0; shapeIndex < shapeCount; shapeIndex++)
    {
        var shape = slide.Shapes[shapeIndex];
        var shapeName = $"Slide {slideIndex + 1}, shape {shapeIndex + 1}";
        AuditFill(shapeName, shape.FillFormat);

        if (shape is IAutoShape autoShape)
        {
            var paragraphCount = autoShape.TextFrame.Paragraphs.Count;
            for (var paragraphIndex = 0; paragraphIndex < paragraphCount; paragraphIndex++)
            {
                var paragraph = autoShape.TextFrame.Paragraphs[paragraphIndex];

                var portionCount = paragraph.Portions.Count;
                for (var portionIndex = 0; portionIndex < portionCount; portionIndex++)
                {
                    var portion = paragraph.Portions[portionIndex];
                    var portionName = $"{shapeName}, paragraph {paragraphIndex + 1}, portion {portionIndex + 1}";
                    AuditFill(portionName, portion.PortionFormat.FillFormat);
                }
            }
        }
    }
}

static void AuditFill(string objectName, IFillFormat localFill)
{
    var effectiveFill = localFill.GetEffective();

    if (effectiveFill.FillType != FillType.Solid)
    {
        Console.WriteLine($"{objectName}: fill type = {effectiveFill.FillType}; not a solid fill.");
        return;
    }

    var rgb = effectiveFill.SolidFillColor;
    var effectiveSchemeColor = effectiveFill.SolidFillSchemeColor;
    var localSchemeColor = localFill.SolidFillColor.SchemeColor;

    Console.WriteLine($"{objectName}: RGB = #{rgb.R:X2}{rgb.G:X2}{rgb.B:X2}");
    Console.WriteLine($"{objectName}: local scheme = {localSchemeColor}, effective scheme = {effectiveSchemeColor}");

    if (effectiveSchemeColor == SchemeColor.NotDefined)
    {
        Console.WriteLine($"{objectName}: direct RGB or another non-scheme fill; audit as theme-independent.");
    }
    else
    {
        Console.WriteLine($"{objectName}: theme-dependent through {effectiveSchemeColor}.");
    }
}
```

The `NotDefined` branch provides an audit list of solid fills that will not respond to changes in theme color slots. Review those objects when a presentation must follow a new brand palette. The reported RGB value still shows the current appearance, while the scheme value explains whether that appearance is connected to the theme.

Effective-format objects are snapshots. After changing the presentation theme, a theme override, or any inherited formatting, call `GetEffective` again and read a new `IFillFormatEffectiveData` object before comparing or reporting colors.

## **FAQ**

**How can I see the effective values after inheritance and overrides?**

Use [BaseOverrideThemeManager.CreateThemeEffective](https://reference.aspose.com/slides/net/aspose.slides.theme/baseoverridethememanager/createthemeeffective/) for a slide or layout theme and the corresponding effective-data methods for format objects such as [Background.GetEffective](https://reference.aspose.com/slides/net/aspose.slides/background/geteffective/) and [FillFormat.GetEffective](https://reference.aspose.com/slides/net/aspose.slides/fillformat/geteffective/). These APIs return the resolved values after inheritance and overrides are applied.
