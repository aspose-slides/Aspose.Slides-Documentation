---
title: Create and Format Slide Zooms with Python
linktitle: Slide Zooms
type: docs
weight: 10
url: /python-net/create-and-format-slide-zooms/
keywords:
- slide zoom
- slide zoom frame
- PowerPoint navigation
- shape stacking order
- Python
- Aspose.Slides
description: "Create slide zooms, insert them between shapes, replace preview images, and format frames with Aspose.Slides for Python via .NET."
---

## **Overview**

A slide zoom is a clickable preview of another slide. Place several previews on an overview slide so you can open related slides in any order during a slide show.

![Selecting slides for a slide zoom](slidezoomsel.png)

For slide zoom objects, Aspose.Slides provides the [ZoomImageType](https://reference.aspose.com/slides/python-net/aspose.slides/zoomimagetype/) enumeration, the [ZoomFrame](https://reference.aspose.com/slides/python-net/aspose.slides/zoomframe/) class, and methods on the [ShapeCollection](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/) class.

## **Create Zoom Frames**

Use [ShapeCollection.add_zoom_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_zoom_frame/) to place links to individual slides on an overview slide. This example creates two target slides with distinct backgrounds and labels, then adds a preview of each to the first slide and saves the presentation as PPTX. Frame positions and dimensions are specified in points.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    overview_slide = presentation.slides[0]

    second_slide = presentation.slides.add_empty_slide(overview_slide.layout_slide)
    third_slide = presentation.slides.add_empty_slide(overview_slide.layout_slide)

    second_slide.background.type = slides.BackgroundType.OWN_BACKGROUND
    second_slide.background.fill_format.fill_type = slides.FillType.SOLID
    second_slide.background.fill_format.solid_fill_color.preset_color = slides.PresetColor.CYAN

    text_box = second_slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 200, 500, 200)
    text_box.text_frame.text = "Second Slide"

    third_slide.background.type = slides.BackgroundType.OWN_BACKGROUND
    third_slide.background.fill_format.fill_type = slides.FillType.SOLID
    third_slide.background.fill_format.solid_fill_color.preset_color = slides.PresetColor.DARK_KHAKI

    text_box = third_slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 200, 500, 200)
    text_box.text_frame.text = "Third Slide"

    overview_slide.shapes.add_zoom_frame(20, 20, 250, 200, second_slide)
    overview_slide.shapes.add_zoom_frame(200, 250, 250, 200, third_slide)

    presentation.save("presentation.pptx", slides.export.SaveFormat.PPTX)
```

## **Insert a Slide Zoom Between Shapes**

Use [ShapeCollection.insert_zoom_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/insert_zoom_frame/) to choose where a slide zoom appears in the stacking order. The first argument is a zero-based index in the navigation slide's shape collection. The last argument identifies the target slide, which must belong to the same presentation.

In this example, the background rectangle starts at index `0` and the circle at index `1`. Inserting the zoom at index `1` shifts every existing shape at or after that position up by one index. The zoom now sits above the rectangle, and the circle at index `2` overlaps only the upper-right corner of the preview.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    navigation_slide = presentation.slides[0]
    target_slide = presentation.slides.add_empty_slide(navigation_slide.layout_slide)

    title = target_slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 180, 520, 120)
    title.text_frame.text = "Project details"
    title.text_frame.paragraphs[0].portions[0].portion_format.font_height = 40

    shapes = navigation_slide.shapes
    background = shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 70, 45, 580, 440)
    background.fill_format.fill_type = slides.FillType.SOLID
    background.fill_format.solid_fill_color.preset_color = slides.PresetColor.MIDNIGHT_BLUE

    circle = shapes.add_auto_shape(slides.ShapeType.ELLIPSE, 565, 60, 64, 64)
    circle.fill_format.fill_type = slides.FillType.SOLID
    circle.fill_format.solid_fill_color.preset_color = slides.PresetColor.GOLD

    shapes.insert_zoom_frame(1, 120, 85, 480, 360, target_slide)

    presentation.save("slide-zoom.pptx", slides.export.SaveFormat.PPTX)
```

![Navigation slide with a dark blue rectangle behind the zoom preview and a gold circle over its upper-right corner](insert-slide-zoom.png)

In PowerPoint slide show mode, click the exposed part of the preview to open the target slide.

