---
title: Manage Custom XML Parts in PowerPoint Presentations in Python
linktitle: Custom XML Parts
type: docs
weight: 302
url: /python-net/manage-custom-xml-parts/
keywords:
- custom XML part
- XML metadata
- ItemId
- shared XML
- PowerPoint
- PPTX
- Python
- Aspose.Slides
description: "Add, read, update, and remove custom XML parts on PowerPoint presentations, slides, and shapes in Python. Identify shared parts before editing them."
---

## **Overview**

A custom XML part stores an XML document inside a PPTX file. The package uses Office Open XML relationships to associate the part with a presentation, slide, or shape. Use a presentation-level part for document-wide data, such as a workflow record. Attach a part to a slide or shape when the data describes that object.

The [CustomData.custom_xml_parts](https://reference.aspose.com/slides/python-net/aspose.slides/customdata/custom_xml_parts/) property returns the collection of custom XML parts associated with a particular presentation object. For example:

- `presentation.custom_data.custom_xml_parts` contains custom XML parts associated with the presentation itself.
- `slide.custom_data.custom_xml_parts` contains custom XML parts associated with a specific slide.
- `shape.custom_data.custom_xml_parts` contains custom XML parts associated with a specific shape.

Use [Presentation.all_custom_xml_parts](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/all_custom_xml_parts/) when you need to inspect all custom XML parts in the presentation regardless of where they are associated.

## **Add a Custom XML Part to a Presentation**

Use [CustomXmlPartCollection.add](https://reference.aspose.com/slides/python-net/aspose.slides/customxmlpartcollection/add/) to add XML data to a custom XML part collection. The XML must be valid and non-empty.

The example stores a document ID and workflow state in [Presentation.custom_data](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/custom_data/) and assigns a new [item_id](https://reference.aspose.com/slides/python-net/aspose.slides/customxmlpart/item_id/) to the part before saving the PPTX.

```python
import uuid
import aspose.slides as slides

custom_xml_content = (
    '<?xml version="1.0" encoding="UTF-8"?>'
    '<metadata xmlns="urn:example:metadata">'
    '<documentId>DOC-1001</documentId>'
    '<workflowState>Draft</workflowState>'
    '</metadata>'
)

with slides.Presentation() as presentation:
    custom_xml_part = presentation.custom_data.custom_xml_parts.add(custom_xml_content)

    # add assigns an identifier automatically. Set a specific GUID only when required.
    custom_xml_part.item_id = uuid.uuid4()

    presentation.save("presentation_with_custom_xml.pptx", slides.export.SaveFormat.PPTX)
```

The `add` method can also accept XML as a byte array or stream, which is useful when XML content is already available in binary form.

## **Add a Custom XML Part to a Slide or Shape**

Custom XML data can be associated with a specific slide or shape instead of the whole presentation. This is useful when metadata describes only one object, such as a template key, external record identifier, or binding information.

Call [CustomXmlPartCollection.add](https://reference.aspose.com/slides/python-net/aspose.slides/customxmlpartcollection/add/) on each object's collection to store the template key with the slide and the customer record ID with the shape.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    slide.custom_data.custom_xml_parts.add(
        '<slideMetadata xmlns="urn:example:slides">'
        '<templateKey>TitleSlide</templateKey>'
        '</slideMetadata>'
    )

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 50, 50, 250, 80)

    shape.text_frame.text = "Customer data"
    shape.custom_data.custom_xml_parts.add(
        '<shapeMetadata xmlns="urn:example:shapes">'
        '<recordId>CRM-4281</recordId>'
        '</shapeMetadata>'
    )

    presentation.save("object_custom_xml.pptx", slides.export.SaveFormat.PPTX)
```

The level at which a part is added determines which object's `custom_data.custom_xml_parts` collection contains the relationship to that part. Presentation-level data is appropriate for document-wide metadata, slide-level data for information that belongs to a particular slide, and shape-level data for metadata tied to an individual shape.

## **List and Audit All Custom XML Parts**

Use [Presentation.all_custom_xml_parts](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/all_custom_xml_parts/) to retrieve all custom XML parts from a presentation. Each [CustomXmlPart](https://reference.aspose.com/slides/python-net/aspose.slides/customxmlpart/) exposes its identifier, XML content, and associated namespace schemas.

For each part in `presentation.pptx`, the example prints its [item_id](https://reference.aspose.com/slides/python-net/aspose.slides/customxmlpart/item_id/), its XML as text from [xml_as_string](https://reference.aspose.com/slides/python-net/aspose.slides/customxmlpart/xml_as_string/), and any entries in [namespace_schemas](https://reference.aspose.com/slides/python-net/aspose.slides/customxmlpart/namespace_schemas/).

```python
import aspose.slides as slides

with slides.Presentation("presentation.pptx") as presentation:
    for custom_xml_part in presentation.all_custom_xml_parts:
        print("ItemId: " + str(custom_xml_part.item_id))
        print("XML:")
        print(custom_xml_part.xml_as_string)

        for namespace_schema in custom_xml_part.namespace_schemas:
            print("Namespace schema: " + namespace_schema)

        print()
```

[CustomXmlPart.namespace_schemas](https://reference.aspose.com/slides/python-net/aspose.slides/customxmlpart/namespace_schemas/) returns the XML schemas associated with the custom XML part. This information can be useful when auditing presentations that contain XML produced by external systems.

## **Read and Update XML Content and ItemId**

Use [CustomXmlPart.xml_as_string](https://reference.aspose.com/slides/python-net/aspose.slides/customxmlpart/xml_as_string/) to work with XML as a UTF-8 string, or [CustomXmlPart.xml_data](https://reference.aspose.com/slides/python-net/aspose.slides/customxmlpart/xml_data/) to work with the raw XML bytes. Both properties can be read and updated.

The [CustomXmlPart.item_id](https://reference.aspose.com/slides/python-net/aspose.slides/customxmlpart/item_id/) property contains the GUID that identifies the custom XML part in the Office Open XML document. It can also be changed when an integration requires a new identifier.

This example prints the first part’s existing XML, sets [xml_as_string](https://reference.aspose.com/slides/python-net/aspose.slides/customxmlpart/xml_as_string/) to a record whose workflow state is `Approved`, and prints the updated bytes as UTF-8 text. It saves the part with a new identifier.

```python
import uuid
import aspose.slides as slides

with slides.Presentation("presentation.pptx") as presentation:
    parts = presentation.all_custom_xml_parts
    if not parts:
        print("The presentation has no custom XML parts.")
    else:
        custom_xml_part = parts[0]

        # Read the current XML as text.
        current_xml_content = custom_xml_part.xml_as_string
        print(current_xml_content)

        # Update the XML as a UTF-8 string.
        custom_xml_part.xml_as_string = (
            '<metadata xmlns="urn:example:metadata">'
            '<documentId>DOC-1001</documentId>'
            '<workflowState>Approved</workflowState>'
            '</metadata>'
        )

        # xml_data provides the same XML content as raw bytes.
        custom_xml_data = custom_xml_part.xml_data
        print(custom_xml_data.decode("utf-8"))

        # Replace the identifier when required by the integration.
        custom_xml_part.item_id = uuid.uuid4()

        presentation.save("updated_custom_xml.pptx", slides.export.SaveFormat.PPTX)
```

When assigning `xml_as_string` or `xml_data`, provide valid, non-empty XML. Use one representation or the other depending on whether the application works primarily with strings or byte data.

## **Remove a Custom XML Part**

Aspose.Slides provides several ways to remove custom XML data:

- [CustomXmlPart.remove](https://reference.aspose.com/slides/python-net/aspose.slides/customxmlpart/remove/) removes the custom XML part from the presentation.
- [CustomXmlPartCollection.remove](https://reference.aspose.com/slides/python-net/aspose.slides/customxmlpartcollection/remove/) removes a specific part from a custom XML part collection.
- [CustomXmlPartCollection.remove_at](https://reference.aspose.com/slides/python-net/aspose.slides/customxmlpartcollection/remove_at/) removes the part at a specified collection index.
- [CustomXmlPartCollection.clear](https://reference.aspose.com/slides/python-net/aspose.slides/customxmlpartcollection/clear/) removes all parts from a specific collection.

The example passes the first presentation-level part to [CustomXmlPartCollection.remove](https://reference.aspose.com/slides/python-net/aspose.slides/customxmlpartcollection/remove/) and saves the edited presentation.

```python
import aspose.slides as slides

with slides.Presentation("presentation.pptx") as presentation:
    custom_xml_parts = presentation.custom_data.custom_xml_parts

    if len(custom_xml_parts) > 0:
        custom_xml_part = custom_xml_parts[0]
        custom_xml_parts.remove(custom_xml_part)

    presentation.save("custom_xml_removed.pptx", slides.export.SaveFormat.PPTX)
```

If you already have a `CustomXmlPart` and want to remove that part from the presentation rather than addressing a particular collection, call `custom_xml_part.remove()`.

To remove the first presentation-level part by index, check that the collection contains an item, call [CustomXmlPartCollection.remove_at](https://reference.aspose.com/slides/python-net/aspose.slides/customxmlpartcollection/remove_at/) with index zero, and save the edited file.

```python
import aspose.slides as slides

with slides.Presentation("presentation.pptx") as presentation:
    parts = presentation.custom_data.custom_xml_parts
    if len(parts) > 0:
        parts.remove_at(0)

    presentation.save("custom_xml_removed_by_index.pptx", slides.export.SaveFormat.PPTX)
```

## **Clear All Custom XML Parts from a Collection**

Call [CustomXmlPartCollection.clear](https://reference.aspose.com/slides/python-net/aspose.slides/customxmlpartcollection/clear/) on the first slide's collection to remove all XML parts associated with that slide.

```python
import aspose.slides as slides

with slides.Presentation("presentation.pptx") as presentation:
    presentation.slides[0].custom_data.custom_xml_parts.clear()

    presentation.save("slide_custom_xml_cleared.pptx", slides.export.SaveFormat.PPTX)
```

`clear` affects only the selected collection. For example, clearing a slide's collection does not clear the presentation-level or shape-level collections.

To remove every custom XML part in the presentation, iterate through [Presentation.all_custom_xml_parts](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/all_custom_xml_parts/) and call [CustomXmlPart.remove](https://reference.aspose.com/slides/python-net/aspose.slides/customxmlpart/remove/) on each part.

```python
import aspose.slides as slides

with slides.Presentation("presentation.pptx") as presentation:
    for custom_xml_part in presentation.all_custom_xml_parts:
        custom_xml_part.remove()

    presentation.save("all_custom_xml_removed.pptx", slides.export.SaveFormat.PPTX)
```

## **Handle Linked or Shared Custom XML Parts**

In an Office Open XML presentation, the same custom XML part can be referenced from more than one presentation object. For example, an existing file can contain relationships from multiple slides or shapes to the same underlying custom XML part.

A shared part should be treated as one data object with multiple references:

- Updating its `xml_as_string`, `xml_data`, or `item_id` changes the underlying custom XML part, so the change applies wherever that part is referenced.
- `item_id` can be used to identify the same custom XML part while auditing object-level collections.
- Removing a part from a specific `custom_xml_parts` collection removes it from that collection. Use `CustomXmlPart.remove()` when the part itself should be removed from the presentation.
- Before deleting or replacing a shared part, inspect the object-level collections to determine whether other slides or shapes still reference it.

The `add` overloads create a new custom XML part from XML content; they do not accept an existing `CustomXmlPart`. Therefore, shared relationships are most commonly encountered when loading presentations that already contain them.

The example groups presentation, slide, and shape references by [CustomXmlPart.item_id](https://reference.aspose.com/slides/python-net/aspose.slides/customxmlpart/item_id/) and prints the owners of each part referenced from more than one place.

```python
import aspose.slides as slides

with slides.Presentation("presentation.pptx") as presentation:
    references_by_item_id = {}

    def register_custom_xml_parts(owner_name, custom_xml_parts):
        for custom_xml_part in custom_xml_parts:
            references_by_item_id.setdefault(custom_xml_part.item_id, []).append(owner_name)

    register_custom_xml_parts("Presentation", presentation.custom_data.custom_xml_parts)

    for slide_index, slide in enumerate(presentation.slides):
        register_custom_xml_parts(
            "Slide " + str(slide_index + 1),
            slide.custom_data.custom_xml_parts
        )

        for shape_index, shape in enumerate(slide.shapes):
            register_custom_xml_parts(
                "Slide " + str(slide_index + 1) + ", shape " + str(shape_index),
                shape.custom_data.custom_xml_parts
            )

    for item_id, owner_names in references_by_item_id.items():
        if len(owner_names) > 1:
            print("Shared custom XML part: " + str(item_id))

            for owner_name in owner_names:
                print("  Referenced by: " + owner_name)
```

This type of audit is useful before modifying or deleting custom XML data in presentations created by external systems, because the same metadata part may participate in more than one relationship.

## **FAQ**

**How can I find all custom XML parts regardless of where they are stored?**

Use [Presentation.all_custom_xml_parts](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/all_custom_xml_parts/) to retrieve all custom XML parts in the presentation.

**Should I use `xml_as_string` or `xml_data` to update a custom XML part?**

Use `xml_as_string` when the application works with UTF-8 XML text. Use `xml_data` when the XML is already available as a byte array or when binary-oriented processing is more convenient. Both properties represent the XML content of the same custom XML part.
