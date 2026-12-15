---
title: Customize and Apply PowerPoint Themes on Android
linktitle: Customize and Apply Themes
type: docs
weight: 20
url: /androidjava/customize-and-apply-presentation-themes/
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
- Android
- Java
- Aspose.Slides
description: "Customize PowerPoint colors, fonts, backgrounds, and effects on Android. Copy themes, apply THMX files, and select shape styles with Aspose.Slides for Android via Java."
---

## **Overview**

Change a shared theme to update all objects that reference its colors, fonts, or styles. To limit a change to one group of slides, choose their master or layout. For a single slide, override just the schemes you want to change. Direct formatting and [local overrides](/slides/androidjava/inspect-presentation-themes/#check-for-theme-overrides) can take precedence over shared settings.

## **Change Theme Colors**

Theme-aware fills, lines, and text can refer to a logical color from the [SchemeColor](https://reference.aspose.com/slides/androidjava/com.aspose.slides/schemecolor/) enumeration. When you change the corresponding entry in the theme's [IColorScheme](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icolorscheme/), all objects that still reference that theme color are resolved against the new value. Objects that use a direct RGB color are not changed by a theme-color update.

The following end-to-end example creates a shape that uses `Accent4`, changes the theme's `Accent4` color to red, saves the presentation, reopens it, and prints the effective fill color:

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 10, 10, 100, 100);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setSchemeColor(SchemeColor.Accent4);

    presentation.getMasterTheme().getColorScheme().getAccent4().setColor(Color.RED);

    presentation.save("theme-color.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

Presentation savedPresentation = new Presentation("theme-color.pptx");
try {
    ISlide savedSlide = savedPresentation.getSlides().get_Item(0);

    IShape savedShape = savedSlide.getShapes().get_Item(0);
    IFillFormatEffectiveData effectiveFill = savedShape.getFillFormat().getEffective();
    int effectiveColor = effectiveFill.getSolidFillColor();
    System.out.println(String.format("Effective fill color: Color [A=%d, R=%d, G=%d, B=%d]", Color.alpha(effectiveColor), Color.red(effectiveColor), Color.green(effectiveColor), Color.blue(effectiveColor)));
} finally {
    savedPresentation.dispose();
}
```

Because the rectangle remains linked to `Accent4`, its visible color becomes red after the theme is changed. If you replace the scheme color with a direct color on the shape, later changes to `Accent4` will no longer affect that fill.

### **Use Colors from the Additional Palette**

PowerPoint derives lighter and darker variants from a theme color by applying color transformations. Aspose.Slides exposes these transformations through [ColorTransformOperation](https://reference.aspose.com/slides/androidjava/com.aspose.slides/colortransformoperation/).

![Main theme colors and lighter and darker colors generated from the additional palette](additional-palette-colors.png)

**1** - Main theme colors.

**2** - Lighter and darker variants produced from the main theme colors.

The following example creates six rectangles based on `Accent4`, applies luminance transformations to five of them, and saves the result:

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape1 = slide.getShapes().addAutoShape(ShapeType.Rectangle, 10, 10, 50, 50);
    shape1.getFillFormat().setFillType(FillType.Solid);
    shape1.getFillFormat().getSolidFillColor().setSchemeColor(SchemeColor.Accent4);

    IShape shape2 = slide.getShapes().addAutoShape(ShapeType.Rectangle, 10, 70, 50, 50);
    shape2.getFillFormat().setFillType(FillType.Solid);
    shape2.getFillFormat().getSolidFillColor().setSchemeColor(SchemeColor.Accent4);
    shape2.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.MultiplyLuminance, 0.2f);
    shape2.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.AddLuminance, 0.8f);

    IShape shape3 = slide.getShapes().addAutoShape(ShapeType.Rectangle, 10, 130, 50, 50);
    shape3.getFillFormat().setFillType(FillType.Solid);
    shape3.getFillFormat().getSolidFillColor().setSchemeColor(SchemeColor.Accent4);
    shape3.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.MultiplyLuminance, 0.4f);
    shape3.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.AddLuminance, 0.6f);

    IShape shape4 = slide.getShapes().addAutoShape(ShapeType.Rectangle, 10, 190, 50, 50);
    shape4.getFillFormat().setFillType(FillType.Solid);
    shape4.getFillFormat().getSolidFillColor().setSchemeColor(SchemeColor.Accent4);
    shape4.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.MultiplyLuminance, 0.6f);
    shape4.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.AddLuminance, 0.4f);

    IShape shape5 = slide.getShapes().addAutoShape(ShapeType.Rectangle, 10, 250, 50, 50);
    shape5.getFillFormat().setFillType(FillType.Solid);
    shape5.getFillFormat().getSolidFillColor().setSchemeColor(SchemeColor.Accent4);
    shape5.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.MultiplyLuminance, 0.75f);

    IShape shape6 = slide.getShapes().addAutoShape(ShapeType.Rectangle, 10, 310, 50, 50);
    shape6.getFillFormat().setFillType(FillType.Solid);
    shape6.getFillFormat().getSolidFillColor().setSchemeColor(SchemeColor.Accent4);
    shape6.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.MultiplyLuminance, 0.5f);

    presentation.save("theme-color-palette.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

These variants remain based on the theme color. If `Accent4` changes later, the transformed colors are recalculated from the new `Accent4` value.

### **Map `SchemeColor` Values to `IColorScheme` Slots**

The [SchemeColor](https://reference.aspose.com/slides/androidjava/com.aspose.slides/schemecolor/) enumeration uses `Text1`, `Background1`, `Text2`, and `Background2`, while [IColorScheme](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icolorscheme/) exposes the same theme slots as `Dark1`, `Light1`, `Dark2`, and `Light2`. The mapping is fixed:

* `Text1` = `Dark1`
* `Background1` = `Light1`
* `Text2` = `Dark2`
* `Background2` = `Light2`

These are alternate names for the same theme slots; they are not values that are dynamically converted from one form to another.

## **Change Theme Fonts**

A theme font scheme contains a major font set for headings and a minor font set for body text. The [IFontScheme.getMajor](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ifontscheme/#getMajor--) and [IFontScheme.getMinor](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ifontscheme/#getMinor--) methods expose those sets.

PowerPoint-compatible theme font identifiers can be used in text formatting:

* `+mn-lt` - Body Font Latin (Minor Latin Font)
* `+mj-lt` - Heading Font Latin (Major Latin Font)
* `+mn-ea` - Body Font East Asian (Minor East Asian Font)
* `+mj-ea` - Heading Font East Asian (Major East Asian Font)
* `+mn-cs` - Body Font Complex Script (Minor Complex Script Font)
* `+mj-cs` - Heading Font Complex Script (Major Complex Script Font)

The following example creates one heading that uses the major Latin theme font and one body line that uses the minor Latin theme font. It then changes the theme fonts and saves the result:

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape heading = slide.getShapes().addAutoShape(ShapeType.Rectangle, 40, 40, 500, 60);
    heading.getTextFrame().setText("Theme heading");
    heading.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0).getPortionFormat().setLatinFont(new FontData("+mj-lt"));

    IAutoShape body = slide.getShapes().addAutoShape(ShapeType.Rectangle, 40, 120, 500, 60);
    body.getTextFrame().setText("Theme body text");
    body.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0).getPortionFormat().setLatinFont(new FontData("+mn-lt"));

    presentation.getMasterTheme().getFontScheme().getMajor().setLatinFont(new FontData("Aptos Display"));
    presentation.getMasterTheme().getFontScheme().getMinor().setLatinFont(new FontData("Arial"));

    presentation.save("theme-fonts.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

The heading follows the major font and the body text follows the minor font. Text that has an explicit font name instead of a theme identifier will not automatically switch when the theme font scheme changes.

The major and minor font collections can also contain font mappings for individual writing systems, such as Cyrillic, Arabic, Japanese, Georgian, and Thaana. To inspect, add, replace, or remove these mappings, see [Script-Specific Theme Fonts](/slides/androidjava/script-specific-font-mappings/).

{{% alert color="success" title="Tip" %}}

For more information about presentation fonts, see [PowerPoint Fonts](/slides/androidjava/powerpoint-fonts/).

{{% /alert %}}

### **Select a Theme Font Collection for a Shape**

Call [setFontCollectionIndex](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapestyle/#setFontCollectionIndex-byte-) on the shape's [IShapeStyle](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapestyle/) object with [Major or Minor](https://reference.aspose.com/slides/androidjava/com.aspose.slides/fontcollectionindex/). This selects a font collection for the shape without assigning a font by name or changing the theme's font definitions. An explicit font name on a paragraph or text portion can override the shape's selection.

The example creates two shapes with Latin text and leaves the typeface unspecified in both paragraphs and portions. It reads each shape's effective Latin font with [getEffective](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iportionformat/#getEffective--), changes the theme fonts, and saves the presentation. It then reopens the file to read the updated fonts. Other writing systems can use different fonts from the same collections.

```java
import com.aspose.slides.*;
import java.util.function.Function;

Function<IAutoShape, String> getLatinFont = shape -> {
    IPortion portion = shape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0);
    return portion.getPortionFormat().getEffective().getLatinFont().getFontName();
};

Presentation presentation = new Presentation();
try {
    IFontScheme fonts = presentation.getMasterTheme().getFontScheme();
    fonts.getMajor().setLatinFont(new FontData("Times New Roman"));
    fonts.getMinor().setLatinFont(new FontData("Courier New"));

    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    IAutoShape heading = shapes.addAutoShape(ShapeType.Rectangle, 60, 100, 600, 80);
    heading.addTextFrame("Major theme font");
    heading.getShapeStyle().setFontCollectionIndex(FontCollectionIndex.Major);

    IAutoShape body = shapes.addAutoShape(ShapeType.Rectangle, 60, 200, 600, 80);
    body.addTextFrame("Minor theme font");
    body.getShapeStyle().setFontCollectionIndex(FontCollectionIndex.Minor);

    System.out.println(getLatinFont.apply(heading));
    System.out.println(getLatinFont.apply(body));

    fonts.getMajor().setLatinFont(new FontData("Arial Black"));
    fonts.getMinor().setLatinFont(new FontData("Georgia"));

    presentation.save("ThemeFontCollections.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

Presentation saved = new Presentation("ThemeFontCollections.pptx");
try {
    IShapeCollection savedShapes = saved.getSlides().get_Item(0).getShapes();
    System.out.println(getLatinFont.apply((IAutoShape) savedShapes.get_Item(0)));
    System.out.println(getLatinFont.apply((IAutoShape) savedShapes.get_Item(1)));
} finally {
    saved.dispose();
}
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

Use [IMasterSlide.applyExternalThemeToDependingSlides](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imasterslide/#applyExternalThemeToDependingSlides-java.lang.String-) when you have a PowerPoint theme file (`.thmx`) and want to restyle every slide that depends on a particular master. Select the master from the [Presentation.getMasters](https://reference.aspose.com/slides/androidjava/com.aspose.slides/presentation/#getMasters--) collection, which implements [IMasterSlideCollection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imasterslidecollection/), and pass the theme file path to the method.

The method performs the following operations:

1. Creates a new master slide based on the selected master.
1. Applies the external theme to the new master.
1. Assigns the new master to all slides that previously depended on the selected master.
1. Returns the newly created [IMasterSlide](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imasterslide/).

This example applies `corporate-theme.thmx` to the slides that use the first master in `presentation.pptx`. It prints the new master's name and saves the presentation.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("presentation.pptx");
try {
    IMasterSlide selectedMaster = presentation.getMasters().get_Item(0);
    IMasterSlide themedMaster = selectedMaster.applyExternalThemeToDependingSlides("corporate-theme.thmx");

    System.out.println("Created master: " + themedMaster.getName());

    presentation.save("presentation-with-external-theme.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

An invalid, corrupted, or unsupported theme can cause [PptxReadException](https://reference.aspose.com/slides/androidjava/com.aspose.slides/pptxreadexception/). Validate paths supplied by users, handle file-system access failures, and save the presentation only after the theme has been applied successfully.

Only the slides that depended on the selected master are reassigned. Slides associated with other masters retain their existing masters and themes. Theme-aware colors, fonts, fills, lines, backgrounds, and effects are resolved against the external theme. Directly assigned colors, fonts, fills, and other explicit formatting may remain unchanged. Layout-level and slide-level overrides can also take precedence over values inherited from the new master.

The theme can reference fonts that are not available in the runtime environment. For consistent rendering and export, install the required fonts, provide them through [custom font sources](/slides/androidjava/custom-font/), or configure [font substitution](/slides/androidjava/font-substitution/).

This is a direct master-level workflow: the method accepts a file path to a `.thmx` file and does not require manually creating slide-level or layout-level theme overrides.

### **Apply Different External Themes in a Multi-Master Presentation**

When the relevant master is not known in advance, obtain it from a representative slide through [ISlide.getLayoutSlide](https://reference.aspose.com/slides/androidjava/com.aspose.slides/islide/#getLayoutSlide--) and [ILayoutSlide.getMasterSlide](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilayoutslide/#getMasterSlide--). Store the original master references before applying any themes because each call creates another master in the presentation.

Use a file in which slides 1 and 5 have different masters. The example applies `blue-theme.thmx` to the first group and `green-theme.thmx` to the second.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("multi-master-presentation.pptx");
try {
    if (presentation.getSlides().size() < 5) {
        System.out.println("The presentation does not contain the expected representative slides.");
    } else {
        IMasterSlide firstGroupMaster = presentation.getSlides().get_Item(0).getLayoutSlide().getMasterSlide();
        IMasterSlide secondGroupMaster = presentation.getSlides().get_Item(4).getLayoutSlide().getMasterSlide();

        if (firstGroupMaster.getSlideId() == secondGroupMaster.getSlideId()) {
            System.out.println("The representative slides use the same master.");
        } else {
            IMasterSlide firstThemedMaster = firstGroupMaster.applyExternalThemeToDependingSlides("blue-theme.thmx");
            IMasterSlide secondThemedMaster = secondGroupMaster.applyExternalThemeToDependingSlides("green-theme.thmx");

            System.out.println("First themed master: " + firstThemedMaster.getName());
            System.out.println("Second themed master: " + secondThemedMaster.getName());

            presentation.save("multi-master-with-external-themes.pptx", SaveFormat.Pptx);
        }
    }
} finally {
    presentation.dispose();
}
```

The first call affects only slides that depended on `firstGroupMaster`, and the second call affects only slides that depended on `secondGroupMaster`. Slides belonging to any other master are not restyled.

### **Preserve a Source Theme When Moving Slides**

If you want to move a slide to another presentation and preserve its original design, clone the source master into the target presentation with [IMasterSlideCollection.addClone](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imasterslidecollection/#addClone-com.aspose.slides.IMasterSlide-), then clone the slide with [ISlideCollection.addClone](https://reference.aspose.com/slides/androidjava/com.aspose.slides/islidecollection/#addClone-com.aspose.slides.ISlide-com.aspose.slides.IMasterSlide-boolean-) and the cloned master. This carries the master, its layouts, and the associated theme together.

```java
import com.aspose.slides.*;

Presentation source = new Presentation("source-theme.pptx");
try {
    Presentation target = new Presentation("target.pptx");
    try {
        ISlide sourceSlide = source.getSlides().get_Item(0);

        IMasterSlide sourceMaster = sourceSlide.getLayoutSlide().getMasterSlide();
        IMasterSlide clonedMaster = target.getMasters().addClone(sourceMaster);

        target.getSlides().addClone(sourceSlide, clonedMaster, true);

        target.save("theme-preserved.pptx", SaveFormat.Pptx);
    } finally {
        target.dispose();
    }
} finally {
    source.dispose();
}
```

This is the preferred workflow when the source slide must look the same in the destination. Simply cloning content onto an unrelated destination master can change theme-driven colors, fonts, backgrounds, and effects.

### **Apply Theme Values to an Existing Slide**

If the target slide must stay on its current master and layout, initialize a slide-level override from the source theme. The [OverrideTheme.initColorSchemeFrom](https://reference.aspose.com/slides/androidjava/com.aspose.slides/overridetheme/#initColorSchemeFrom-com.aspose.slides.IColorScheme-), [OverrideTheme.initFontSchemeFrom](https://reference.aspose.com/slides/androidjava/com.aspose.slides/overridetheme/#initFontSchemeFrom-com.aspose.slides.IFontScheme-), and [OverrideTheme.initFormatSchemeFrom](https://reference.aspose.com/slides/androidjava/com.aspose.slides/overridetheme/#initFormatSchemeFrom-com.aspose.slides.IFormatScheme-) methods initialize the three schemes. The example explicitly copies the major and minor fonts and their [script-specific mappings](/slides/androidjava/script-specific-font-mappings/) so that the saved override retains the source typefaces.

```java
import com.aspose.slides.*;
import com.aspose.slides.Collections.Generic.Dictionary;
import com.aspose.slides.Collections.Generic.KeyValuePair;
import java.util.function.BiConsumer;

BiConsumer<IFonts, IFonts> copyFonts = (sourceFonts, targetFonts) -> {
    targetFonts.setLatinFont(sourceFonts.getLatinFont());
    targetFonts.setEastAsianFont(sourceFonts.getEastAsianFont());
    targetFonts.setComplexScriptFont(sourceFonts.getComplexScriptFont());
    Dictionary.Enumerator<String, String> mappings = sourceFonts.getScriptFontMap().iterator();
    while (mappings.hasNext()) {
        KeyValuePair<String, String> mapping = mappings.next();
        targetFonts.setScriptFont(mapping.getKey(), mapping.getValue());
    }
};

Presentation source = new Presentation("source-theme.pptx");
try {
    Presentation target = new Presentation("target.pptx");
    try {
        ISlide targetSlide = target.getSlides().get_Item(0);

        IOverrideTheme overrideTheme = targetSlide.getThemeManager().getOverrideTheme();
        overrideTheme.initColorSchemeFrom(source.getMasterTheme().getColorScheme());
        overrideTheme.initFontSchemeFrom(source.getMasterTheme().getFontScheme());
        overrideTheme.initFormatSchemeFrom(source.getMasterTheme().getFormatScheme());

        IFontScheme sourceFonts = source.getMasterTheme().getFontScheme();
        IFontScheme targetFonts = overrideTheme.getFontScheme();
        copyFonts.accept(sourceFonts.getMajor(), targetFonts.getMajor());
        copyFonts.accept(sourceFonts.getMinor(), targetFonts.getMinor());

        target.save("theme-applied-to-slide.pptx", SaveFormat.Pptx);
    } finally {
        target.dispose();
    }
} finally {
    source.dispose();
}
```

This changes the theme used by that slide without changing the theme inherited by other slides. To remove the local override and return to inherited values, call [OverrideTheme.clear](https://reference.aspose.com/slides/androidjava/com.aspose.slides/overridetheme/#clear--).

### **Apply an Additional Color Scheme**

If a template includes alternative palettes, you can reuse one on a single slide. Read [IMasterTheme.getExtraColorSchemes](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imastertheme/#getExtraColorSchemes--) from the slide's master and select a scheme by its [getName](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iextracolorscheme/#getName--).

Download [additional_color_schemes.pptx](additional_color_schemes.pptx) and place it in the working directory. Both slides share a master with two additional schemes, `Ocean` and `Sunset`. The example lists the available schemes and applies `Ocean` to the first slide only if exactly one name matches.

```java
import com.aspose.slides.*;
import java.util.ArrayList;
import java.util.List;

Presentation presentation = new Presentation("additional_color_schemes.pptx");
try {
    ISlide slide = presentation.getSlides().get_Item(0);
    IExtraColorSchemeCollection schemes = slide.getLayoutSlide().getMasterSlide().getThemeManager().getOverrideTheme().getExtraColorSchemes();

    if (schemes.size() == 0) {
        System.out.println("The slide master has no additional color schemes.");
        return;
    }

    for (IExtraColorScheme scheme : schemes) {
        System.out.println(scheme.getName());
    }

    String schemeName = "Ocean";
    List<IExtraColorScheme> matches = new ArrayList<>();
    for (IExtraColorScheme scheme : schemes) {
        if (schemeName.equals(scheme.getName())) {
            matches.add(scheme);
        }
    }
    if (matches.size() != 1) {
        System.out.println("Expected one scheme named '" + schemeName + "', found " + matches.size() + ".");
        return;
    }

    slide.getThemeManager().applyColorScheme(matches.get(0));
    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

[IThemeManager.applyColorScheme](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ithememanager/#applyColorScheme-com.aspose.slides.IExtraColorScheme-) creates or updates the slide's color scheme override. The shared master palette, the slide's font and format schemes, and the theme settings of other slides stay unchanged.

In PowerPoint, the first three rectangles change color because their fills reference `Accent1`, `Accent2`, and `Accent3`. The fourth keeps its [explicit RGB fill](/slides/androidjava/shape-fills-and-transparency/#copy-colors-while-preserving-theme-references). The second slide still looks like the first slide did before the change.

![First slide before and after applying Ocean. The three theme colors change while the gray RGB fill stays the same.](additional-color-scheme.png)

### **Apply a Theme Override to a Layout**

A slide inherits each theme component from its layout unless the slide overrides that component. To change the layout used by the first slide in `target.pptx`, copy the source schemes and font mappings through the layout's [LayoutSlideThemeManager](https://reference.aspose.com/slides/androidjava/com.aspose.slides/layoutslidethememanager/).

```java
import com.aspose.slides.*;
import com.aspose.slides.Collections.Generic.Dictionary;
import com.aspose.slides.Collections.Generic.KeyValuePair;
import java.util.function.BiConsumer;

BiConsumer<IFonts, IFonts> copyFonts = (sourceFonts, targetFonts) -> {
    targetFonts.setLatinFont(sourceFonts.getLatinFont());
    targetFonts.setEastAsianFont(sourceFonts.getEastAsianFont());
    targetFonts.setComplexScriptFont(sourceFonts.getComplexScriptFont());
    Dictionary.Enumerator<String, String> mappings = sourceFonts.getScriptFontMap().iterator();
    while (mappings.hasNext()) {
        KeyValuePair<String, String> mapping = mappings.next();
        targetFonts.setScriptFont(mapping.getKey(), mapping.getValue());
    }
};

Presentation source = new Presentation("source-theme.pptx");
try {
    Presentation target = new Presentation("target.pptx");
    try {
        ISlide targetSlide = target.getSlides().get_Item(0);

        ILayoutSlide targetLayout = targetSlide.getLayoutSlide();
        IOverrideTheme overrideTheme = targetLayout.getThemeManager().getOverrideTheme();
        overrideTheme.initColorSchemeFrom(source.getMasterTheme().getColorScheme());
        overrideTheme.initFontSchemeFrom(source.getMasterTheme().getFontScheme());
        overrideTheme.initFormatSchemeFrom(source.getMasterTheme().getFormatScheme());

        IFontScheme sourceFonts = source.getMasterTheme().getFontScheme();
        IFontScheme targetFonts = overrideTheme.getFontScheme();
        copyFonts.accept(sourceFonts.getMajor(), targetFonts.getMajor());
        copyFonts.accept(sourceFonts.getMinor(), targetFonts.getMinor());

        target.save("theme-applied-to-layout.pptx", SaveFormat.Pptx);
    } finally {
        target.dispose();
    }
} finally {
    source.dispose();
}
```

Use a master or presentation-level theme when many layouts and slides should share the same base design, a layout override when one layout family needs different styling, and a slide override only for true exceptions. Excessive slide-level overrides make later global theme changes harder to predict.

## **Update Theme Background Styles**

The theme's background fills are stored in [IFormatScheme.getBackgroundFillStyles](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iformatscheme/#getBackgroundFillStyles--). PowerPoint can present more background choices in its UI than the number of fill definitions physically stored in this collection because the UI can combine theme fills with theme colors and other style references.

![PowerPoint background style gallery for a presentation theme](presentation-design_8.png)

Before using a background style, inspect the stored collection and the current [Background.getStyleIndex](https://reference.aspose.com/slides/androidjava/com.aspose.slides/background/#getStyleIndex--). A style index of `0` means no themed fill; positive values are theme background-style references. This is different from indexing the Java collection directly, where `get_Item(0)` means the first stored item. Do not assume that every presentation contains the same number of background fill styles.

The following example reports the available background fill count, assigns a themed background reference to the first master, and saves the presentation:

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("input.pptx");
try {
    IFillFormatCollection backgroundStyles = presentation.getMasterTheme().getFormatScheme().getBackgroundFillStyles();
    System.out.println("Background fill styles: " + backgroundStyles.size());
    if (backgroundStyles.size() == 0) {
        throw new IllegalStateException("The presentation theme does not contain background fill styles.");
    }

    IMasterSlide masterSlide = presentation.getMasters().get_Item(0);
    masterSlide.getBackground().setType(BackgroundType.Themed);
    masterSlide.getBackground().setStyleIndex(1);

    presentation.save("theme-background.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

The visible result depends on the theme entry referenced by the master and on any background overrides at the layout or slide level. If a slide uses its own background, changing only the master background may not change that slide. Use [Background.getEffective](https://reference.aspose.com/slides/androidjava/com.aspose.slides/background/#getEffective--) when you need to know the final background after inheritance has been applied.

{{% alert color="warning" title="Warning" %}}

Do not treat the style index as a zero-based collection index. Also avoid hard-coding a style number from one file and assuming it has the same appearance in another file; theme style definitions are presentation-specific.

{{% /alert %}}

{{% alert color="success" title="Tip" %}}

For direct background formatting and background inheritance, see [Presentation Background](/slides/androidjava/presentation-background/).

{{% /alert %}}

## **Update Theme Effects**

A theme format scheme contains separate fill, line, and effect style collections exposed through [IFormatScheme.getFillStyles](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iformatscheme/#getFillStyles--), [IFormatScheme.getLineStyles](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iformatscheme/#getLineStyles--), and [IFormatScheme.getEffectStyles](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iformatscheme/#getEffectStyles--). Typical Office themes often contain three principal style entries that correspond visually to subtle, moderate, and intense formatting, but code should inspect each collection instead of assuming a fixed count.

![Subtle, moderate, and intense theme effects applied to the same shape](presentation-design_10.png)

When you access these collections in Java, the collection index is zero-based: `get_Item(0)` is the first stored style and `get_Item(2)` is the third. A shape's style-reference indexes are a separate concept, exposed through [IShapeStyle](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapestyle/). Modifying a theme style affects shapes that reference that theme style; shapes with direct formatting may remain unchanged.

Use a presentation named `Subtle_Moderate_Intense.pptx` with shapes that reference the styles shown above. The example checks that the required style entries exist, changes the first line style, changes the third fill style, enables an outer shadow in the third effect style, and saves the result:

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation("Subtle_Moderate_Intense.pptx");
try {
    IFormatScheme formatScheme = presentation.getMasterTheme().getFormatScheme();
    if (formatScheme.getLineStyles().size() < 1 || formatScheme.getFillStyles().size() < 3 || formatScheme.getEffectStyles().size() < 3) {
        throw new IllegalStateException("The theme does not contain the style entries required by this example.");
    }
    formatScheme.getLineStyles().get_Item(0).getFillFormat().setFillType(FillType.Solid);
    formatScheme.getLineStyles().get_Item(0).getFillFormat().getSolidFillColor().setColor(Color.RED);
    formatScheme.getFillStyles().get_Item(2).setFillType(FillType.Solid);
    formatScheme.getFillStyles().get_Item(2).getSolidFillColor().setColor(Color.rgb(34, 139, 34));
    IEffectFormat effectFormat = formatScheme.getEffectStyles().get_Item(2).getEffectFormat();
    effectFormat.enableOuterShadowEffect();
    effectFormat.getOuterShadowEffect().setDistance(10f);

    presentation.save("theme-effects.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

For shapes that reference these slots, the first theme line style becomes red, the third theme fill style becomes solid forest green, and the third effect style gains an outer shadow with a distance of 10 points. The exact visual result still depends on which style slots each shape references and whether direct formatting overrides the theme.

![Theme effect styles after changing line, fill, and shadow settings](presentation-design_11.png)

## **Select Theme Fill, Line, and Effect Styles for a Shape**

A shape can select its fill, outline, and effects independently through [IShapeStyle.setFillStyleIndex](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapestyle/#setFillStyleIndex-short-), [IShapeStyle.setLineStyleIndex](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapestyle/#setLineStyleIndex-int-), and [IShapeStyle.setEffectStyleIndex](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapestyle/#setEffectStyleIndex-long-). Positive style references are one-based, while collection indices are zero-based. For example, `setEffectStyleIndex(2)` selects `getEffectStyles().get_Item(1)`.

The following example sets up two fill styles (gold and sky blue) and two line styles (dark blue at 6 pt and dark red at 12 pt) in the default theme of a new presentation. The number and content of effect styles vary by theme. The example uses the first two effect styles in the default theme and sets the outer shadow distance in the second style to 20 pt.

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    IFormatScheme styles = presentation.getMasterTheme().getFormatScheme();
    IEffectStyleCollection effects = styles.getEffectStyles();

    IFillFormat goldFill = styles.getFillStyles().get_Item(0);
    goldFill.setFillType(FillType.Solid);
    goldFill.getSolidFillColor().setColor(Color.rgb(255, 215, 0));
    IFillFormat blueFill = styles.getFillStyles().get_Item(1);
    blueFill.setFillType(FillType.Solid);
    blueFill.getSolidFillColor().setColor(Color.rgb(135, 206, 235));

    ILineFormat thinLine = styles.getLineStyles().get_Item(0);
    thinLine.getFillFormat().setFillType(FillType.Solid);
    thinLine.getFillFormat().getSolidFillColor().setColor(Color.rgb(0, 0, 139));
    thinLine.setWidth(6);
    ILineFormat thickLine = styles.getLineStyles().get_Item(1);
    thickLine.getFillFormat().setFillType(FillType.Solid);
    thickLine.getFillFormat().getSolidFillColor().setColor(Color.rgb(139, 0, 0));
    thickLine.setWidth(12);

    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();
    IAutoShape left = shapes.addAutoShape(ShapeType.Rectangle, 100, 205, 200, 130);
    IAutoShape right = shapes.addAutoShape(ShapeType.Rectangle, 420, 205, 200, 130);
    left.getShapeStyle().setFillStyleIndex((short) 1);
    right.getShapeStyle().setFillStyleIndex((short) 2);
    left.getShapeStyle().setLineStyleIndex(1);
    right.getShapeStyle().setLineStyleIndex(1);
    presentation.save("01-initial.pptx", SaveFormat.Pptx);

    right.getShapeStyle().setLineStyleIndex(2);
    presentation.save("02-line-changed.pptx", SaveFormat.Pptx);

    goldFill.getSolidFillColor().setColor(Color.rgb(46, 139, 87));
    presentation.save("03-theme-changed.pptx", SaveFormat.Pptx);

    effects.get_Item(1).getEffectFormat().enableOuterShadowEffect();
    effects.get_Item(1).getEffectFormat().getOuterShadowEffect().setDistance(20);
    left.getShapeStyle().setEffectStyleIndex(1);
    right.getShapeStyle().setEffectStyleIndex(2);
    presentation.save("04-effects.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

| Initial styles | Change the right outline | Edit the first theme fill | Apply different effect styles |
|:---:|:---:|:---:|:---:|
| ![Gold and sky-blue rectangles with matching thin dark blue outlines](theme-style-initial.png) | ![The sky-blue rectangle now has a thick dark red outline](theme-style-line-changed.png) | ![The left rectangle is now green and both outlines are unchanged](theme-style-fill-changed.png) | ![PowerPoint shows a short shadow under the left rectangle and a longer shadow under the right rectangle](theme-style-effects.png) |

Selecting a different line style changes only the right rectangle's outline. Editing the first theme fill updates every shape that uses it. Here, only the left rectangle turns green.

On an existing shape, a local fill color, line color, or line width can override that part of the theme style. If changing a style index has no visible effect, check the shape's [fill color](/slides/androidjava/shape-fills-and-transparency/#solid-color-fill) and [local line settings](/slides/androidjava/format-shape-outlines/#check-whether-line-formatting-is-defined-locally).

Changing the shadow distance in [IFormatScheme.getEffectStyles](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iformatscheme/#getEffectStyles--) changes the theme definition for all shapes that use it. Calling `setEffectStyleIndex` only selects a style for that shape.

Local effects can override theme effects. Calling `setEffectStyleIndex(0)` removes the theme effect reference and leaves locally assigned effects in place. See [Check Effective Shape Effects](/slides/androidjava/shape-effect/#check-effective-shape-effects).

## **FAQ**

**Does applying an external theme affect every slide in the presentation?**

No. [IMasterSlide.applyExternalThemeToDependingSlides](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imasterslide/#applyExternalThemeToDependingSlides-java.lang.String-) reassigns only the slides that depend on the selected master. Slides that use other masters retain their existing themes.

**Can I apply a theme to a single slide without changing the master?**

Yes. Use the slide's [SlideThemeManager](https://reference.aspose.com/slides/androidjava/com.aspose.slides/slidethememanager/) and initialize its override theme. The change remains local to that slide; other slides continue to inherit their existing themes.

**What is the safest way to carry a theme from one presentation to another?**

When moving a slide and preserving its source appearance, clone the source master into the destination and clone the slide with that master using [IMasterSlideCollection.addClone](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imasterslidecollection/#addClone-com.aspose.slides.IMasterSlide-) and [ISlideCollection.addClone](https://reference.aspose.com/slides/androidjava/com.aspose.slides/islidecollection/#addClone-com.aspose.slides.ISlide-com.aspose.slides.IMasterSlide-boolean-). This keeps the master, layouts, and theme together.
