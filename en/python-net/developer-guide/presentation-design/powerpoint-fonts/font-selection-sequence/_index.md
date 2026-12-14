---
title: Font Selection Sequence in Aspose.Slides for Python
linktitle: Font Selection
type: docs
weight: 80
url: /python-net/font-selection-sequence/
keywords:
- font selection
- font substitution
- font replacement
- substitution rule
- available font
- missing font
- PowerPoint
- OpenDocument
- presentation
- Python
- Aspose.Slides
description: "Discover how Aspose.Slides for Python via .NET selects fonts, ensuring crisp, consistent presentation of PPT, PPTX and ODP files—improve your slides now."
---

## **Overview**

When a presentation is loaded, rendered, or converted to another format, Aspose.Slides checks whether the fonts used in the presentation are available in the operating system. If a required font is missing, Aspose.Slides selects a replacement font that is as close as possible to the one PowerPoint would use.

Aspose.Slides first searches for the selected font in the operating system. If the font is found, it is used. If it is not found, a suitable replacement is applied. When font substitution rules are defined through `FontSubstRule`, those rules are also taken into account.

You can also add fonts at application runtime, use embedded fonts from a presentation, or load external fonts for output documents such as PDF files.

## **Font Selection**

Text can reference a theme font, such as `+mn-lt`, rather than an explicit family name. See [Resolve Theme Font References](/slides/python-net/inspect-presentation-themes/#resolve-theme-font-references) to obtain the family specified by the applicable theme. Resolving that reference is separate from checking font availability and applying rendering-time substitution or glyph fallback; it does not identify the font file ultimately used to render the text.

Certain rules apply to fonts in a presentation when the presentation is loaded, rendered, or converted to another format. For example, when you try to convert a presentation (its slides) to images, the presentation's fonts are checked to verify that the chosen fonts are available in the operating system. If the fonts are confirmed to be missing, they are replaced — see [**Font Replacement**](/slides/python-net/font-replacement/) and [**Font Substitution**](/slides/python-net/font-substitution/).

This is the process Aspose.Slides follows when dealing with fonts:

1. Aspose.Slides searches for fonts in the operating system to find the font that matches the presentation's chosen font. 
2. If the chosen font is found, Aspose.Slides uses it. Otherwise, Aspose.Slides uses a replacement font that is as close as possible to what PowerPoint would use.
3. If font replacement rules have been set through [FontSubstRule](https://reference.aspose.com/slides/python-net/aspose.slides/fontsubstrule/), they are applied. 

Aspose.Slides allows you to add fonts at application runtime and then use those fonts. See [**Custom fonts**](/slides/python-net/custom-font/).

When additional fonts are placed within a presentation, they are called [**Embedded fonts**](/slides/python-net/embedded-font/).

Aspose.Slides allows you to add fonts that are applied to *only* output documents. For example, if a presentation you are looking to convert to PDF contains fonts missing from your system and embedded fonts, you can add or load the needed fonts as **external fonts**. 

{{% alert title="Note" color="info" %}} 
We do not distribute any fonts, either paid or free. Our API allows you to load external fonts and embed them in documents, but you do so with fonts at your discretion and responsibility.
{{% /alert %}}


<!-- visual-explanation:font-selection-sequence:start -->
[![A font selection schematic separates theme resolution, unavailable families and missing glyphs.](visual-font-selection-sequence-503e4c9ad302.svg)](visual-font-selection-sequence-503e4c9ad302.svg)

*Resolve the theme token to a family first. An unavailable family can trigger substitution, while a missing character can trigger glyph fallback.*
<!-- visual-explanation:font-selection-sequence:end -->

## **FAQ**

**How can I determine which fonts are actually used in a presentation before conversion?**

Aspose.Slides lets you inspect the fonts used via the [font manager](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/fonts_manager/), so you can decide whether to [embed](/slides/python-net/embedded-font/), [replace](/slides/python-net/font-replacement/), or add [external sources](/slides/python-net/custom-font/). This helps you prevent unwanted substitutions during rendering and export.

**Can I add extra font directories without installing them on the operating system?**

Yes. You can register [external font sources](/slides/python-net/custom-font/) such as folders or in-memory streams for rendering and export. This removes dependency on host system fonts and keeps layout predictable.

**How do I prevent a silent fallback to an unsuitable font when a glyph is missing?**

Define explicit [font replacement](/slides/python-net/font-replacement/) and font [fallback rules](/slides/python-net/fallback-font/) in advance. By analyzing used fonts and setting a controlled priority for substitutes, you ensure consistent typography and avoid unexpected results.
