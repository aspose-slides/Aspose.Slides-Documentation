---
title: Create and Retarget Section Zooms with Python
linktitle: Section Zooms
type: docs
weight: 20
url: /python-net/create-and-retarget-section-zooms/
keywords:
- section zoom
- section zoom frame
- PowerPoint navigation
- target section
- Python
- Aspose.Slides
description: "Create section zooms, change their target sections, and customize previews, borders, and transitions with Aspose.Slides for Python via .NET."
---

## **Overview**

A section zoom links to a section in your presentation. Use it to revisit a topic or show how different parts of the presentation connect.

![Selecting a section for a section zoom](seczoomsel.png)

For section zoom objects, Aspose.Slides provides the [SectionZoomFrame](https://reference.aspose.com/slides/python-net/aspose.slides/sectionzoomframe/) class and methods on the [ShapeCollection](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/) class.

## **Create Section Zoom Frames**

Create a section with [SectionCollection.add_section](https://reference.aspose.com/slides/python-net/aspose.slides/sectioncollection/add_section/), then pass the returned section to [ShapeCollection.add_section_zoom_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_section_zoom_frame/). This example places a section zoom on the first slide and links it to a section beginning with a colored slide. The frame's position and dimensions are specified in points, and the presentation is saved as PPTX.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    overview_slide = presentation.slides[0]

    slide = presentation.slides.add_empty_slide(overview_slide.layout_slide)
    slide.background.fill_format.fill_type = slides.FillType.SOLID
    slide.background.fill_format.solid_fill_color.preset_color = slides.PresetColor.YELLOW_GREEN
    slide.background.type = slides.BackgroundType.OWN_BACKGROUND

    section = presentation.sections.add_section("Section 1", slide)
    section_zoom_frame = overview_slide.shapes.add_section_zoom_frame(20, 20, 300, 200, section)

    presentation.save("presentation.pptx", slides.export.SaveFormat.PPTX)
```

## **Create Section Zoom Frames with Custom Images**

The image overload of [ShapeCollection.add_section_zoom_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_section_zoom_frame/) lets you display a custom preview without changing the destination section. This example requires a local image named `image.png`, which is loaded with [Images.from_file](https://reference.aspose.com/slides/python-net/aspose.slides/images/from_file/) and added through [ImageCollection.add_image](https://reference.aspose.com/slides/python-net/aspose.slides/imagecollection/add_image/). The saved presentation contains a section zoom on the first slide linked to the newly created section.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    overview_slide = presentation.slides[0]

    slide = presentation.slides.add_empty_slide(overview_slide.layout_slide)
    slide.background.fill_format.fill_type = slides.FillType.SOLID
    slide.background.fill_format.solid_fill_color.preset_color = slides.PresetColor.YELLOW_GREEN
    slide.background.type = slides.BackgroundType.OWN_BACKGROUND

    with slides.Images.from_file("image.png") as image:
        preview_image = presentation.images.add_image(image)

    section = presentation.sections.add_section("Section 1", slide)
    section_zoom_frame = overview_slide.shapes.add_section_zoom_frame(20, 20, 300, 200, section, preview_image)

    presentation.save("presentation.pptx", slides.export.SaveFormat.PPTX)
```

## **Change a Section Zoom's Target Section**

Use [SectionZoomFrame.target_section](https://reference.aspose.com/slides/python-net/aspose.slides/sectionzoomframe/target_section/) to redirect an existing section zoom without recreating it. Choose a populated section from the same presentation's [sections](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/sections/) collection. Assigning an empty section leaves the current target unchanged, so check [Section.get_slides_list_of_section](https://reference.aspose.com/slides/python-net/aspose.slides/section/get_slides_list_of_section/) before assigning it. See [Manage Slide Sections](/slides/python-net/slide-section/) for more about sections.

The following example loads a presentation file, which must contain multiple populated sections, an existing section zoom named `Section navigation`, and a section with the unique name `Results`. It searches all slides for the zoom and finds the destination by name rather than by a collection index that can change when sections are reordered. If names are not unique, use [Section.section_id](https://reference.aspose.com/slides/python-net/aspose.slides/section/section_id/) to identify the destination instead.

```python
import aspose.slides as slides

with slides.Presentation("section-zoom.pptx") as presentation:
    zoom = None
    for slide in presentation.slides:
        for shape in slide.shapes:
            if isinstance(shape, slides.SectionZoomFrame) and shape.name == "Section navigation":
                zoom = shape
                break
        if zoom is not None:
            break

    target_section = next((section for section in presentation.sections if section.name == "Results"), None)

    if zoom is None or target_section is None:
        print("The section zoom or destination section was not found.")
    elif len(target_section.get_slides_list_of_section()) == 0:
        print("The destination section is empty.")
    else:
        if zoom.target_section is not None:
            print(f"Current section: {zoom.target_section.name}")
        zoom.target_section = target_section
        presentation.save("section-zoom-updated.pptx", slides.export.SaveFormat.PPTX)
```

## **Format Section Zoom Frames**

This example moves and resizes a section zoom to 100 by 75 points, assigns a local image named `image.png` through [ZoomObject.zoom_image](https://reference.aspose.com/slides/python-net/aspose.slides/zoomobject/zoom_image/), and applies a 2.5-point, dash-dot brown border. It enables [ZoomObject.return_to_parent](https://reference.aspose.com/slides/python-net/aspose.slides/zoomobject/return_to_parent/) to return to the originating slide after the section, disables [ZoomObject.show_background](https://reference.aspose.com/slides/python-net/aspose.slides/zoomobject/show_background/), and sets [ZoomObject.transition_duration](https://reference.aspose.com/slides/python-net/aspose.slides/zoomobject/transition_duration/) to 1.5 seconds.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    overview_slide = presentation.slides[0]

    slide = presentation.slides.add_empty_slide(overview_slide.layout_slide)
    slide.background.fill_format.fill_type = slides.FillType.SOLID
    slide.background.fill_format.solid_fill_color.preset_color = slides.PresetColor.YELLOW_GREEN
    slide.background.type = slides.BackgroundType.OWN_BACKGROUND

    section = presentation.sections.add_section("Section 1", slide)

    section_zoom_frame = overview_slide.shapes.add_section_zoom_frame(20, 20, 300, 200, section)
    section_zoom_frame.x = 100
    section_zoom_frame.y = 300
    section_zoom_frame.width = 100
    section_zoom_frame.height = 75

    with slides.Images.from_file("image.png") as image:
        preview_image = presentation.images.add_image(image)

    section_zoom_frame.zoom_image = preview_image

    section_zoom_frame.return_to_parent = True
    section_zoom_frame.show_background = False

    section_zoom_frame.line_format.fill_format.fill_type = slides.FillType.SOLID
    section_zoom_frame.line_format.fill_format.solid_fill_color.preset_color = slides.PresetColor.BROWN
    section_zoom_frame.line_format.dash_style = slides.LineDashStyle.DASH_DOT
    section_zoom_frame.line_format.width = 2.5

    section_zoom_frame.transition_duration = 1.5

    presentation.save("presentation.pptx", slides.export.SaveFormat.PPTX)
```

## **FAQ**

**How do I return to the original slide after presenting a section?**

Set [ZoomObject.return_to_parent](https://reference.aspose.com/slides/python-net/aspose.slides/zoomobject/return_to_parent/) to `True` to return to the originating slide after the target content is shown.

**How do I change the transition duration?**

Set [ZoomObject.transition_duration](https://reference.aspose.com/slides/python-net/aspose.slides/zoomobject/transition_duration/) to control the transition duration in seconds.

**Are there limits on how many zoom objects a presentation can contain?**

There is no hard API limit documented. Practical limits depend on overall presentation complexity and the viewer's performance. You can add many zoom frames, but consider file size and rendering time.