## **Create Zoom Frames with Custom Images**

Pass a custom image to [ShapeCollection.add_zoom_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_zoom_frame/) to replace the target slide's default preview. This example requires a local image named `image.png`, loads it with [Images.from_file](https://reference.aspose.com/slides/python-net/aspose.slides/images/from_file/), and adds it to the presentation using [ImageCollection.add_image](https://reference.aspose.com/slides/python-net/aspose.slides/imagecollection/add_image/). The resulting frame displays that image while still linking to the second slide.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    overview_slide = presentation.slides[0]

    slide = presentation.slides.add_empty_slide(overview_slide.layout_slide)
    slide.background.type = slides.BackgroundType.OWN_BACKGROUND
    slide.background.fill_format.fill_type = slides.FillType.SOLID
    slide.background.fill_format.solid_fill_color.preset_color = slides.PresetColor.CYAN

    text_box = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 200, 500, 200)
    text_box.text_frame.text = "Second Slide"

    with slides.Images.from_file("image.png") as image:
        preview_image = presentation.images.add_image(image)

    overview_slide.shapes.add_zoom_frame(20, 20, 300, 200, slide, preview_image)

    presentation.save("presentation.pptx", slides.export.SaveFormat.PPTX)
```

## **Format Zoom Frames**

This example customizes two slide zoom frames. It assigns a local image named `image.png` to the first frame through [ZoomObject.zoom_image](https://reference.aspose.com/slides/python-net/aspose.slides/zoomobject/zoom_image/), and gives the second frame a five-point, dash-dot pink border through [Shape.line_format](https://reference.aspose.com/slides/python-net/aspose.slides/shape/line_format/). Setting [ZoomObject.show_background](https://reference.aspose.com/slides/python-net/aspose.slides/zoomobject/show_background/) to `False` hides the second frame's background. Both frames retain their slide targets in the saved PPTX.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    overview_slide = presentation.slides[0]

    second_slide = presentation.slides.add_empty_slide(overview_slide.layout_slide)
    third_slide = presentation.slides.add_empty_slide(overview_slide.layout_slide)

    second_slide.background.type = slides.BackgroundType.OWN_BACKGROUND
    second_slide.background.fill_format.fill_type = slides.FillType.SOLID
    second_slide.background.fill_format.solid_fill_color.preset_color = slides.PresetColor.CYAN

    text_box = second_slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 200, 500, 200)
    text_box.text_frame.text = "Second Slide"

    third_slide.background.type = slides.BackgroundType.OWN_BACKGROUND
    third_slide.background.fill_format.fill_type = slides.FillType.SOLID
    third_slide.background.fill_format.solid_fill_color.preset_color = slides.PresetColor.DARK_KHAKI

    text_box = third_slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 200, 500, 200)
    text_box.text_frame.text = "Third Slide"

    first_zoom_frame = overview_slide.shapes.add_zoom_frame(20, 20, 250, 200, second_slide)
    second_zoom_frame = overview_slide.shapes.add_zoom_frame(200, 250, 250, 200, third_slide)

    with slides.Images.from_file("image.png") as image:
        preview_image = presentation.images.add_image(image)

    first_zoom_frame.zoom_image = preview_image

    second_zoom_frame.line_format.width = 5
    second_zoom_frame.line_format.fill_format.fill_type = slides.FillType.SOLID
    second_zoom_frame.line_format.fill_format.solid_fill_color.preset_color = slides.PresetColor.HOT_PINK
    second_zoom_frame.line_format.dash_style = slides.LineDashStyle.DASH_DOT

    second_zoom_frame.show_background = False

    presentation.save("presentation.pptx", slides.export.SaveFormat.PPTX)
```

## **FAQ**

**How do I return to the overview slide after viewing a slide?**

Set [ZoomObject.return_to_parent](https://reference.aspose.com/slides/python-net/aspose.slides/zoomobject/return_to_parent/) to `True` to return to the originating slide after the target content is shown.

**How do I change the transition duration?**

Set [ZoomObject.transition_duration](https://reference.aspose.com/slides/python-net/aspose.slides/zoomobject/transition_duration/) to control the transition duration in seconds.

**Are there limits on how many zoom objects a presentation can contain?**

There is no hard API limit documented. Practical limits depend on overall presentation complexity and the viewer's performance. You can add many zoom frames, but consider file size and rendering time.
