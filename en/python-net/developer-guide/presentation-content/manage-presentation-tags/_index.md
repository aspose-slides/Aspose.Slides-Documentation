---
title: Read and Write PowerPoint Tags in Python
linktitle: Presentation Tags
type: docs
weight: 301
url: /python-net/manage-presentation-tags/
aliases:
- /python-net/managing-tags-and-custom-data/
keywords:
- presentation tags
- slide tags
- shape tags
- key-value metadata
- PowerPoint
- PPTX
- Python
- Aspose.Slides
description: "Write and retrieve named PowerPoint tags on presentations, slides, and shapes with Aspose.Slides for Python via .NET. List or remove tags and understand PDF export limitations."
---

## **Overview**

Tags store named string values on a presentation, slide, or shape. For example, a document catalogue can filter presentations by a `COUNTRY` tag, while an application can use a shape tag to identify a customer record. Each object has its own [tag collection](https://reference.aspose.com/slides/python-net/aspose.slides/customdata/tags/).

## **Add a Tag to a Presentation**

Use [TagCollection.add](https://reference.aspose.com/slides/python-net/aspose.slides/tagcollection/add/) to assign a value to a named tag in the presentation's custom data. Calling the method with the same name updates an existing tag. Save the presentation to keep the value for the next time you open it.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    tags = presentation.custom_data.tags
    tags.add("COUNTRY", "Canada")

    presentation.save("tagged.pptx", slides.export.SaveFormat.PPTX)
```

## **Get Values of Tags**

Open `tagged.pptx` and use [TagCollection.index_of_name](https://reference.aspose.com/slides/python-net/aspose.slides/tagcollection/index_of_name/) to find the `COUNTRY` tag before reading its value with [TagCollection.get_value_by_index](https://reference.aspose.com/slides/python-net/aspose.slides/tagcollection/get_value_by_index/). The example prints `Canada` for the file created above. It also reads [document keywords](https://reference.aspose.com/slides/python-net/aspose.slides/documentproperties/keywords/), a separate file-level property that may be empty.

```python
import aspose.slides as slides

with slides.Presentation("tagged.pptx") as presentation:
    tags = presentation.custom_data.tags
    tag_index = tags.index_of_name("COUNTRY")
    if tag_index >= 0:
        print(tags.get_value_by_index(tag_index))
    else:
        print("The presentation has no COUNTRY tag.")

    keywords = presentation.document_properties.keywords
    print(f"Document keywords: {keywords or ''}")
```

## **Add a Tag to a Slide or Shape**

To classify a slide, use [BaseSlide.custom_data](https://reference.aspose.com/slides/python-net/aspose.slides/baseslide/custom_data/) to access its [tags](https://reference.aspose.com/slides/python-net/aspose.slides/customdata/tags/) collection. This example marks the first slide as a summary.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    slide.custom_data.tags.add("ROLE", "Summary")

    presentation.save("tagged_slide.pptx", slides.export.SaveFormat.PPTX)
```

To identify an individual shape, use [Shape.custom_data](https://reference.aspose.com/slides/python-net/aspose.slides/shape/custom_data/) to access its [tags](https://reference.aspose.com/slides/python-net/aspose.slides/customdata/tags/) collection. Here the rectangle displays a label and stores the customer record identifier in a tag that an application can read later.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 10, 10, 100, 50)
    shape.text_frame.text = "Customer"
    shape.custom_data.tags.add("RECORD_ID", "CRM-4281")
    
    presentation.save("tagged_shape.pptx", slides.export.SaveFormat.PPTX)
```

## **Limitations**

Tags added through the [CustomData.tags](https://reference.aspose.com/slides/python-net/aspose.slides/customdata/tags/) collection are stored only in the PowerPoint file. They are **not** transferred to the PDF tag structure when the presentation is exported to PDF. Consequently, a custom identifier assigned as a tag cannot be retrieved from the tagged PDF.

For a shape, you can store a custom identifier in its [alternative text](https://reference.aspose.com/slides/python-net/aspose.slides/shape/alternative_text/) (for example, `shape.alternative_text = "MyId"`). After exporting to PDF, the Alt Text may appear in the PDF tag structure.

## **FAQ**

**Can I remove all tags from a presentation, slide, or shape in one operation?**

Yes. The [tag collection](https://reference.aspose.com/slides/python-net/aspose.slides/tagcollection/) supports a [clear](https://reference.aspose.com/slides/python-net/aspose.slides/tagcollection/clear/) operation that deletes all key-value pairs at once.

**How do I delete a single tag by its name without iterating over the whole collection?**

Use [remove](https://reference.aspose.com/slides/python-net/aspose.slides/tagcollection/remove/) on [TagCollection](https://reference.aspose.com/slides/python-net/aspose.slides/tagcollection/) to delete the tag by its key.

**How can I retrieve the complete list of tag names for analytics or filtering?**

Use [get_names_of_tags](https://reference.aspose.com/slides/python-net/aspose.slides/tagcollection/get_names_of_tags/) on the [tag collection](https://reference.aspose.com/slides/python-net/aspose.slides/tagcollection/); it returns an array of all tag names.
