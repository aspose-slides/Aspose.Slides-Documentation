---
title: Streamline Font Replacement in Presentations on Android
linktitle: Font Replacement
type: docs
weight: 60
url: /androidjava/font-replacement/
keywords:
- font
- replace font
- font replacement
- change font
- PowerPoint
- OpenDocument
- presentation
- Android
- Java
- Aspose.Slides
description: "Seamlessly replace fonts in Aspose.Slides for Android via Java to ensure consistent typography in PowerPoint and OpenDocument presentations."
---

## **Overview**

Aspose.Slides allows you to replace one font with another throughout a presentation. When a font is replaced, all instances of the original font are changed to the new font.

To perform font replacement, load the presentation, define the source font and the replacement font, call the font replacement method, and save the modified presentation as a PPTX file. This approach is useful when you intentionally want to switch from one font family to another across the presentation.

## **Replace Fonts**

If you change your mind about using a font, you can replace that font with another font. All instances of the old font will be replaced by the new font. 

Aspose.Slides allows you to replace a font this way:

1. Load the relevant presentation. 
2. Load the font that will be replaced.
3. Load the new font. 
4. Replace the font. 
5. Write the modified presentation as a PPTX file.

This Java code demonstrates font replacement:

```java
import com.aspose.slides.*;

// Loads a presentation
Presentation pres = new Presentation("Fonts.pptx");
try {
    // Loads the source font that will be replaced
    IFontData sourceFont = new FontData("Arial");
    
    // Loads the new font
    IFontData destFont = new FontData("Times New Roman");
    
    // Replaces the fonts
    pres.getFontsManager().replaceFont(sourceFont, destFont);
    
    // Saves the presentation
    pres.save("UpdatedFont_out.pptx", SaveFormat.Pptx);
} finally {
    if (pres != null) pres.dispose();
}
```

{{% alert title="Note" color="warning" %}} 

To set rules that determine what happens in certain conditions (if a font cannot be accessed, for example), see [**Font Substitution**](/slides/androidjava/font-substitution/).

{{% /alert %}}

## **FAQ**

### What is the difference between "font replacement", "font substitution", and "fallback fonts"?

Replacement is an intentional switch from one family to another across the whole document. [Substitution](/slides/androidjava/font-substitution/) is a rule like "if the font is unavailable, use X." [Fallback](/slides/androidjava/fallback-font/) is applied surgically for individual missing glyphs when the base font is installed but does not contain the required characters.

### Does replacement apply to master slides, layouts, notes, and comments?

Yes. Replacement affects all presentation objects that use the original font, including master slides and notes; comments are also part of the document and are taken into account by the font engine.

### Will the font change inside embedded OLE objects (for example, Excel)?

No. [OLE content](/slides/androidjava/add-ole-objects/) is controlled by its own application. Replacement in the presentation does not reformat the internal OLE data; it may be displayed as an image or as externally editable content.

### Can I replace a font only in part of the presentation (by slides or regions)?

Targeted replacement is possible if you change the font at the level of the required objects/ranges rather than applying a global replacement to the entire document. The overall font selection logic during rendering remains the same.

### How can I determine in advance which fonts the presentation uses at all?

Use the presentation’s [font manager](https://reference.aspose.com/slides/androidjava/com.aspose.slides/fontsmanager/): it provides a list of the [families in use](https://reference.aspose.com/slides/androidjava/com.aspose.slides/fontsmanager/#getFonts--) and information about [substitutions/"unknown" fonts](https://reference.aspose.com/slides/androidjava/com.aspose.slides/fontsmanager/#getSubstitutions--), which helps plan the replacement.

### Does font replacement work when converting to PDF/images?

Yes. During export, Aspose.Slides applies the same [font selection/substitution sequence](/slides/androidjava/font-selection-sequence/), so a replacement performed in advance will be honored during conversion.

### Do I need to install the target font in the system, or can I attach a fonts folder?

Installation is not required: the library allows [loading external fonts](/slides/androidjava/custom-font/) from user folders for use during [rendering and export](/slides/androidjava/convert-powerpoint/).

### Will replacement fix "tofu" (squares) instead of characters?

Only if the target font actually contains the required glyphs. If not, [configure fallback](/slides/androidjava/fallback-font/) to cover the missing characters.
