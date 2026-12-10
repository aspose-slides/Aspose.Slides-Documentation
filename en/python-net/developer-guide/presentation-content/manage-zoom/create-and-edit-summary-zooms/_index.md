---
title: Create and Edit Summary Zooms with Python
linktitle: Summary Zooms
type: docs
weight: 30
url: /python-net/create-and-edit-summary-zooms/
keywords:
- summary zoom
- summary zoom frame
- PowerPoint navigation
- summary zoom entry
- Python
- Aspose.Slides
description: "Create a summary zoom, add or remove entries, find an entry by target section, and format its preview with Aspose.Slides for Python via .NET."
---

## **Overview**

A summary zoom provides an overview of presentation sections. During a slide show, you can use it to jump to a section, skip ahead, or revisit a topic without following the slide order.

![Selecting sections for a summary zoom](sumzoomsel.png)

For summary zoom objects, Aspose.Slides provides the [SummaryZoomFrame](https://reference.aspose.com/slides/python-net/aspose.slides/summaryzoomframe/), [SummaryZoomSection](https://reference.aspose.com/slides/python-net/aspose.slides/summaryzoomsection/), and [SummaryZoomSectionCollection](https://reference.aspose.com/slides/python-net/aspose.slides/summaryzoomsectioncollection/) classes and methods on the [ShapeCollection](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/) class.

## **Create a Summary Zoom**

Use [ShapeCollection.add_summary_zoom_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_summary_zoom_frame/) to create an overview of the presentation's sections. This example creates four sections with distinct slide backgrounds and adds a summary zoom to the first slide. The frame's position and dimensions are specified in points, and the resulting overview is saved in a PPTX presentation.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    overview_slide = presentation.slides[0]

    slide = presentation.slides.add_empty_slide(overview_slide.layout_slide)
    slide.background.fill_format.fill_type = slides.FillType.SOLID
    slide.background.fill_format.solid_fill_color.preset_color = slides.PresetColor.BROWN
    slide.background.type = slides.BackgroundType.OWN_BACKGROUND

    presentation.sections.add_section("Section 1", slide)

    slide = presentation.slides.add_empty_slide(overview_slide.layout_slide)
    slide.background.fill_format.fill_type = slides.FillType.SOLID
    slide.background.fill_format.solid_fill_color.preset_color = slides.PresetColor.AQUA
    slide.background.type = slides.BackgroundType.OWN_BACKGROUND

    presentation.sections.add_section("Section 2", slide)

    slide = presentation.slides.add_empty_slide(overview_slide.layout_slide)
    slide.background.fill_format.fill_type = slides.FillType.SOLID
    slide.background.fill_format.solid_fill_color.preset_color = slides.PresetColor.CHARTREUSE
    slide.background.type = slides.BackgroundType.OWN_BACKGROUND

    presentation.sections.add_section("Section 3", slide)

    slide = presentation.slides.add_empty_slide(overview_slide.layout_slide)
    slide.background.fill_format.fill_type = slides.FillType.SOLID
    slide.background.fill_format.solid_fill_color.preset_color = slides.PresetColor.DARK_GREEN
    slide.background.type = slides.BackgroundType.OWN_BACKGROUND

    presentation.sections.add_section("Section 4", slide)

    summary_zoom_frame = overview_slide.shapes.add_summary_zoom_frame(150, 50, 300, 200)

    presentation.save("presentation.pptx", slides.export.SaveFormat.PPTX)
```

## **Add and Remove a Summary Zoom Section**

A summary zoom stores its [SummaryZoomSection](https://reference.aspose.com/slides/python-net/aspose.slides/summaryzoomsection/) objects in [SummaryZoomFrame.summary_zoom_collection](https://reference.aspose.com/slides/python-net/aspose.slides/summaryzoomframe/summary_zoom_collection/). This example creates an overview of two sections, adds a third section using [SummaryZoomSectionCollection.add_summary_zoom_section](https://reference.aspose.com/slides/python-net/aspose.slides/summaryzoomsectioncollection/add_summary_zoom_section/), and removes the first section's entry using [SummaryZoomSectionCollection.remove_summary_zoom_section](https://reference.aspose.com/slides/python-net/aspose.slides/summaryzoomsectioncollection/remove_summary_zoom_section/). Removing the entry leaves the presentation section and its slides intact.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    overview_slide = presentation.slides[0]

    slide = presentation.slides.add_empty_slide(overview_slide.layout_slide)
    slide.background.fill_format.fill_type = slides.FillType.SOLID
    slide.background.fill_format.solid_fill_color.preset_color = slides.PresetColor.BROWN
    slide.background.type = slides.BackgroundType.OWN_BACKGROUND

    first_section = presentation.sections.add_section("Section 1", slide)

    slide = presentation.slides.add_empty_slide(overview_slide.layout_slide)
    slide.background.fill_format.fill_type = slides.FillType.SOLID
    slide.background.fill_format.solid_fill_color.preset_color = slides.PresetColor.AQUA
    slide.background.type = slides.BackgroundType.OWN_BACKGROUND

    presentation.sections.add_section("Section 2", slide)

    summary_zoom_frame = overview_slide.shapes.add_summary_zoom_frame(150, 50, 300, 200)

    slide = presentation.slides.add_empty_slide(overview_slide.layout_slide)
    slide.background.fill_format.fill_type = slides.FillType.SOLID
    slide.background.fill_format.solid_fill_color.preset_color = slides.PresetColor.CHARTREUSE
    slide.background.type = slides.BackgroundType.OWN_BACKGROUND

    third_section = presentation.sections.add_section("Section 3", slide)

    summary_zoom_frame.summary_zoom_collection.add_summary_zoom_section(third_section)

    summary_zoom_frame.summary_zoom_collection.remove_summary_zoom_section(first_section)

    presentation.save("presentation.pptx", slides.export.SaveFormat.PPTX)
```

## **Find a Summary Zoom Entry by Target Section**

This example opens `input.pptx`, a presentation with several sections and one summary zoom on the first slide. It finds the section whose [Section.name](https://reference.aspose.com/slides/python-net/aspose.slides/section/name/) is “Results” and checks that the name is unique. It then gives that section's preview a red, 4-point border and saves the presentation as `updated.pptx`.

[SummaryZoomSectionCollection.get_summary_section](https://reference.aspose.com/slides/python-net/aspose.slides/summaryzoomsectioncollection/get_summary_section/) matches the target by its [Section.section_id](https://reference.aspose.com/slides/python-net/aspose.slides/section/section_id/) regardless of its position in either collection. A section can exist in the presentation but have no entry in the selected summary zoom. In that case, the method returns `None` and leaves the collection unchanged.

```python
import aspose.slides as slides

def update_summary_zoom():
    with slides.Presentation("input.pptx") as presentation:
        sections = [section for section in presentation.sections if section.name == "Results"]
        if len(sections) != 1:
            print(f"Expected one section named 'Results'. Found {len(sections)}.")
            return

        frames = [shape for shape in presentation.slides[0].shapes if isinstance(shape, slides.SummaryZoomFrame)]
        if len(frames) != 1:
            print(f"Expected one summary zoom on the first slide. Found {len(frames)}.")
            return

        entry = frames[0].summary_zoom_collection.get_summary_section(sections[0])
        if entry is None:
            print("The 'Results' section is missing from this summary zoom.")
            return

        entry.line_format.fill_format.fill_type = slides.FillType.SOLID
        entry.line_format.fill_format.solid_fill_color.preset_color = slides.PresetColor.RED
        entry.line_format.width = 4

        presentation.save("updated.pptx", slides.export.SaveFormat.PPTX)

update_summary_zoom()
```

## **Format Summary Zoom Sections**

This example formats the first entry in [SummaryZoomFrame.summary_zoom_collection](https://reference.aspose.com/slides/python-net/aspose.slides/summaryzoomframe/summary_zoom_collection/), using the zero-based index `0`. It requires a local image named `image.png` for [ZoomObject.zoom_image](https://reference.aspose.com/slides/python-net/aspose.slides/zoomobject/zoom_image/), applies a 1.5-point, dash-dot black border, and sets [ZoomObject.transition_duration](https://reference.aspose.com/slides/python-net/aspose.slides/zoomobject/transition_duration/) to 1.5 seconds. Setting [ZoomObject.return_to_parent](https://reference.aspose.com/slides/python-net/aspose.slides/zoomobject/return_to_parent/) to `False` disables the automatic return to the summary slide for this entry.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    overview_slide = presentation.slides[0]

    slide = presentation.slides.add_empty_slide(overview_slide.layout_slide)
    slide.background.fill_format.fill_type = slides.FillType.SOLID
    slide.background.fill_format.solid_fill_color.preset_color = slides.PresetColor.BROWN
    slide.background.type = slides.BackgroundType.OWN_BACKGROUND

    presentation.sections.add_section("Section 1", slide)

    slide = presentation.slides.add_empty_slide(overview_slide.layout_slide)
    slide.background.fill_format.fill_type = slides.FillType.SOLID
    slide.background.fill_format.solid_fill_color.preset_color = slides.PresetColor.AQUA
    slide.background.type = slides.BackgroundType.OWN_BACKGROUND

    presentation.sections.add_section("Section 2", slide)

    summary_zoom_frame = overview_slide.shapes.add_summary_zoom_frame(150, 50, 300, 200)

    summary_section = summary_zoom_frame.summary_zoom_collection[0]

    with slides.Images.from_file("image.png") as image:
        preview_image = presentation.images.add_image(image)

    summary_section.zoom_image = preview_image
    summary_section.return_to_parent = False

    summary_section.line_format.fill_format.fill_type = slides.FillType.SOLID
    summary_section.line_format.fill_format.solid_fill_color.preset_color = slides.PresetColor.BLACK
    summary_section.line_format.dash_style = slides.LineDashStyle.DASH_DOT
    summary_section.line_format.width = 1.5

    summary_section.transition_duration = 1.5

    presentation.save("presentation.pptx", slides.export.SaveFormat.PPTX)
```

## **FAQ**

**How do I return to the summary slide after presenting a section?**

Set [ZoomObject.return_to_parent](https://reference.aspose.com/slides/python-net/aspose.slides/zoomobject/return_to_parent/) to `True` to return to the originating slide after the target content is shown.

**How do I change the transition duration?**

Set [ZoomObject.transition_duration](https://reference.aspose.com/slides/python-net/aspose.slides/zoomobject/transition_duration/) to control the transition duration in seconds.

**Are there limits on how many zoom objects a presentation can contain?**

There is no hard API limit documented. Practical limits depend on overall presentation complexity and the viewer's performance. You can add many zoom frames, but consider file size and rendering time.
