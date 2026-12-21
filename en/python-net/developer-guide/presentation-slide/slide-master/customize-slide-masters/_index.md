---
title: Customize PowerPoint Slide Masters in Python
linktitle: Customize Slide Masters
type: docs
weight: 10
url: /python-net/customize-slide-masters/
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
- Aspose.Slides
description: "Customize PowerPoint slide masters with Aspose.Slides for Python via .NET. Add logos, hide inherited graphics, format placeholders, and change backgrounds."
---

## **Overview**

A **slide master** defines the design shared by a group of slides. Add a logo or change the background on the master to update the slides that inherit that design. To copy a design between presentations or remove unused masters, see [Manage Slide Master Collections](/slides/python-net/manage-slide-master-collections/).

1. A **slide master** defines shared shapes, text styles, and background settings. Its [theme](/slides/python-net/presentation-theme/) supplies colors, fonts, and effects.
1. A **layout slide** belongs to one master and defines the arrangement of placeholders.
1. A **normal slide** uses one layout and supplies the content.

![The hierarchy of master slides, layout slides, and normal slides](slide-master_2.jpg)

In Aspose.Slides, a slide master is represented by the [MasterSlide](https://reference.aspose.com/slides/python-net/aspose.slides/masterslide/) class. All master slides in a presentation are available through the [Presentation.masters](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/masters/) collection, which is an instance of [MasterSlideCollection](https://reference.aspose.com/slides/python-net/aspose.slides/masterslidecollection/).

{{% alert color="info" title="Inheritance" %}}

When the same property is defined at more than one level, the more specific level wins. For example, if a master slide and a layout slide both define a background, slides based on that layout use the layout background. For more information about layout slides, see [Apply or Change Slide Layouts](/slides/python-net/slide-layout/).

{{% /alert %}}

## **Access Slide Masters**

In PowerPoint, you can open the Slide Master view from **View** > **Slide Master**.

![The Slide Master command on the PowerPoint View tab](slide-master_3.jpg)

To open a saved presentation in this view automatically, see [Save Presentations with a Predefined View Type](/slides/python-net/save-presentation/#save-presentations-with-a-predefined-view-type).

The examples that open `presentation.pptx` assume it contains at least one slide and one master. This example prints the number of masters and the number of layouts on the first master.

```python
import aspose.slides as slides

with slides.Presentation("presentation.pptx") as presentation:
    first_master_slide = presentation.masters[0]
    master_slide_count = len(presentation.masters)
    first_master_layout_slide_count = len(first_master_slide.layout_slides)

    print("Master slides: " + str(master_slide_count))
    print("Layouts in the first master: " + str(first_master_layout_slide_count))
```

In a presentation with several masters, the first slide may use a different master. Follow the first slide's layout to its master and print the master's name.

```python
import aspose.slides as slides

with slides.Presentation("presentation.pptx") as presentation:
    slide = presentation.slides[0]
    layout_slide = slide.layout_slide
    master_slide = layout_slide.master_slide
    master_slide_name = master_slide.name

    print(master_slide_name)
```

## **What a Slide Master Contains**

A master slide is a slide-like object. It inherits from [BaseSlide](https://reference.aspose.com/slides/python-net/aspose.slides/baseslide/), so it exposes many of the same slide properties used by normal and layout slides. Master-specific members are listed on the [MasterSlide](https://reference.aspose.com/slides/python-net/aspose.slides/masterslide/) API page.

Commonly used master slide members include:

| Member | Purpose |
| --- | --- |
| [background](https://reference.aspose.com/slides/python-net/aspose.slides/baseslide/background/) | Sets the master-level slide background. |
| [shapes](https://reference.aspose.com/slides/python-net/aspose.slides/baseslide/shapes/) | Stores shapes placed on the master, such as logos, picture frames, and shared text. |
| [layout_slides](https://reference.aspose.com/slides/python-net/aspose.slides/masterslide/layout_slides/) | Stores the layout slides that belong to the master. |
| [theme_manager](https://reference.aspose.com/slides/python-net/aspose.slides/masterslide/theme_manager/) | Provides access to the master theme APIs. |
| [header_footer_manager](https://reference.aspose.com/slides/python-net/aspose.slides/masterslide/header_footer_manager/) | Controls headers, footers, dates, and slide numbers for the master and its child layouts. |
| [get_depending_slides](https://reference.aspose.com/slides/python-net/aspose.slides/masterslide/get_depending_slides/) | Returns normal slides that depend on the master through their layouts. |

## **Add an Image to a Slide Master**

When you add an image to a master slide, it appears on slides that use layouts from that master. This is useful for logos, watermarks, decorative bands, and other repeated visual elements.

Place `logo.png` alongside `presentation.pptx` in the working directory. This example adds the logo to the first master in an 80-by-80-point frame, 20 points from the top and left edges.

```python
from pathlib import Path

import aspose.slides as slides

with slides.Presentation("presentation.pptx") as presentation:
    master_slide = presentation.masters[0]
    logo_bytes = Path("logo.png").read_bytes()
    logo_image = presentation.images.add_image(logo_bytes)

    master_slide.shapes.add_picture_frame(slides.ShapeType.RECTANGLE, 20, 20, 80, 80, logo_image)

    presentation.save("presentation-with-logo.pptx", slides.export.SaveFormat.PPTX)
```

For more information about picture frames, see [Picture Frame](/slides/python-net/picture-frame/).

## **Control the Visibility of Master Graphics**

Use [BaseSlide.show_master_shapes](https://reference.aspose.com/slides/python-net/aspose.slides/baseslide/show_master_shapes/) to hide inherited master graphics, such as logos or decorative shapes, without deleting them from the master. Set [Slide.show_master_shapes](https://reference.aspose.com/slides/python-net/aspose.slides/slide/show_master_shapes/) to `False` on the slide that should omit those graphics and keep it `True` on slides that should display them.

The following self-contained example creates a blue decorative band on a master and two slides that use the same blank layout. The band is visible on the first slide and hidden on the second. No input presentation or image is required.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    master_slide = presentation.masters[0]
    layout_slide = master_slide.layout_slides.get_by_type(slides.SlideLayoutType.BLANK)
    layout_slide.show_master_shapes = True

    slide_height = presentation.slide_size.size.height
    band = master_slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 0, 0, 60, slide_height)
    band.fill_format.fill_type = slides.FillType.SOLID
    band.fill_format.solid_fill_color.preset_color = slides.PresetColor.STEEL_BLUE
    band.line_format.fill_format.fill_type = slides.FillType.NO_FILL

    visible_slide = presentation.slides[0]
    visible_slide.layout_slide = layout_slide
    visible_slide.shapes.clear()

    hidden_slide = presentation.slides.add_empty_slide(layout_slide)

    visible_slide.show_master_shapes = True
    hidden_slide.show_master_shapes = False

    presentation.save("master-graphics.pptx", slides.export.SaveFormat.PPTX)
```

The example uses the **Blank** layout supplied with a new presentation and removes the initial slide's own placeholders.

### **Choose the Scope of the Setting**

A normal slide uses its master through [Slide.layout_slide](https://reference.aspose.com/slides/python-net/aspose.slides/slide/layout_slide/) and [LayoutSlide.master_slide](https://reference.aspose.com/slides/python-net/aspose.slides/layoutslide/master_slide/). Setting the property on an individual slide affects only that slide. Setting [LayoutSlide.show_master_shapes](https://reference.aspose.com/slides/python-net/aspose.slides/layoutslide/show_master_shapes/) to `False` hides master graphics for slides that use that shared layout, even if their own setting is `True`. To hide graphics on just one slide, change the slide property and leave the shared layout unchanged.

The setting is not supported as a visibility control on the master slide itself. On a master it always returns `False`, and assigning `True` raises an exception. Apply it to a normal slide or a layout instead.

### **Distinguish Graphics from the Background**

| Operation | Effect |
| --- | --- |
| Hide master graphics | Controls the visibility of inherited master shapes without deleting them or changing the slide's own shapes. |
| Change the slide background fill | Changes the background color, gradient, or image. Master graphics are separate shapes and can remain visible over that background. See [Presentation Background](/slides/python-net/presentation-background/). |
| Delete a shape from the master | Removes the shared source shape, so it is no longer available to any slide using that master. |

## **Work with Placeholders**

Placeholders are normally defined on layout slides. The master slide provides the shared style and theme that those layouts inherit, while each layout decides which placeholders are available and where they are placed.

In PowerPoint, placeholder commands are available in Slide Master view.

![The Insert Placeholder command in PowerPoint Slide Master view](slide-master_5.png)

This example finds or creates a blank layout on the first master, adds a text placeholder to the layout, and appends a slide that uses it. Other slides using the same layout also share the layout change.

```python
import aspose.slides as slides

with slides.Presentation("presentation.pptx") as presentation:
    master_slide = presentation.masters[0]
    blank_layout_slide = master_slide.layout_slides.get_by_type(slides.SlideLayoutType.BLANK)
    if blank_layout_slide is None:
        blank_layout_slide = master_slide.layout_slides.add(slides.SlideLayoutType.BLANK, "Blank")
    blank_layout_slide.placeholder_manager.add_text_placeholder(60, 120, 600, 80)

    presentation.slides.add_empty_slide(blank_layout_slide)
    presentation.save("presentation-with-placeholder.pptx", slides.export.SaveFormat.PPTX)
```

You can also format placeholder shapes that already exist on a master slide. The following example applies a red-to-purple gradient to the first master's title placeholder if one exists.

```python
import aspose.slides as slides


def find_placeholder(master_slide, placeholder_type):
    for shape in master_slide.shapes:
        if isinstance(shape, slides.AutoShape) and shape.placeholder is not None:
            if shape.placeholder.type == placeholder_type:
                return shape

    return None


with slides.Presentation("presentation.pptx") as presentation:
    master_slide = presentation.masters[0]
    title_placeholder = find_placeholder(master_slide, slides.PlaceholderType.TITLE)

    if title_placeholder is not None:
        red_gradient_color = slides.PresetColor.RED
        purple_gradient_color = slides.PresetColor.PURPLE

        title_placeholder.fill_format.fill_type = slides.FillType.GRADIENT
        title_placeholder.fill_format.gradient_format.gradient_shape = slides.GradientShape.LINEAR
        title_placeholder.fill_format.gradient_format.gradient_stops.add(0.0, red_gradient_color)
        title_placeholder.fill_format.gradient_format.gradient_stops.add(1.0, purple_gradient_color)
    else:
        print("The first master has no title placeholder.")

    presentation.save("presentation-title-style.pptx", slides.export.SaveFormat.PPTX)
```

![Formatted title placeholder inherited by normal slides](slide-master_8.png)

For more placeholder and text formatting options, see [Set Prompt Text in Placeholder](/slides/python-net/manage-placeholder/) and [Character Formatting](/slides/python-net/character-formatting/).

## **Change a Slide Master Background**

A master background is inherited by layouts and slides that do not override it. The following example sets a solid background color for the first master slide:

```python
import aspose.slides as slides

with slides.Presentation("presentation.pptx") as presentation:
    master_slide = presentation.masters[0]

    master_slide.background.type = slides.BackgroundType.OWN_BACKGROUND
    master_slide.background.fill_format.fill_type = slides.FillType.SOLID
    master_slide.background.fill_format.solid_fill_color.preset_color = slides.PresetColor.FOREST_GREEN

    presentation.save("presentation-master-background.pptx", slides.export.SaveFormat.PPTX)
```

For related topics, see [Presentation Background](/slides/python-net/presentation-background/) and [How Slides Inherit a Theme](/slides/python-net/inspect-presentation-themes/#how-slides-inherit-a-theme).

## **FAQ**

**What is the difference between a slide master and a layout slide?**

A slide master defines shared design settings such as theme, background, common shapes, and text styles. A layout slide belongs to a master slide and defines a specific arrangement of placeholders. A normal slide uses a layout slide, so it inherits from both the layout and the master.

**Should I add placeholders to a master slide or a layout slide?**

In most cases, add placeholders to layout slides. Put shared visual elements and shared formatting on the master slide, then put content placeholders on the layouts that normal slides will use.
