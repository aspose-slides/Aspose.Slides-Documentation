---
title: Customize PowerPoint Slide Masters in Python via Java
linktitle: Customize Slide Masters
type: docs
weight: 10
url: /python-java/customize-slide-masters/
keywords:
- slide master
- master slide
- master graphics
- slide master background
- placeholder
- slide layout
- slide master logo
- PowerPoint
- Python
- Java
- Aspose.Slides
description: "Customize PowerPoint slide masters in Python via Java with Aspose.Slides for Python via Java. Add logos, hide inherited graphics, format placeholders, and change backgrounds."
---

## **Overview**

A **slide master** defines the design shared by a group of slides. Add a logo or change the background on the master to update the slides that inherit that design. To copy a design between presentations or remove unused masters, see [Manage Slide Master Collections](/slides/python-java/manage-slide-master-collections/).

1. A **slide master** defines shared shapes, text styles, and background settings. Its [theme](/slides/python-java/presentation-theme/) supplies colors, fonts, and effects.
1. A **layout slide** belongs to one master and defines the arrangement of placeholders.
1. A **normal slide** uses one layout and supplies the content.

![The hierarchy of master slides, layout slides, and normal slides](slide-master_2.jpg)

In Aspose.Slides, a slide master is represented by the [MasterSlide](https://reference.aspose.com/slides/python-java/aspose.slides/masterslide/) class. [Presentation.getMasters](https://reference.aspose.com/slides/python-java/aspose.slides/presentation/#getMasters) returns all master slides in a presentation as a [MasterSlideCollection](https://reference.aspose.com/slides/python-java/aspose.slides/masterslidecollection/).

{{% alert color="info" title="Inheritance" %}}

When the same property is defined at more than one level, the more specific level wins. For example, if a master slide and a layout slide both define a background, slides based on that layout use the layout background. For more information about layout slides, see [Apply or Change Slide Layouts](/slides/python-java/slide-layout/).

{{% /alert %}}

## **Access Slide Masters**

In PowerPoint, you can open the Slide Master view from **View** > **Slide Master**.

![The Slide Master command on the PowerPoint View tab](slide-master_3.jpg)

To open a saved presentation in this view automatically, see [Save Presentations with a Predefined View Type](/slides/python-java/save-presentation/#save-presentations-with-a-predefined-view-type).

The examples that open `presentation.pptx` assume it contains at least one slide and one master. This example prints the number of masters and the number of layouts on the first master.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation

presentation = Presentation("presentation.pptx")
try:
    first_master_slide = presentation.getMasters().get_Item(0)
    master_slide_count = presentation.getMasters().size()
    first_master_layout_slide_count = first_master_slide.getLayoutSlides().size()

    print(f"Master slides: {master_slide_count}")
    print(f"Layouts in the first master: {first_master_layout_slide_count}")
finally:
    presentation.dispose()
```

In a presentation with several masters, the first slide may use a different master. Follow the first slide's layout to its master and print the master's name.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation

presentation = Presentation("presentation.pptx")
try:
    slide = presentation.getSlides().get_Item(0)
    layout_slide = slide.getLayoutSlide()
    master_slide = layout_slide.getMasterSlide()
    master_slide_name = master_slide.getName()

    print(master_slide_name)
finally:
    presentation.dispose()
```

## **What a Slide Master Contains**

A master slide is a slide-like object. It inherits from [BaseSlide](https://reference.aspose.com/slides/python-java/aspose.slides/baseslide/), so it exposes many of the same slide properties used by normal and layout slides. Master-specific members are listed on the [MasterSlide](https://reference.aspose.com/slides/python-java/aspose.slides/masterslide/) API page.

Commonly used master slide members include:

| Member | Purpose |
| --- | --- |
| [getBackground](https://reference.aspose.com/slides/python-java/aspose.slides/baseslide/#getBackground) | Returns the master-level background settings. |
| [getShapes](https://reference.aspose.com/slides/python-java/aspose.slides/baseslide/#getShapes) | Stores shapes placed on the master, such as logos, picture frames, and shared text. |
| [getLayoutSlides](https://reference.aspose.com/slides/python-java/aspose.slides/masterslide/#getLayoutSlides) | Stores the layout slides that belong to the master. |
| [getThemeManager](https://reference.aspose.com/slides/python-java/aspose.slides/masterslide/#getThemeManager) | Provides access to the master theme APIs. |
| [getHeaderFooterManager](https://reference.aspose.com/slides/python-java/aspose.slides/masterslide/#getHeaderFooterManager) | Controls headers, footers, dates, and slide numbers for the master and its child layouts. |
| [getDependingSlides](https://reference.aspose.com/slides/python-java/aspose.slides/masterslide/#getDependingSlides) | Returns normal slides that depend on the master through their layouts. |

## **Add an Image to a Slide Master**

When you add an image to a master slide, it appears on slides that use layouts from that master. This is useful for logos, watermarks, decorative bands, and other repeated visual elements.

Place `logo.png` alongside `presentation.pptx` in the working directory. This example adds the logo to the first master in an 80-by-80-point frame, 20 points from the top and left edges.

```python
from pathlib import Path

import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType

presentation = Presentation("presentation.pptx")
try:
    master_slide = presentation.getMasters().get_Item(0)
    logo_bytes = Path("logo.png").read_bytes()
    logo_image = presentation.getImages().addImage(logo_bytes)

    master_slide.getShapes().addPictureFrame(ShapeType.Rectangle, 20, 20, 80, 80, logo_image)

    presentation.save("presentation-with-logo.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

For more information about picture frames, see [Picture Frame](/slides/python-java/picture-frame/).

## **Control the Visibility of Master Graphics**

Use [BaseSlide.setShowMasterShapes](https://reference.aspose.com/slides/python-java/aspose.slides/baseslide/#setShowMasterShapes) to hide inherited master graphics, such as logos or decorative shapes, without deleting them from the master. Pass `False` to [Slide.setShowMasterShapes](https://reference.aspose.com/slides/python-java/aspose.slides/slide/#setShowMasterShapes) on the slide that should omit those graphics and keep it `True` on slides that should display them.

The following self-contained example creates a blue decorative band on a master and two slides that use the same blank layout. The band is visible on the first slide and hidden on the second. No input presentation or image is required.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation, SaveFormat, ShapeType, SlideLayoutType

Color = jpype.JClass("java.awt.Color")

presentation = Presentation()
try:
    master_slide = presentation.getMasters().get_Item(0)
    layout_slide = master_slide.getLayoutSlides().getByType(SlideLayoutType.Blank)
    layout_slide.setShowMasterShapes(True)

    slide_height = jpype.JFloat(presentation.getSlideSize().getSize().getHeight())
    band = master_slide.getShapes().addAutoShape(ShapeType.Rectangle, 0, 0, 60, slide_height)
    band_color = Color(70, 130, 180)
    band.getFillFormat().setFillType(FillType.Solid)
    band.getFillFormat().getSolidFillColor().setColor(band_color)
    band.getLineFormat().getFillFormat().setFillType(FillType.NoFill)

    visible_slide = presentation.getSlides().get_Item(0)
    visible_slide.setLayoutSlide(layout_slide)
    visible_slide.getShapes().clear()

    hidden_slide = presentation.getSlides().addEmptySlide(layout_slide)

    visible_slide.setShowMasterShapes(True)
    hidden_slide.setShowMasterShapes(False)

    presentation.save("master-graphics.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

The example uses the **Blank** layout supplied with a new presentation and removes the initial slide's own placeholders.

### **Choose the Scope of the Setting**

A normal slide uses its master through [Slide.getLayoutSlide](https://reference.aspose.com/slides/python-java/aspose.slides/slide/#getLayoutSlide) and [LayoutSlide.getMasterSlide](https://reference.aspose.com/slides/python-java/aspose.slides/layoutslide/#getMasterSlide). Setting the property on an individual slide affects only that slide. Passing `False` to [LayoutSlide.setShowMasterShapes](https://reference.aspose.com/slides/python-java/aspose.slides/layoutslide/#setShowMasterShapes) hides master graphics for slides that use that shared layout, even if their own setting is `True`. To hide graphics on just one slide, change the slide property and leave the shared layout unchanged.

The setting is not supported as a visibility control on the master slide itself. On a master, [getShowMasterShapes](https://reference.aspose.com/slides/python-java/aspose.slides/masterslide/#getShowMasterShapes) always returns `False`, and passing `True` to [setShowMasterShapes](https://reference.aspose.com/slides/python-java/aspose.slides/masterslide/#setShowMasterShapes) raises an exception. Apply it to a normal slide or a layout instead.

### **Distinguish Graphics from the Background**

| Operation | Effect |
| --- | --- |
| Hide master graphics | Controls the visibility of inherited master shapes without deleting them or changing the slide's own shapes. |
| Change the slide background fill | Changes the background color, gradient, or image. Master graphics are separate shapes and can remain visible over that background. See [Presentation Background](/slides/python-java/presentation-background/). |
| Delete a shape from the master | Removes the shared source shape, so it is no longer available to any slide using that master. |

## **Work with Placeholders**

Placeholders are normally defined on layout slides. The master slide provides the shared style and theme that those layouts inherit, while each layout decides which placeholders are available and where they are placed.

In PowerPoint, placeholder commands are available in Slide Master view.

![The Insert Placeholder command in PowerPoint Slide Master view](slide-master_5.png)

This example finds or creates a blank layout on the first master, adds a text placeholder to the layout, and appends a slide that uses it. Other slides using the same layout also share the layout change.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, SlideLayoutType

presentation = Presentation("presentation.pptx")
try:
    master_slide = presentation.getMasters().get_Item(0)
    blank_layout_slide = master_slide.getLayoutSlides().getByType(SlideLayoutType.Blank)

    if blank_layout_slide is None:
        blank_layout_slide = master_slide.getLayoutSlides().add(SlideLayoutType.Blank, "Blank")

    blank_layout_slide.getPlaceholderManager().addTextPlaceholder(60, 120, 600, 80)

    presentation.getSlides().addEmptySlide(blank_layout_slide)
    presentation.save("presentation-with-placeholder.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

You can also format placeholder shapes that already exist on a master slide. The following example applies a red-to-purple gradient to the first master's title placeholder if one exists.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import AutoShape, FillType, GradientShape, PlaceholderType, Presentation, SaveFormat

Color = jpype.JClass("java.awt.Color")

presentation = Presentation("presentation.pptx")
try:
    master_slide = presentation.getMasters().get_Item(0)
    title_placeholder = None

    for shape in master_slide.getShapes():
        if isinstance(shape, AutoShape):
            placeholder = shape.getPlaceholder()

            if placeholder is not None and placeholder.getType() == PlaceholderType.Title:
                title_placeholder = shape
                break

    if title_placeholder is not None:
        red_gradient_color = Color(255, 0, 0)
        purple_gradient_color = Color(128, 0, 128)

        title_placeholder.getFillFormat().setFillType(FillType.Gradient)
        title_placeholder.getFillFormat().getGradientFormat().setGradientShape(GradientShape.Linear)
        title_placeholder.getFillFormat().getGradientFormat().getGradientStops().add(jpype.JFloat(0.0), red_gradient_color)
        title_placeholder.getFillFormat().getGradientFormat().getGradientStops().add(jpype.JFloat(1.0), purple_gradient_color)
    else:
        print("The first master has no title placeholder.")

    presentation.save("presentation-title-style.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![Formatted title placeholder inherited by normal slides](slide-master_8.png)

For more placeholder and text formatting options, see [Set Prompt Text in Placeholder](/slides/python-java/manage-placeholder/) and [Character Formatting](/slides/python-java/character-formatting/).

## **Change a Slide Master Background**

A master background is inherited by layouts and slides that do not override it. The following example sets a solid background color for the first master slide:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BackgroundType, FillType, Presentation, SaveFormat

Color = jpype.JClass("java.awt.Color")

presentation = Presentation("presentation.pptx")
try:
    master_slide = presentation.getMasters().get_Item(0)
    master_background_color = Color(34, 139, 34)

    master_slide.getBackground().setType(BackgroundType.OwnBackground)
    master_slide.getBackground().getFillFormat().setFillType(FillType.Solid)
    master_slide.getBackground().getFillFormat().getSolidFillColor().setColor(master_background_color)

    presentation.save("presentation-master-background.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

For related topics, see [Presentation Background](/slides/python-java/presentation-background/) and [How Slides Inherit a Theme](/slides/python-java/inspect-presentation-themes/#how-slides-inherit-a-theme).

## **FAQ**

**What is the difference between a slide master and a layout slide?**

A slide master defines shared design settings such as theme, background, common shapes, and text styles. A layout slide belongs to a master slide and defines a specific arrangement of placeholders. A normal slide uses a layout slide, so it inherits from both the layout and the master.

**Should I add placeholders to a master slide or a layout slide?**

In most cases, add placeholders to layout slides. Put shared visual elements and shared formatting on the master slide, then put content placeholders on the layouts that normal slides will use.
