---
title: Manage Custom XML Parts in PowerPoint Presentations in .NET
linktitle: Custom XML Parts
type: docs
weight: 302
url: /net/manage-custom-xml-parts/
keywords:
- custom XML part
- XML metadata
- ItemId
- shared XML
- PowerPoint
- PPTX
- .NET
- C#
- Aspose.Slides
description: "Add, read, update, and remove custom XML parts on PowerPoint presentations, slides, and shapes in C#. Identify shared parts before editing them."
---

## **Overview**

A custom XML part stores an XML document inside a PPTX file. The package uses Office Open XML relationships to associate the part with a presentation, slide, or shape. Use a presentation-level part for document-wide data, such as a workflow record. Attach a part to a slide or shape when the data describes that object.

The [ICustomData.CustomXmlParts](https://reference.aspose.com/slides/net/aspose.slides/icustomdata/customxmlparts/) property returns the collection of custom XML parts associated with a particular presentation object. For example:

- `presentation.CustomData.CustomXmlParts` contains custom XML parts associated with the presentation itself.
- `slide.CustomData.CustomXmlParts` contains custom XML parts associated with a specific slide.
- `shape.CustomData.CustomXmlParts` contains custom XML parts associated with a specific shape.

Use [Presentation.AllCustomXmlParts](https://reference.aspose.com/slides/net/aspose.slides/presentation/allcustomxmlparts/) when you need to inspect all custom XML parts in the presentation regardless of where they are associated.

## **Add a Custom XML Part to a Presentation**

Use [ICustomXmlPartCollection.Add](https://reference.aspose.com/slides/net/aspose.slides/icustomxmlpartcollection/add/) to add XML data to a custom XML part collection. The XML must be valid and non-empty.

The example stores a document ID and workflow state in [Presentation.CustomData](https://reference.aspose.com/slides/net/aspose.slides/presentation/customdata/) and assigns a new [ItemId](https://reference.aspose.com/slides/net/aspose.slides/icustomxmlpart/itemid/) to the part before saving the PPTX.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;

var customXmlContent =
    "<?xml version=\"1.0\" encoding=\"UTF-8\"?>" +
    "<metadata xmlns=\"urn:example:metadata\">" +
        "<documentId>DOC-1001</documentId>" +
        "<workflowState>Draft</workflowState>" +
    "</metadata>";

using var presentation = new Presentation();
var customXmlPart = presentation.CustomData.CustomXmlParts.Add(customXmlContent);

// Add assigns an identifier automatically. Set a specific GUID only when required.
customXmlPart.ItemId = Guid.NewGuid();

presentation.Save("presentation_with_custom_xml.pptx", SaveFormat.Pptx);
```

The `Add` method can also accept XML as a byte array or stream, which is useful when XML content is already available in binary form.

## **Add a Custom XML Part to a Slide or Shape**

Custom XML data can be associated with a specific slide or shape instead of the whole presentation. This is useful when metadata describes only one object, such as a template key, external record identifier, or binding information.

Call [ICustomXmlPartCollection.Add](https://reference.aspose.com/slides/net/aspose.slides/icustomxmlpartcollection/add/) on each object's collection to store the template key with the slide and the customer record ID with the shape.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

slide.CustomData.CustomXmlParts.Add(
    "<slideMetadata xmlns=\"urn:example:slides\">" +
        "<templateKey>TitleSlide</templateKey>" +
    "</slideMetadata>");

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 50, 50, 250, 80);

shape.TextFrame.Text = "Customer data";
shape.CustomData.CustomXmlParts.Add(
    "<shapeMetadata xmlns=\"urn:example:shapes\">" +
        "<recordId>CRM-4281</recordId>" +
    "</shapeMetadata>");

presentation.Save("object_custom_xml.pptx", SaveFormat.Pptx);
```

The level at which a part is added determines which object's `CustomData.CustomXmlParts` collection contains the relationship to that part. Presentation-level data is appropriate for document-wide metadata, slide-level data for information that belongs to a particular slide, and shape-level data for metadata tied to an individual shape.

## **List and Audit All Custom XML Parts**

Use [Presentation.AllCustomXmlParts](https://reference.aspose.com/slides/net/aspose.slides/presentation/allcustomxmlparts/) to retrieve all custom XML parts from a presentation. Each [ICustomXmlPart](https://reference.aspose.com/slides/net/aspose.slides/icustomxmlpart/) exposes its identifier, XML content, and associated namespace schemas.

For each part in `presentation.pptx`, the example prints its [ItemId](https://reference.aspose.com/slides/net/aspose.slides/icustomxmlpart/itemid/), its XML as text from [XmlAsString](https://reference.aspose.com/slides/net/aspose.slides/icustomxmlpart/xmlasstring/), and any entries in [NamespaceSchemas](https://reference.aspose.com/slides/net/aspose.slides/icustomxmlpart/namespaceschemas/).

```csharp
using System;
using Aspose.Slides;

using var presentation = new Presentation("presentation.pptx");

foreach (var customXmlPart in presentation.AllCustomXmlParts)
{
    Console.WriteLine("ItemId: " + customXmlPart.ItemId);
    Console.WriteLine("XML:");
    Console.WriteLine(customXmlPart.XmlAsString);

    foreach (var namespaceSchema in customXmlPart.NamespaceSchemas)
    {
        Console.WriteLine("Namespace schema: " + namespaceSchema);
    }

    Console.WriteLine();
}
```

[ICustomXmlPart.NamespaceSchemas](https://reference.aspose.com/slides/net/aspose.slides/icustomxmlpart/namespaceschemas/) returns the XML schemas associated with the custom XML part. This information can be useful when auditing presentations that contain XML produced by external systems.

## **Read and Update XML Content and ItemId**

Use [ICustomXmlPart.XmlAsString](https://reference.aspose.com/slides/net/aspose.slides/icustomxmlpart/xmlasstring/) to work with XML as a UTF-8 string, or [ICustomXmlPart.XmlData](https://reference.aspose.com/slides/net/aspose.slides/icustomxmlpart/xmldata/) to work with the raw XML bytes. Both properties can be read and updated.

The [ICustomXmlPart.ItemId](https://reference.aspose.com/slides/net/aspose.slides/icustomxmlpart/itemid/) property contains the GUID that identifies the custom XML part in the Office Open XML document. It can also be changed when an integration requires a new identifier.

This example prints the first part’s existing XML, sets [XmlAsString](https://reference.aspose.com/slides/net/aspose.slides/icustomxmlpart/xmlasstring/) to a record whose workflow state is `Approved`, and prints the updated bytes as UTF-8 text. It saves the part with a new identifier.

```csharp
using System;
using System.Text;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("presentation.pptx");
var parts = presentation.AllCustomXmlParts;
if (parts.Length == 0)
{
    Console.WriteLine("The presentation has no custom XML parts.");
    return;
}

var customXmlPart = parts[0];

// Read the current XML as text.
var currentXmlContent = customXmlPart.XmlAsString;
Console.WriteLine(currentXmlContent);

// Update the XML as a UTF-8 string.
customXmlPart.XmlAsString =
    "<metadata xmlns=\"urn:example:metadata\">" +
        "<documentId>DOC-1001</documentId>" +
        "<workflowState>Approved</workflowState>" +
    "</metadata>";

// XmlData provides the same XML content as raw bytes.
var customXmlData = customXmlPart.XmlData;
Console.WriteLine(Encoding.UTF8.GetString(customXmlData));

// Replace the identifier when required by the integration.
customXmlPart.ItemId = Guid.NewGuid();

presentation.Save("updated_custom_xml.pptx", SaveFormat.Pptx);
```

When assigning `XmlAsString` or `XmlData`, provide valid, non-empty XML. Use one representation or the other depending on whether the application works primarily with strings or byte data.

## **Remove a Custom XML Part**

Aspose.Slides provides several ways to remove custom XML data:

- [ICustomXmlPart.Remove](https://reference.aspose.com/slides/net/aspose.slides/icustomxmlpart/remove/) removes the custom XML part from the presentation.
- [ICustomXmlPartCollection.Remove](https://reference.aspose.com/slides/net/aspose.slides/icustomxmlpartcollection/remove/) removes a specific part from a custom XML part collection.
- [ICustomXmlPartCollection.RemoveAt](https://reference.aspose.com/slides/net/aspose.slides/icustomxmlpartcollection/removeat/) removes the part at a specified collection index.
- [ICustomXmlPartCollection.Clear](https://reference.aspose.com/slides/net/aspose.slides/icustomxmlpartcollection/clear/) removes all parts from a specific collection.

The example passes the first presentation-level part to [ICustomXmlPartCollection.Remove](https://reference.aspose.com/slides/net/aspose.slides/icustomxmlpartcollection/remove/) and saves the edited presentation.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("presentation.pptx");
var customXmlParts = presentation.CustomData.CustomXmlParts;

if (customXmlParts.Count > 0)
{
    var customXmlPart = customXmlParts[0];
    customXmlParts.Remove(customXmlPart);
}

presentation.Save("custom_xml_removed.pptx", SaveFormat.Pptx);
```

If you already have an `ICustomXmlPart` and want to remove that part from the presentation rather than addressing a particular collection, call `customXmlPart.Remove()`.

To remove the first presentation-level part by index, check that the collection contains an item, call [ICustomXmlPartCollection.RemoveAt](https://reference.aspose.com/slides/net/aspose.slides/icustomxmlpartcollection/removeat/) with index zero, and save the edited file.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("presentation.pptx");
var parts = presentation.CustomData.CustomXmlParts;
if (parts.Count > 0)
{
    parts.RemoveAt(0);
}

presentation.Save("custom_xml_removed_by_index.pptx", SaveFormat.Pptx);
```

## **Clear All Custom XML Parts from a Collection**

Call [ICustomXmlPartCollection.Clear](https://reference.aspose.com/slides/net/aspose.slides/icustomxmlpartcollection/clear/) on the first slide's collection to remove all XML parts associated with that slide.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("presentation.pptx");
presentation.Slides[0].CustomData.CustomXmlParts.Clear();

presentation.Save("slide_custom_xml_cleared.pptx", SaveFormat.Pptx);
```

`Clear` affects only the selected collection. For example, clearing a slide's collection does not clear the presentation-level or shape-level collections.

To remove every custom XML part in the presentation, iterate through [Presentation.AllCustomXmlParts](https://reference.aspose.com/slides/net/aspose.slides/presentation/allcustomxmlparts/) and call [ICustomXmlPart.Remove](https://reference.aspose.com/slides/net/aspose.slides/icustomxmlpart/remove/) on each part.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("presentation.pptx");

foreach (var customXmlPart in presentation.AllCustomXmlParts)
{
    customXmlPart.Remove();
}

presentation.Save("all_custom_xml_removed.pptx", SaveFormat.Pptx);
```

## **Handle Linked or Shared Custom XML Parts**

In an Office Open XML presentation, the same custom XML part can be referenced from more than one presentation object. For example, an existing file can contain relationships from multiple slides or shapes to the same underlying custom XML part.

A shared part should be treated as one data object with multiple references:

- Updating its `XmlAsString`, `XmlData`, or `ItemId` changes the underlying custom XML part, so the change applies wherever that part is referenced.
- `ItemId` can be used to identify the same custom XML part while auditing object-level collections.
- Removing a part from a specific `CustomXmlParts` collection removes it from that collection. Use `ICustomXmlPart.Remove()` when the part itself should be removed from the presentation.
- Before deleting or replacing a shared part, inspect the object-level collections to determine whether other slides or shapes still reference it.

The `Add` overloads create a new custom XML part from XML content; they do not accept an existing `ICustomXmlPart`. Therefore, shared relationships are most commonly encountered when loading presentations that already contain them.

The example groups presentation, slide, and shape references by [ICustomXmlPart.ItemId](https://reference.aspose.com/slides/net/aspose.slides/icustomxmlpart/itemid/) and prints the owners of each part referenced from more than one place.

```csharp
using System;
using System.Collections.Generic;
using Aspose.Slides;

using var presentation = new Presentation("presentation.pptx");
var referencesByItemId = new Dictionary<Guid, List<string>>();

var registerCustomXmlParts = (string ownerName, ICustomXmlPartCollection customXmlParts) =>
    {
        foreach (var customXmlPart in customXmlParts)
        {
            if (!referencesByItemId.ContainsKey(customXmlPart.ItemId))
            {
                referencesByItemId[customXmlPart.ItemId] = new List<string>();
            }

            referencesByItemId[customXmlPart.ItemId].Add(ownerName);
        }
    };

registerCustomXmlParts("Presentation", presentation.CustomData.CustomXmlParts);

for (var slideIndex = 0; slideIndex < presentation.Slides.Count; slideIndex++)
{
    var slide = presentation.Slides[slideIndex];
    registerCustomXmlParts("Slide " + (slideIndex + 1), slide.CustomData.CustomXmlParts);

    for (var shapeIndex = 0; shapeIndex < slide.Shapes.Count; shapeIndex++)
    {
        var shape = slide.Shapes[shapeIndex];
        registerCustomXmlParts("Slide " + (slideIndex + 1) + ", shape " + shapeIndex, shape.CustomData.CustomXmlParts);
    }
}

foreach (var referenceEntry in referencesByItemId)
{
    if (referenceEntry.Value.Count > 1)
    {
        Console.WriteLine("Shared custom XML part: " + referenceEntry.Key);

        foreach (var ownerName in referenceEntry.Value)
        {
            Console.WriteLine("  Referenced by: " + ownerName);
        }
    }
}
```

This type of audit is useful before modifying or deleting custom XML data in presentations created by external systems, because the same metadata part may participate in more than one relationship.


## **FAQ**

**How can I find all custom XML parts regardless of where they are stored?**

Use [Presentation.AllCustomXmlParts](https://reference.aspose.com/slides/net/aspose.slides/presentation/allcustomxmlparts/) to retrieve all custom XML parts in the presentation.

**Should I use `XmlAsString` or `XmlData` to update a custom XML part?**

Use `XmlAsString` when the application works with UTF-8 XML text. Use `XmlData` when the XML is already available as a byte array or when binary-oriented processing is more convenient. Both properties represent the XML content of the same custom XML part.
