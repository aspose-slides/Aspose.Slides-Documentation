---
title: Manage PowerPoint Slide Master Collections in Python
linktitle: Manage Slide Master Collections
type: docs
weight: 20
url: /python-net/manage-slide-master-collections/
keywords:
- slide master
- master slide
- multiple slide masters
- clone slide master
- compare slide masters
- remove unused slide masters
- PowerPoint
- Python
- Aspose.Slides
description: "Use Aspose.Slides for Python via .NET to clone PowerPoint slide masters across presentations, add masters for new sections, compare designs, and remove unused masters."
---

## **Overview**

A presentation can use several slide masters, each with its own [theme](/slides/python-net/presentation-theme/) and [layouts](/slides/python-net/slide-layout/). A slide uses a master through its layout. To give a new section a different design, add a master and choose a layout from that master for the new slides. To edit a shared design, see [Customize Slide Masters](/slides/python-net/customize-slide-masters/).

## **Access Slide Masters**

Use [Presentation.masters](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/masters/) to access the [MasterSlideCollection](https://reference.aspose.com/slides/python-net/aspose.slides/masterslidecollection/) for a presentation. The examples use `masters[0]` for the first master. To identify the master used by a particular slide, follow its [layout_slide](https://reference.aspose.com/slides/python-net/aspose.slides/slide/layout_slide/) to [master_slide](https://reference.aspose.com/slides/python-net/aspose.slides/layoutslide/master_slide/).

## **Clone a Slide Master to Another Presentation**

Use [MasterSlideCollection.add_clone](https://reference.aspose.com/slides/python-net/aspose.slides/masterslidecollection/add_clone/) to copy a master slide into another presentation. This example copies the first master from `source.pptx` into an existing `destination.pptx`. Existing slides keep their original layouts.

```python
import aspose.slides as slides

with slides.Presentation("source.pptx") as source_presentation:
    with slides.Presentation("destination.pptx") as destination_presentation:
        source_master_slide = source_presentation.masters[0]
        cloned_master_slide = destination_presentation.masters.add_clone(source_master_slide)

        destination_presentation.save("destination-with-master.pptx", slides.export.SaveFormat.PPTX)
```

If you need to clone normal slides together with their master, see [Clone Slides](/slides/python-net/clone-slides/).

## **Add Multiple Slide Masters**

A presentation can contain multiple master slides. This is useful when different sections require different branding, page structure, or theme settings.

![PowerPoint commands for inserting and managing master slides](slide-master_9.jpg)

The following example clones the first master in `presentation.pptx`, gives the clone a different background, and adds a slide that uses the new design. It copies the blank layout to the new master, falling back to the first layout if the original master has no blank layout.

```python
import aspose.slides as slides

with slides.Presentation("presentation.pptx") as presentation:
    default_master_slide = presentation.masters[0]
    section_master_slide = presentation.masters.add_clone(default_master_slide)

    section_master_slide.background.type = slides.BackgroundType.OWN_BACKGROUND
    section_master_slide.background.fill_format.fill_type = slides.FillType.SOLID
    section_master_slide.background.fill_format.solid_fill_color.preset_color = slides.PresetColor.LIGHT_STEEL_BLUE

    source_blank_layout = default_master_slide.layout_slides.get_by_type(slides.SlideLayoutType.BLANK)
    if source_blank_layout is None:
        source_blank_layout = default_master_slide.layout_slides[0]
    section_blank_layout = section_master_slide.layout_slides.add_clone(source_blank_layout)

    presentation.slides.add_empty_slide(section_blank_layout)
    presentation.save("presentation-with-multiple-masters.pptx", slides.export.SaveFormat.PPTX)
```

## **Compare Slide Masters**

Master slides can be compared with the [equals](https://reference.aspose.com/slides/python-net/aspose.slides/baseslide/equals/) method inherited from [BaseSlide](https://reference.aspose.com/slides/python-net/aspose.slides/baseslide/). The comparison checks structure and static content, such as shapes, text, formatting, animations, and other slide settings. It does not compare unique identifiers, such as slide IDs, or dynamic placeholder values, such as the current date.

The example compares every master in `first.pptx` with every master in `second.pptx`. It prints the zero-based indices of each matching pair. If no masters match, it prints nothing.

```python
import aspose.slides as slides

with slides.Presentation("first.pptx") as first_presentation:
    with slides.Presentation("second.pptx") as second_presentation:
        first_presentation_master_count = len(first_presentation.masters)
        second_presentation_master_count = len(second_presentation.masters)

        for first_master_index in range(first_presentation_master_count):
            for second_master_index in range(second_presentation_master_count):
                first_master_slide = first_presentation.masters[first_master_index]
                second_master_slide = second_presentation.masters[second_master_index]
                are_master_slides_equal = first_master_slide.equals(second_master_slide)

                if are_master_slides_equal:
                    print(f"first.pptx master #{first_master_index} equals second.pptx master #{second_master_index}")
```

For more information, see [Compare Presentation Slides](/slides/python-net/compare-slides/).

## **Remove Unused Master Slides**

Presentations sometimes contain master slides that are no longer used by any normal slides. Removing unused masters can reduce file size and simplify template maintenance.

Use [MasterSlideCollection.remove_unused](https://reference.aspose.com/slides/python-net/aspose.slides/masterslidecollection/remove_unused/) to remove unused masters from `presentation.pptx`. Setting `ignore_preserve_field` to `True` also removes unused masters marked for preservation. Set it to `False` to keep those masters.

```python
import aspose.slides as slides

with slides.Presentation("presentation.pptx") as presentation:
    presentation.masters.remove_unused(ignore_preserve_field=True)
    presentation.save("presentation-clean.pptx", slides.export.SaveFormat.PPTX)
```

Alternatively, save a cleaned copy with the low-code [Compress.remove_unused_master_slides](https://reference.aspose.com/slides/python-net/aspose.slides.lowcode/compress/remove_unused_master_slides/) method:

```python
import aspose.slides as slides

with slides.Presentation("presentation.pptx") as presentation:
    slides.lowcode.Compress.remove_unused_master_slides(presentation)
    presentation.save("presentation-clean.pptx", slides.export.SaveFormat.PPTX)
```

## **FAQ**

**Can one presentation contain several slide masters?**

Yes. A presentation can contain several slide masters. Use multiple masters when different sections need different designs or branding.

**Can I delete a master slide that is still used?**

No. A master slide that has dependent slides cannot be safely removed directly. First move those slides to layouts under another master, or use an unused-master cleanup method that removes only masters that are not in use.
